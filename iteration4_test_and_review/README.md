# Itération 4 : tests et revue

Un script pose les douze mêmes questions aux itérations 1, 2 et 3, puis écrit toutes les réponses dans [`RESULTATS.md`](RESULTATS.md). Le code des trois chatbots n'est pas modifié.

## Lancement

Il faut avoir installé l'itération 3 ([mode d'emploi](../iteration3/README.md)) : son environnement contient toutes les bibliothèques nécessaires. Depuis la racine du projet :

```bash
iteration3/.venv/bin/python iteration4_test_and_review/run_tests.py
```

Le terminal affiche la question en cours, la réponse, le verdict et la durée. Compter une dizaine de minutes ou plus selon le PC. `RESULTATS.md` est écrit à la fin et remplace le précédent.

## Méthode

1. Lancer le script.
2. Lire le récapitulatif de `RESULTATS.md`.
3. Relire les réponses, surtout ⚠️ et ❌ : le verdict automatique peut se tromper.
4. Corriger un chatbot ou un réglage, relancer, puis comparer avec `git diff`.

## Questions

Elles sont dans [`questions.json`](questions.json) : quatre directes, quatre indirectes (la question n'utilise pas les mots de la fiche) et quatre pièges. Toutes ont leur réponse dans les quatre fiches de la consigne (`Fiches_pdf/`), à raison de trois questions par fiche.

| Champ | Contenu |
|---|---|
| `question` | La question posée |
| `type` | `directe`, `indirecte` ou `piège` |
| `file` | La fiche qui contient la réponse, ou `null` si l'information est absente |
| `expected` | La réponse attendue, pour la relecture |
| `keywords` | Les mots-clés acceptés, séparés par `\|`. Un seul suffit |

Pour ajouter une question, ajouter un bloc dans ce fichier.

## Verdicts

| Verdict | Sens |
|---|---|
| ✅ | Mot-clé présent et bonne fiche citée, ou refus sans source |
| ⚠️ | Mot-clé présent sans la bonne source, ou refus qui cite une source |
| ❌ | Mot-clé absent, réponse inventée ou refus à tort |

Les quatre fiches sont lues par les trois itérations : les totaux sont donc comparables. Les itérations 2 et 3 doivent en plus retrouver la bonne fiche parmi 7 et 31 fiches lues.

Si une question ajoutée porte sur une fiche qu'une itération ne lit pas, la réponse attendue pour cette itération est le refus.

## Limites

- Le verdict cherche des mots-clés, il ne comprend pas la réponse. Une phrase fausse qui contient le bon mot-clé est acceptée.
- Ces tests interrogent le vrai modèle : ils vérifient l'ensemble du chatbot, pas chaque fonction séparément.
- Aucune question ne porte sur une information absente : ces tests ne vérifient pas que le chatbot sait refuser de répondre.
- Les fiches scannées et Word ne sont pas testées.
- Douze questions donnent une tendance, pas une mesure précise de la qualité.
