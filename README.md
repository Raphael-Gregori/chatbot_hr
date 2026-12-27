# Chatbot RH

Un chatbot qui répond à des questions à partir d'une suite de fichiers.

## Principe

Le projet avance par itérations. À chaque itération, je réponds à **la même question**, écrite dans [`QUESTION.md`](QUESTION.md) mais avec des contraintes différentes.

## Fichiers

| Fichier | Contenu |
|---|---|
| `QUESTION.md` | La consigne, toujours la même |
| `README.md` | Les itérations et leurs réponses |

## Itérations

### Itération 1 : IA locale sur mon PC

**Réponse à la question :** et si le serveur qui gère le modèle d'IA était local à l'infrastructure ? ou et si on avait un chatbot qui répond à une question donnée en prenant en entrée la question et les fiches ?

**Objectif :** avoir un truc qui marche.

### Itération 2 : recherche dans les fichiers (RAG)

**Réponse à la question :** et si la fenêtre de contexte ne suffisait pas à contenir toutes les fiches.

**Objectif :** retrouver les passages utiles dans une grande collection de fichiers avant de répondre.

- Citer le fichier utilisé.
- Répondre « je ne sais pas » quand l'information n'est pas dans les fichiers.

### Itération 3 : multi-utilisateur et confidentialité

**Réponse à la question :** Comment garantir la confidentialité des demandes des utilisateurs et limiter au maximum la fuite de données privées ?

**Objectif :** permettre à plusieurs personnes d'utiliser le chatbot sans que leurs conversations soient lisibles, y compris par le service IT.

### Itération 4 : Converter

**Réponse à la question :** Et si les fichiers sont tous de type différents avec une extension différente

**Objectif :** trouver un moyen de convertir n'importe quel type de fichier (pdf, odt, excel) en un format commun (type markdown par exemple).

### Itération 5 : Par requête API externe ?

**Réponse à la question :** Et si pour des raisons précises  , on aurait d'une grosse fenêtre de contexte non indisponible en local ?

**Objectif :** [à compléter]

## Ajouter une itération

1. Copier le bloc « Itération 4 » ci-dessus.
2. Changer le numéro, le nom et l'objectif.
3. Répondre à la question de `QUESTION.md`, sans modifier la consigne.

## Règles du chatbot

- Répondre uniquement à partir des fichiers fournis.
- Indiquer le fichier sur lequel s'appuie la réponse.
- Dire clairement quand l'information n'est pas dans les fichiers.