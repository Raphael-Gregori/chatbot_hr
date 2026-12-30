# Itération 3 : recherche dans les fiches (RAG)

Un assistant RH en ligne de commande. Il répond en français à partir des fiches du dossier `Fiches_rag/`, avec des modèles d'IA qui tournent sur le PC. Par rapport à l'itération 2, il n'envoie plus toutes les fiches au modèle : il recherche d'abord les passages utiles, puis ne donne que ceux-là.

## Installation

À faire une seule fois, avec une connexion internet. Il faut Python 3.11 ou plus récent et environ 3,5 Go d'espace disque pour les modèles.

### 1. Installer Ollama

Suivre les instructions de <https://ollama.com/download>, puis vérifier :

```bash
ollama --version
```

### 2. Installer Tesseract et le français (lecture des scans)

Sur Fedora :

```bash
sudo dnf install tesseract tesseract-langpack-fra
```

Vérifier que `fra` apparaît dans la liste :

```bash
tesseract --list-langs
```

### 3. Télécharger les deux modèles

Si Ollama n'est pas déjà actif, le lancer dans un autre terminal avec `ollama serve`. Ensuite :

```bash
ollama pull qwen2.5:3b
ollama pull bge-m3
```

| Modèle | Rôle | Taille |
|---|---|---|
| `qwen2.5:3b` | Rédige la réponse (le même qu'aux itérations 1 et 2) | environ 2 Go |
| `bge-m3` | Transforme un texte en vecteur, pour la recherche | environ 1,2 Go |

Vérifier que les deux sont présents :

```bash
ollama list
```

Un modèle absent est téléchargé au lancement du chatbot.

### 4. Installer les bibliothèques Python

Depuis la racine du projet :

```bash
cd iteration3
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Lancement

Depuis `iteration3/` :

```bash
.venv/bin/python chatbot.py
```

Le premier lancement est plus long : toutes les fiches sont lues et transformées en vecteurs. Le résultat est enregistré dans `index.json`, et les lancements suivants ne relisent que les fiches nouvelles ou modifiées. Une fois l'installation terminée, tout fonctionne hors ligne.

Tapez `quitter` pour sortir.

## Questions de démonstration

| Question | Fiche attendue |
|---|---|
| « Mon fils a de la fièvre, combien de jours puis-je prendre ? » | 16 |
| « Je viens travailler à vélo, ai-je droit à une aide ? » | 23 |
| « J'ai oublié de pointer hier, que faire ? » | 11 |
| « Combien de jours pour le décès de mon frère ? » | 17 (PDF scanné) |
| « Puis-je donner des cours le soir en plus de mon poste ? » | 26 (Word) |
| « Quel est le montant de mon salaire ? » | Aucune : l'information est absente |

Avant chaque réponse, le chatbot affiche les passages trouvés et leur score. Si la bonne fiche n'y est pas, l'erreur vient de la recherche. Si elle y est et que la réponse est fausse, l'erreur vient du modèle.

## Fonctionnement

Au lancement :

1. Chaque fiche est lue comme à l'itération 2 (PDF, scan ou Word).
2. Son texte est découpé en passages d'environ 500 caractères. Le nom du fichier est ajouté à chaque passage.
3. `bge-m3` transforme chaque passage en vecteur, une liste de nombres qui représente son sens.

À chaque question :

1. La question est transformée en vecteur, puis comparée à tous les passages.
2. Les quatre passages les plus proches sont gardés, si leur score atteint le minimum.
3. `qwen2.5:3b` répond à partir de ces passages. Si aucun n'est gardé, le chatbot indique que l'information est absente, sans appeler le modèle.

## Réglages

En haut de `chatbot.py` :

| Réglage | Valeur | Effet |
|---|---|---|
| `CHUNK_SIZE` | 500 | Taille maximale d'un passage, en caractères |
| `TOP_K` | 4 | Nombre de passages donnés au modèle |
| `MIN_SCORE` | 0,45 | Score minimal d'un passage. Trop haut, de bonnes réponses sont refusées ; trop bas, des passages hors sujet sont gardés |

`MIN_SCORE` est une valeur de départ, à ajuster avec les scores affichés sur les questions de démonstration.

## Limites

- Si la recherche ne trouve pas le bon passage, le modèle ne peut pas répondre correctement.
- Le modèle ne voit que quatre passages : une question générale, comme « Liste tous les délais », reçoit une réponse incomplète.
- Un passage proche mais hors sujet peut dépasser le score minimal, et le modèle peut alors inventer une réponse.
- Les images JPEG sont ignorées (fiche 8). L'OCR peut se tromper sur des caractères.
- Après une modification des fonctions de lecture ou de découpage, supprimer `index.json` pour tout recalculer.

## Arrêter le serveur

Le serveur Ollama reste actif après la sortie. S'il a été lancé par le chatbot :

```bash
pkill -f "ollama serve"
```
