# Dette technique

## Test 2 : IA locale (modèle de 2 Go), mêmes questions

### Avantages

- Répond bien aux questions dont la réponse est directement dans les fiches.
- Très précis : répond strictement à la question, sans information supplémentaire.
- le parcours de données est parfaitement maitrisé car le serveur tourne en local sur l'infrastructure
- l'ajout d'un outil OCR permet de lire les pdfs scannés

### Inconvénients

- Cite une source même quand il ne trouve pas l'information, alors que ce n'est pas demandé. Exemple : question sur le montant de l'arrêt maladie → « Je ne trouve pas cette information dans les fiches. Source : fiche RH 04 arrêt de travail ».
- On ne peut poser qu'une question. Le contexte est réinitialisé à chaque question pour sauvegarder la fenêtre de contexte très raccourcie
- L'OCR peut se tromper sur des caractères selon leur lisibilité.
- ~~le chatbot ne peut pas lire les subfolders.~~
- Le chatbot ne peut pas lire les JPEGs et ne peut lire que les PDFs et les fichiers Word (`.docx`).
- Les données entrées dans les PDFs n'ont pas été vérifiés et peuvent être sujets au prompt injection.

### Remarque

- Contrairement au test 1, Dans le cas où l'une des fiches n'a pas été converties (ex : fiche 8), à la question : "Si un agent souhaite changer de poste au sein d'un autre service interne à l'organisation, quelle est la démarche à suivre ?", l'assistant répond :
"L’agent informe le responsable de son service actuel et joint une demande écrite détaillant les raisons de sa demande. Le responsable examine la situation et peut proposer un échange ou une solution alternative. Une fois validée par le responsable, la demande est transmise au service des ressources humaines pour finalisation du changement de poste. Source : Fiche_RH_06_Changement_de_situation.pdf"
CONSTAT: il invente une réponse inexacte en citant une fiche non pertinente => peut-être problème dans la **question trop générale** et pas assez spécifique et de **prompt system pas assez précis**.