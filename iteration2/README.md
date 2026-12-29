# Itération 2 : lecture des PDF scannés et des fichiers Word

Un assistant RH en ligne de commande. Il répond en français à partir des fiches du dossier `Fiches_pdf_avec_scans/`, avec un modèle d'IA qui tourne sur le PC. Par rapport à l'itération 1, il lit aussi les PDF scannés et les fichiers Word.

## Formats gérés

| Format | Outil |
|---|---|
| PDF avec texte | `pypdf` |
| PDF scanné (image) | `pypdfium2` transforme la page en image, Tesseract en lit le texte (OCR) |
| Word (`.docx`) | `python-docx` |

Les autres formats sont ignorés, avec un avertissement au lancement.

## Prérequis

- Python 3.10 ou plus récent
- [Ollama](https://ollama.com/download)
- Tesseract et ses données françaises. Sur Fedora : `sudo dnf install tesseract tesseract-langpack-fra`
- Environ 2 Go d'espace disque pour le modèle

## Installation

Depuis ce dossier :

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Lancement

```bash
.venv/bin/python chatbot.py
```

Au premier lancement, le modèle est téléchargé s'il est absent : prévoir du temps et une connexion internet. Ensuite, tout fonctionne hors ligne, OCR compris.

Tapez `quitter` pour sortir.

## Questions de démonstration

- Réponse dans un PDF scanné : « Sous quel délai dois-je envoyer ma note de frais ? »
- Réponse dans un fichier Word : « Où consulter les postes ouverts en interne ? »
- Réponse absente des fiches : « Quel est le montant de mon salaire ? »

## Fonctionnement

1. L'extension du fichier détermine la fonction de lecture (dictionnaire `READERS`).
2. Pour un PDF, le texte de chaque page est extrait. Si une page n'en contient pas, elle est lue par OCR.
3. Le serveur Ollama est lancé s'il ne répond pas, et le modèle `qwen2.5:3b` est téléchargé s'il est absent.
4. Chaque question est envoyée au modèle avec les règles et toutes les fiches dans le prompt système. Les questions sont indépendantes.

## Limites

- L'OCR peut se tromper sur un caractère, surtout si le scan est de mauvaise qualité.
- Une page qui contient à la fois du texte et une image scannée n'est pas lue par OCR : seul son texte est extrait.
- Les images placées dans un fichier Word ne sont pas lues.
- Toutes les fiches sont envoyées à chaque question : elles doivent tenir dans la fenêtre de contexte (4096 tokens).

## Arrêter le serveur

Le serveur Ollama reste actif après la sortie. S'il a été lancé par le chatbot :

```bash
pkill -f "ollama serve"
```
