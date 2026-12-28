# Dette technique

## Test 0 : Claude + 4 fiches dans le prompt

### Avantages

- Assez précis, même sur des questions indirectes.
- Suit bien la demande, même quand la question n'a rien à voir avec les fiches.
- Un prompt simple suffit.
- Les fiches sont courtes, donc tout rentre dans le prompt.

### Inconvénients

- RGPD : les données sensibles transitent par des endroits non maîtrisés.
- Cite la fiche qui semble la plus proche, même quand ce n'est pas la bonne réponse (vu après un message de détresse).
- Propose d'aider à rédiger un court message alors que ce n'est pas demandé (problème de prompt a priori, pas de modèle).

### Remarque

- Le chatbot sort de son personnage quand il « croit » avoir affaire à quelqu'un en danger, puis y revient tout de suite après. À considérer par rapport à la taille du modèle utilisé.