"""Assistant RH, itération 1 : IA locale, toutes les fiches dans le prompt système.

Usage : python chatbot.py
"""

import subprocess
import sys
import time
from pathlib import Path

import ollama
from pypdf import PdfReader

MODEL = "qwen2.5:3b"  # environ 2 Go sur le disque
SHEETS_DIR = Path(__file__).resolve().parent.parent / "Fiches_pdf"
STARTUP_TIMEOUT = 30  # secondes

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


def load_sheets():
    """Renvoie le texte de tous les PDF, chacun précédé de son nom de fichier."""
    sheets = []
    for pdf in sorted(SHEETS_DIR.glob("*.pdf")):
        text = "\n".join(page.extract_text() for page in PdfReader(pdf).pages)
        sheets.append(f"### {pdf.name}\n{text.strip()}")
    if not sheets:
        sys.exit(f"Aucune fiche PDF trouvée dans {SHEETS_DIR}")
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
