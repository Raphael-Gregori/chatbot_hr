"""Assistant RH, itération 2 : IA locale, fiches PDF (texte ou scan) et Word dans le prompt système.

Usage : python chatbot.py
"""

import subprocess
import sys
import time
from pathlib import Path

import ollama
import pypdfium2
import pytesseract
from docx import Document
from docx.table import Table
from pypdf import PdfReader

MODEL = "qwen2.5:3b"  # environ 2 Go sur le disque
SHEETS_DIR = Path(__file__).resolve().parent.parent / "Fiches_pdf_avec_scans"
STARTUP_TIMEOUT = 30  # secondes
OCR_DPI = 200  # résolution de l'image envoyée à l'OCR

INSTRUCTIONS = """Tu es un assistant RH. Tu réponds en français à la question d'un agent.

Règles :
- Utilise uniquement les informations des fiches ci-dessous, sans rien ajouter.
- Réponds en une à trois phrases, puis termine par une ligne « Source : » suivie du nom exact du fichier utilisé.
- Si les fiches ne contiennent pas la réponse, réponds seulement : « Je ne trouve pas cette information dans les fiches. », sans source.

Fiches :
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


def install_model():
    """Télécharge le modèle s'il n'est pas déjà présent."""
    if MODEL in [m.model for m in ollama.list().models]:
        return
    print(f"Téléchargement de {MODEL} (environ 2 Go)...")
    for step in ollama.pull(MODEL, stream=True):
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


def load_sheets():
    """Renvoie le texte de toutes les fiches, chacune précédée de son nom de fichier."""
    print(f"Lecture des fiches dans {SHEETS_DIR.name}/")
    sheets = []
    for path in sorted(SHEETS_DIR.rglob("*")):
        if path.is_dir() or path.name.startswith((".", "~$")):  # fichiers cachés et verrous de LibreOffice ou Word
            continue
        reader = READERS.get(path.suffix.lower())
        if reader is None:
            print(f"  {path.name} : IGNORÉ (format non géré)")
            continue
        text = reader(path).strip()
        if not text:
            print(f"  {path.name} : IGNORÉ (aucun texte trouvé)")
            continue
        print(f"  {path.name} : OK ({len(text)} caractères)")
        sheets.append(f"### {path.name}\n{text}")
    if not sheets:
        sys.exit(f"Aucune fiche lisible trouvée dans {SHEETS_DIR}")
    print(f"{len(sheets)} fiches chargées.\n")
    return "\n\n".join(sheets)


def answer(question, sheets):
    """Affiche la réponse au fur et à mesure. Chaque question est indépendante."""
    stream = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": INSTRUCTIONS + sheets},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0, "num_ctx": 4096},  # 0 : réponses stables
        stream=True,
    )
    for chunk in stream:
        print(chunk.message.content, end="", flush=True)
    print("\n")


def main():
    sheets = load_sheets()
    start_server()
    install_model()
    print(f"Modèle {MODEL} disponible.")
    print("Assistant RH prêt. Tapez « quitter » pour sortir.\n")
    while True:
        question = input("Votre question : ").strip()
        if question.lower() == "quitter":
            break
        if question:
            answer(question, sheets)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
    except (ollama.ResponseError, ConnectionError) as error:
        sys.exit(f"Erreur Ollama : {error}")
