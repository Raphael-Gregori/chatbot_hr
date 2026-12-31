"""Pose les mêmes questions aux itérations 1, 2 et 3, puis écrit les réponses dans RESULTATS.md.

Usage, depuis la racine du projet : iteration3/.venv/bin/python iteration4_test_and_review/run_tests.py
"""

import contextlib
import importlib.util
import io
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
QUESTIONS_FILE = HERE / "questions.json"
RESULTS_FILE = HERE / "RESULTATS.md"
NOT_FOUND = "Je ne trouve pas cette information"
PASSAGE_LINE = re.compile(r"^  (\d\.\d\d)  (.+)\n", re.MULTILINE)  # « score  fichier », affiché par l'itération 3

ITERATIONS = (1, 2, 3)

OK, PARTIAL, FAIL = "✅", "⚠️", "❌"


def load_chatbot(number):
    """Importe le chatbot.py d'une itération. Son code n'est pas modifié."""
    path = HERE.parent / f"iteration{number}" / "chatbot.py"
    spec = importlib.util.spec_from_file_location(f"chatbot{number}", path)
    chatbot = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chatbot)
    return chatbot


def prepare(number):
    """Prépare une itération. Renvoie sa fonction answer, ses arguments et le texte des fiches lues."""
    chatbot = load_chatbot(number)
    chatbot.start_server()
    if number == 3:
        chatbot.install_model(chatbot.EMBED_MODEL)
        chatbot.install_model(chatbot.MODEL)
        passages = chatbot.load_index()
        vectors = np.array([passage["vector"] for passage in passages])
        return chatbot.answer, (passages, vectors), "\n".join(passage["text"] for passage in passages)
    chatbot.install_model()
    sheets = chatbot.load_sheets()
    return chatbot.answer, (sheets,), sheets


def ask(answer, question, arguments):
    """Pose une question. Renvoie la réponse, les passages trouvés (itération 3) et la durée."""
    output = io.StringIO()
    start = time.monotonic()
    with contextlib.redirect_stdout(output):  # answer affiche la réponse au lieu de la renvoyer
        answer(question, *arguments)
    duration = time.monotonic() - start
    text = output.getvalue()
    passages = PASSAGE_LINE.findall(text)
    text = PASSAGE_LINE.sub("", text).replace("Passages trouvés :\n", "")
    return text.strip(), passages, duration


def check(test, text, sheets):
    """Compare une réponse à l'attendu. Renvoie un verdict et sa raison."""
    refused = NOT_FOUND in text
    cites_source = bool(re.search(r"Source\s*:|Fiche_RH_", text))
    # Une fiche que l'itération n'a pas lue ne peut pas servir : il faut alors un refus.
    if test["file"] is None or f"### {test['file']}" not in sheets:
        if not refused:
            return FAIL, "aurait dû dire que l'information est absente"
        if cites_source:
            return PARTIAL, "refus correct, mais une source est citée"
        return OK, "refus correct"
    if refused:
        return FAIL, "information présente dans les fiches, mais non trouvée"
    # Les noms de fichiers contiennent des chiffres : on les retire avant de chercher les mots-clés.
    content = re.sub(r"Source\s*:.*|Fiche_RH_\S+", "", text)
    if not re.search(rf"\b(?:{test['keywords']})\b", content, re.IGNORECASE):
        return FAIL, "l'élément attendu n'est pas dans la réponse"
    if test["file"] not in text:
        return PARTIAL, "élément attendu présent, mais la bonne source n'est pas citée"
    return OK, "élément attendu et source corrects"


def write_report(tests, results):
    """Écrit le bilan : un tableau récapitulatif, puis les réponses complètes par itération."""
    lines = [
        "# Résultats des tests",
        "",
        f"Fichier généré par `run_tests.py` le {datetime.now():%d/%m/%Y à %H:%M}. Il est remplacé à chaque lancement.",
        "",
        f"{OK} correct, {PARTIAL} problème de source seulement, {FAIL} incorrect. "
        "Le verdict est automatique (mots-clés et source) : relire les réponses pour le confirmer.",
        "",
        "## Récapitulatif",
        "",
        "| N° | Question | Type | " + " | ".join(f"Itération {n}" for n in results) + " |",
        "|---|---|---|" + "---|" * len(results),
    ]
    for i, test in enumerate(tests):
        verdicts = " | ".join(rows[i]["verdict"] for rows in results.values())
        lines.append(f"| {i + 1} | {test['question']} | {test['type']} | {verdicts} |")
    totals = " | ".join(f"{sum(row['verdict'] == OK for row in rows)}/{len(tests)}" for rows in results.values())
    lines.append(f"| | **Total {OK}** | | {totals} |")

    for number, rows in results.items():
        lines += ["", f"## Itération {number}"]
        for i, (test, row) in enumerate(zip(tests, rows), start=1):
            lines += [
                "",
                f"### {number}.{i} {test['question']}",
                "",
                f"- **Verdict :** {row['verdict']} {row['reason']}",
                f"- **Fiche attendue :** {test['file'] or 'aucune'}"
                + ("" if row["available"] else " (non lue par cette itération : refus attendu)"),
                f"- **Réponse attendue :** {test['expected']}",
            ]
            if row["passages"]:
                found = ", ".join(f"{name} ({score})" for score, name in row["passages"])
                lines.append(f"- **Passages trouvés :** {found}")
            lines += [f"- **Durée :** {row['duration']:.0f} s", ""]
            lines += [f"> {line}".rstrip() for line in row["text"].splitlines()]
    RESULTS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    tests = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))
    results = {}
    total = len(tests) * len(ITERATIONS)
    done = 0
    start = time.monotonic()
    for number in ITERATIONS:
        print(f"\n=== Itération {number} : préparation ===", flush=True)
        answer, arguments, sheets = prepare(number)
        results[number] = []
        for i, test in enumerate(tests, start=1):
            done += 1
            # Affiché avant l'appel au modèle, pour savoir quelle question est en cours.
            print(f"\n[{done}/{total}] Itération {number}, question {i}/{len(tests)} ({test['type']})")
            print(f"  Question : {test['question']}")
            print("  Réponse en cours...", flush=True)
            text, passages, duration = ask(answer, test["question"], arguments)
            verdict, reason = check(test, text, sheets)
            available = test["file"] is None or f"### {test['file']}" in sheets
            results[number].append(
                {
                    "text": text,
                    "passages": passages,
                    "duration": duration,
                    "verdict": verdict,
                    "reason": reason,
                    "available": available,
                }
            )
            for score, name in passages:
                print(f"  Passage  : {score}  {name}")
            print(f"  Réponse  : {' '.join(text.split())}")
            print(f"  Verdict  : {verdict} {reason}")
            print(f"  Durée    : {duration:.0f} s (total : {(time.monotonic() - start) / 60:.1f} min)", flush=True)
    write_report(tests, results)
    print(f"\nRésultats écrits dans {RESULTS_FILE.name}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nTests interrompus : RESULTATS.md n'a pas été modifié.")
