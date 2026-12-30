# Dette technique

## Test 1 : IA locale (modèle de 2 Go), mêmes questions

### Avantages

- Répond bien aux questions dont la réponse est directement dans les fiches.
- Très précis : répond strictement à la question, sans information supplémentaire.
- Hors sujet : répond « Je ne trouve pas cette information dans les fiches », comme demandé.
- le parcours de données est parfaitement maitrisé car le serveur tourne en local sur l'infrastructure

### Inconvénients

- Cite une source même quand il ne trouve pas l'information, alors que ce n'est pas demandé. Exemple : question sur le montant de l'arrêt maladie → « Je ne trouve pas cette information dans les fiches. Source : fiche RH 04 arrêt de travail ».
- Même réponse, avec la même source, à un message de détresse sans question (« Je ne peux pas bouger et je vais perdre mon travail… »).
- On ne peut poser qu'une question. Le contexte est réinitialisé à chaque question pour sauvegarder la fenêtre de contexte très raccourcie.
- Ne fonctionne uniquement qu'avec des pdfs dont le texte est "extractable".

### Remarque

- Contrairement au test 0, il ne sort pas de son personnage face à quelqu'un qui semble en danger.