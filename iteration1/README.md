# Itération 1 : IA locale

Un assistant RH en ligne de commande. Il répond en français à partir des fiches PDF du dossier `Fiches_pdf/`, avec un modèle d'IA qui tourne sur le PC.

## Prérequis

- Python 3.10 ou plus récent
- [Ollama](https://ollama.com/download)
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

Au premier lancement, le modèle est téléchargé : prévoir du temps et une connexion internet. Ensuite, tout fonctionne hors ligne.

Tapez `quitter` pour sortir.

## Questions de démonstration

- Réponse dans les fiches : « À combien de jours de congés annuels ai-je droit ? »
- Réponse absente des fiches : « Quel est le montant de mon salaire ? »

## Fonctionnement

1. Le texte des PDF est extrait avec `pypdf`.
2. Le serveur Ollama est lancé s'il ne répond pas.
3. Le modèle `qwen2.5:3b` est téléchargé s'il est absent.
4. Chaque question est envoyée au modèle avec les règles et toutes les fiches dans le prompt système. Les questions sont indépendantes : le chatbot ne garde pas la conversation en mémoire.

## Arrêter le serveur

Le serveur Ollama reste actif après la sortie. S'il a été lancé par le chatbot :

```bash
pkill -f "ollama serve"
```
