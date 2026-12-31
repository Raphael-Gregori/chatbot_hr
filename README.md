# Chatbot RH

Un chatbot qui répond à des questions à partir d'une suite de fichiers.

## Principe

Le projet avance par itérations. À chaque itération, je réponds à **la même question**, écrite dans [`QUESTION.md`](QUESTION.md) mais avec des contraintes différentes.

## Fichiers

| Fichier | Contenu |
|---|---|
| `QUESTION.md` | La consigne, toujours la même |
| `README.md` | Les itérations et leurs réponses |
| `Fiches_pdf/` | Les quatre fiches de la consigne, en PDF avec texte |
| `Fiches_pdf_avec_scans/` | Huit fiches de test : PDF avec texte, PDF scannés, Word et JPEG |
| `Fiches_rag/` | Trente-deux fiches de test pour la recherche : les huit précédentes et vingt-quatre nouvelles |
| `iteration0/` | Le prompt testé dans Claude et son bilan |
| `iteration1/`, `iteration2/` | Le code, un `README.md` pour l'installer et le lancer, et le bilan des tests (`DETTE_TECHNIQUE_0X.md`) |
| `iteration3/` | Le code, un `README.md` pour l'installer et le lancer, et les améliorations prévues (`DETTE_TECHNIQUE_03.md`, bilan des tests à venir) |
| `iteration4_test_and_review/` | Les questions de test, le script qui les pose aux itérations 1 à 3 et un `README.md` |

## Avancement

| Itération | Sujet | État |
|---|---|---|
| 0 | Preuve de concept dans Claude | Fait |
| 1 | IA locale sur mon PC | Fait |
| 2 | Lecture de plusieurs types de fichiers | Fait pour les PDF (texte ou scan) et Word |
| 3 | Recherche dans les fichiers (RAG) | Code terminé, tests en cours |
| 4 | Tests et revue des itérations 1 à 3 | Script terminé, tests à lancer |
| 5 | Multi-utilisateur et confidentialité | À faire |
| 6 | Requête à une API externe | À définir |

## Lancer le prototype

La version la plus récente est dans `iteration3/`. Ses réponses sont encore en cours de test : la dernière version testée est dans [`iteration2/`](iteration2/README.md).

Il faut Python 3.11 ou plus récent, [Ollama](https://ollama.com/download) et Tesseract avec ses données françaises (détails dans [`iteration3/README.md`](iteration3/README.md)).

```bash
cd iteration3
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python chatbot.py
```

Au premier lancement, les deux modèles sont téléchargés (environ 3,5 Go) et toutes les fiches sont lues.

## Itérations

### Itération 0 : preuve de concept dans Claude

**Objectif :** vérifier qu'un simple prompt contenant les quatre fiches suffit pour répondre.

**Résultat :** les réponses sont assez précises, même sur des questions indirectes, mais les données passent par un service externe non maîtrisé (RGPD). Voir le [prompt](iteration0/PROMPT.md) et le [bilan](iteration0/DETTE_TECHNIQUE.md).

### Itération 1 : IA locale sur mon PC

**Réponse à la question :** et si le serveur qui gère le modèle d'IA était local à l'infrastructure ? ou et si on avait un chatbot qui répond à une question donnée en prenant en entrée la question et les fiches ?

**Objectif :** avoir un truc qui marche.

**Résultat :** un chatbot en ligne de commande. Le modèle `qwen2.5:3b` tourne en local avec Ollama et reçoit toutes les fiches dans son prompt.

- Il répond bien quand la réponse est directement dans les fiches, et les données restent sur le PC.
- Il cite parfois une source alors qu'il n'a pas trouvé l'information.
- Chaque question est indépendante : il ne garde pas la conversation en mémoire.
- Il ne lit que les PDF dont le texte est extractible.

Voir le [mode d'emploi](iteration1/README.md) et le [bilan](iteration1/DETTE_TECHNIQUE_01.md).

### Itération 2 : lecture de plusieurs types de fichiers

**Réponse à la question :** et si les fichiers sont tous de types différents, avec une extension différente ?

**Objectif :** extraire le texte de n'importe quel type de fichier pour le donner au modèle.

**Résultat :** le chatbot lit aussi les PDF scannés (OCR avec Tesseract), les fichiers Word (`.docx`) et les sous-dossiers. Les autres formats sont ignorés, avec un avertissement.

- L'OCR peut se tromper sur des caractères, selon la qualité du scan.
- Quand l'information manque, il peut inventer une réponse et citer une fiche non pertinente.
- Le contenu des fichiers n'est pas vérifié : une fiche piégée pourrait détourner le chatbot (prompt injection).

**Reste à faire :** les images (JPEG), les fichiers ODT et Excel.

Voir le [mode d'emploi](iteration2/README.md) et le [bilan](iteration2/DETTE_TECHNIQUE_02.md).

### Itération 3 : recherche dans les fichiers (RAG)

**Réponse à la question :** et si la fenêtre de contexte ne suffisait pas à contenir toutes les fiches.

**Objectif :** retrouver les passages utiles dans une grande collection de fichiers avant de répondre.

- Citer le fichier utilisé.
- Répondre « Je ne trouve pas cette information dans les fiches. » quand l'information n'est pas dans les fichiers.

**État :** le code est terminé, les tests sont en cours. Le chatbot découpe les fiches en passages, retrouve les quatre plus proches de la question avec `bge-m3`, puis les donne à `qwen2.5:3b` pour rédiger la réponse. Si aucun passage n'est assez proche, il indique que l'information est absente, sans appeler le modèle.

**Reste à faire :**

- Tester la recherche et les réponses, sur les six questions de démonstration et avec les tests de l'itération 4.
- Ajuster `MIN_SCORE`, le score minimal d'un passage (0,45 est une valeur de départ).
- Écrire le bilan des tests.

Voir le [mode d'emploi](iteration3/README.md) et la [dette technique](iteration3/DETTE_TECHNIQUE_03.md).

### Itération 4 : tests et revue

**Réponse à la question :** comment vérifier et comparer les réponses des itérations 1, 2 et 3 ?

**Objectif :** poser les douze mêmes questions (directes, indirectes et pièges) aux trois chatbots et réunir toutes les réponses dans un fichier Markdown.

**État :** le script est terminé, les tests restent à lancer. Chaque réponse reçoit un verdict automatique (mots-clés et source citée), à confirmer par une relecture.

Voir le [mode d'emploi](iteration4_test_and_review/README.md).

### Itération 5 : multi-utilisateur et confidentialité

**Réponse à la question :** Comment garantir la confidentialité des demandes des utilisateurs et limiter au maximum la fuite de données privées ?

**Objectif :** permettre à plusieurs personnes d'utiliser le chatbot sans que leurs conversations soient lisibles, y compris par le service IT.

### Itération 6 : Par requête API externe ?

**Réponse à la question :** Et si on avait besoin d'une grande fenêtre de contexte, indisponible en local ?

**Objectif :** [à compléter]

## Règles du chatbot

- Répondre uniquement à partir des fichiers fournis.
- Indiquer le fichier sur lequel s'appuie la réponse.
- Dire clairement quand l'information n'est pas dans les fichiers.