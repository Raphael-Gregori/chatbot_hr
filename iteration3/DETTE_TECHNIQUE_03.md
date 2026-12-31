# Dette technique

## Test 3 : recherche dans les fiches (RAG)

Bilan des réponses à compléter après le lancement des [tests](../iteration4_test_and_review/README.md).

## À corriger : score minimal trop bas (faux positifs)

### Constat

`MIN_SCORE` vaut 0,45. C'est trop bas : des passages hors sujet dépassent ce score et sont donnés au modèle, qui peut alors s'appuyer dessus. Exemples tirés du premier lancement des tests, le 31/12/2026 (ces questions ont été remplacées depuis) :

| Question | Meilleur passage trouvé | Conséquence |
|---|---|---|
| Jours de télétravail par semaine (information absente) | Titres-restaurant (0,57) | Réponse confuse au lieu d'un refus |
| Postes ouverts (fiche JPEG non lue) | Handicap (0,55) | Refus correct, mais une fiche hors sujet est citée |

### À faire

Augmenter `MIN_SCORE` par petites étapes et relancer les tests à chaque fois. Les questions actuelles ont toutes une réponse dans les fiches : vérifier aussi à la main une question dont la réponse est absente. Première valeur à essayer : 0,56.

### Limite de ce réglage

Aucune valeur ne sépare parfaitement les bons passages des mauvais :

- À 0,56, la question sur les postes ouverts serait refusée sans appeler le modèle, mais pas celle sur le télétravail (0,57).
- Au-dessus de 0,57, la bonne fiche de la question sur les frais de déplacement (0,57) serait écartée.
- Pour les questions sur l'arrêt de travail (jambe cassée) et le cumul d'activités, la bonne fiche n'était pas dans les passages trouvés. Augmenter le score ne la fera pas apparaître : il faut améliorer la recherche (découpage, `TOP_K` ou modèle de vecteurs).

## Amélioration future : base de données vectorielle

### Situation actuelle

- Les vecteurs sont enregistrés dans `index.json`, puis tous chargés en mémoire au lancement.
- À chaque question, NumPy compare la question à **tous** les passages.
- Avec 31 fiches lues et 77 passages, c'est suffisant : simple à expliquer, sans outil supplémentaire à installer, et aucun passage n'est oublié.

### Limite

Si le dossier de fiches grossit fortement :

- `index.json` devient lourd à charger, et il est réécrit en entier dès qu'une seule fiche change.
- La mémoire utilisée et la durée de la recherche augmentent avec le nombre de passages.

### Solution envisagée

Remplacer `index.json` et la comparaison NumPy par une base vectorielle (par exemple Chroma, Qdrant ou pgvector), installée en local pour que les données restent sur l'infrastructure.

- Seuls les passages de la fiche modifiée sont mis à jour.
- La recherche reste rapide avec un très grand nombre de passages.
- Des filtres sont possibles, par exemple par service ou par droit d'accès.

`bge-m3` et `qwen2.5:3b` ne changent pas. Dans `chatbot.py`, seules `load_index()` et `search()` sont à adapter.

### Quand le faire

Quand le lancement ou la recherche devient trop lent, ou quand il faut filtrer les fiches par utilisateur. Pas avant : c'est un outil de plus à installer et à maintenir.

### À savoir

- Une base vectorielle n'améliore pas la qualité des réponses : elle utilise les mêmes vecteurs. Pour la qualité, agir sur `CHUNK_SIZE`, `TOP_K`, `MIN_SCORE` ou le modèle de vecteurs.
- Sa recherche rapide est souvent approximative : elle peut parfois manquer un bon passage.
