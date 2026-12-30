"""Assistant RH, itération 3 : IA locale qui recherche les passages utiles avant de répondre (RAG).

Usage : python chatbot.py
"""

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import ollama
import pypdfium2
import pytesseract
from docx import Document
from docx.table import Table
from pypdf import PdfReader

MODEL = "qwen2.5:3b"  # rédige la réponse, environ 2 Go sur le disque
EMBED_MODEL = "bge-m3:latest"  # transforme un texte en vecteur, environ 1,2 Go
SHEETS_DIR = Path(__file__).resolve().parent.parent / "Fiches_rag"
INDEX_FILE = Path(__file__).resolve().parent / "index.json"
STARTUP_TIMEOUT = 30  # secondes
OCR_DPI = 200  # résolution de l'image envoyée à l'OCR
CHUNK_SIZE = 500  # taille maximale d'un passage, en caractères
TOP_K = 4  # nombre de passages donnés au modèle
MIN_SCORE = 0.45  # en dessous, le passage est jugé hors sujet
NOT_FOUND = "Je ne trouve pas cette information dans les fiches."

INSTRUCTIONS = f"""Tu es un assistant RH. Tu réponds en français à la question d'un agent.

Règles :
- Utilise uniquement les informations des passages ci-dessous, sans rien ajouter.
- Réponds en une à trois phrases, puis termine par une ligne « Source : » suivie du nom exact du fichier utilisé.
- Certains passages peuvent être hors sujet : ignore-les.
- Si les passages ne contiennent pas la réponse, réponds seulement : « {NOT_FOUND} », sans source.

Passages :
"""


def is_server_running():
    try:
        ollama.list()
        return True
    except ConnectionError:
        return False


def start_server():
    """Lance « ollama serve » si aucun serveur ne répond. Il reste actif ensuite."""
    if is_server_running():
        return
    print("Démarrage du serveur Ollama...")
    try:
        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,  # Ctrl+C dans le chatbot n'arrête pas le serveur
        )
    except FileNotFoundError:
        sys.exit("Ollama n'est pas installé : https://ollama.com/download")
    deadline = time.monotonic() + STARTUP_TIMEOUT
    while not is_server_running():
        if time.monotonic() > deadline:
            sys.exit("Le serveur ne répond pas. Lancez « ollama serve » pour voir l'erreur.")
        time.sleep(0.5)


def install_model(model):
    """Télécharge un modèle s'il n'est pas déjà présent."""
    if model in [m.model for m in ollama.list().models]:
        return
    print(f"Téléchargement de {model}...")
    for step in ollama.pull(model, stream=True):
        if step.total and step.completed:
            print(f"\r{step.completed / step.total:4.0%}", end="", flush=True)
    print()


def ocr_page(path, index):
    """Transforme une page de PDF en image, puis lit son texte avec Tesseract."""
    with pypdfium2.PdfDocument(path) as pdf:
        image = pdf[index].render(scale=OCR_DPI / 72).to_pil()  # 72 points par pouce dans un PDF
    try:
        return pytesseract.image_to_string(image, lang="fra")
    except (pytesseract.TesseractNotFoundError, pytesseract.TesseractError) as error:
        sys.exit(
            f"Lecture du scan {path.name} impossible : {error}\n"
            "Installez Tesseract et le français : sudo dnf install tesseract tesseract-langpack-fra"
        )


def read_pdf(path):
    """Extrait le texte de chaque page. Une page sans texte est un scan : on utilise l'OCR."""
    pages = []
    for index, page in enumerate(PdfReader(path).pages):
        text = page.extract_text()
        if not text.strip():
            print(f"  {path.name} : page {index + 1} sans texte, lecture par OCR...")
            text = ocr_page(path, index)
        pages.append(text)
    return "\n".join(pages)


def read_docx(path):
    """Renvoie les paragraphes et les tableaux d'un fichier Word, dans l'ordre du document."""
    lines = []
    for block in Document(path).iter_inner_content():
        if isinstance(block, Table):
            lines += [" | ".join(cell.text for cell in row.cells) for row in block.rows]
        else:
            lines.append(block.text)
    return "\n".join(lines)


# Pour gérer un nouveau format : écrire une fonction de lecture et l'ajouter ici.
READERS = {".pdf": read_pdf, ".docx": read_docx}


def split_text(text):
    """Découpe un texte en passages. La dernière ligne d'un passage est répétée au début du suivant."""
    chunks, current = [], []
    for line in filter(None, (line.strip() for line in text.splitlines())):
        if current and len("\n".join([*current, line])) > CHUNK_SIZE:
            chunks.append("\n".join(current))
            current = current[-1:]
        current.append(line)
    if current:
        chunks.append("\n".join(current))
    return chunks


def embed(texts):
    """Renvoie un vecteur par texte. Deux textes de sens proche ont des vecteurs proches."""
    return ollama.embed(model=EMBED_MODEL, input=texts).embeddings


def index_file(path):
    """Lit un fichier, le découpe et calcule les vecteurs. Renvoie une liste vide s'il n'a pas de texte."""
    # Le nom du fichier précède chaque passage : il indique le sujet au modèle et sert à citer la source.
    chunks = [f"### {path.name}\n{chunk}" for chunk in split_text(READERS[path.suffix.lower()](path))]
    if not chunks:
        return []
    return [{"name": path.name, "text": text, "vector": vector} for text, vector in zip(chunks, embed(chunks))]


def load_index():
    """Renvoie les passages de toutes les fiches. Seuls les fichiers nouveaux ou modifiés sont relus."""
    print(f"Lecture des fiches dans {SHEETS_DIR.name}/")
    saved = json.loads(INDEX_FILE.read_text()) if INDEX_FILE.exists() else {}
    index = {}
    for path in sorted(SHEETS_DIR.rglob("*")):
        if path.is_dir() or path.name.startswith((".", "~$")):  # fichiers cachés et verrous de LibreOffice ou Word
            continue
        if path.suffix.lower() not in READERS:
            print(f"  {path.name} : IGNORÉ (format non géré)")
            continue
        # L'empreinte change si le nom, le contenu ou les réglages changent.
        settings = f"{path.name}|{EMBED_MODEL}|{CHUNK_SIZE}|{OCR_DPI}"
        key = hashlib.sha256(settings.encode() + path.read_bytes()).hexdigest()
        if key in saved:
            index[key] = saved[key]
            continue
        chunks = index_file(path)
        if not chunks:
            print(f"  {path.name} : IGNORÉ (aucun texte trouvé)")
            continue
        print(f"  {path.name} : OK ({len(chunks)} passages)")
        index[key] = chunks
    if not index:
        sys.exit(f"Aucune fiche lisible trouvée dans {SHEETS_DIR}")
    if index.keys() != saved.keys():
        INDEX_FILE.write_text(json.dumps(index))
    passages = [passage for chunks in index.values() for passage in chunks]
    print(f"{len(index)} fiches, {len(passages)} passages.\n")
    return passages


def search(question, passages, vectors):
    """Renvoie les passages les plus proches de la question, avec leur score, du meilleur au moins bon."""
    # Les vecteurs sont de longueur 1 : leur produit donne la similarité cosinus (1 = même sens).
    scores = vectors @ np.array(embed([question])[0])
    best = np.argsort(scores)[::-1][:TOP_K]
    return [(passages[i], scores[i]) for i in best if scores[i] >= MIN_SCORE]


def answer(question, passages, vectors):
    """Recherche les passages utiles, puis affiche la réponse au fur et à mesure."""
    results = search(question, passages, vectors)
    if not results:
        print(f"{NOT_FOUND}\n")
        return
    print("Passages trouvés :")
    for passage, score in results:
        print(f"  {score:.2f}  {passage['name']}")
    stream = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": INSTRUCTIONS + "\n\n".join(p["text"] for p, _ in results)},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0, "num_ctx": 4096},  # 0 : réponses stables
        stream=True,
    )
    for chunk in stream:
        print(chunk.message.content, end="", flush=True)
    print("\n")


def main():
    start_server()
    install_model(EMBED_MODEL)
    install_model(MODEL)
    passages = load_index()
    vectors = np.array([passage["vector"] for passage in passages])
    print("Assistant RH prêt. Tapez « quitter » pour sortir.\n")
    while True:
        question = input("Votre question : ").strip()
        if question.lower() == "quitter":
            break
        if question:
            answer(question, passages, vectors)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
    except (ollama.ResponseError, ConnectionError) as error:
        sys.exit(f"Erreur Ollama : {error}")
