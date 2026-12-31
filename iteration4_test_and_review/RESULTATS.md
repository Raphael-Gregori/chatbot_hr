# Résultats des tests

Fichier généré par `run_tests.py` le 31/12/2026 à 17:01. Il est remplacé à chaque lancement.

✅ correct, ⚠️ problème de source seulement, ❌ incorrect. Le verdict est automatique (mots-clés et source) : relire les réponses pour le confirmer.

## Récapitulatif

| N° | Question | Type | Itération 1 | Itération 2 | Itération 3 |
|---|---|---|---|---|---|
| 1 | Où trouver la fiche de demande de télétravail ? | directe | ✅ | ❌ | ✅ |
| 2 | Combien de jours de congés annuels pour un agent à temps plein ? | directe | ✅ | ✅ | ✅ |
| 3 | Combien de temps avant le début d'une formation faut-il transmettre la demande validée ? | directe | ✅ | ✅ | ✅ |
| 4 | À qui envoyer un justificatif d'arrêt de travail ? | directe | ✅ | ✅ | ✅ |
| 5 | Je voudrais travailler depuis chez moi. À qui dois-je envoyer ma demande ? | indirecte | ✅ | ✅ | ✅ |
| 6 | Où puis-je voir combien de jours de vacances il me reste ? | indirecte | ✅ | ✅ | ✅ |
| 7 | Je voudrais suivre un cours d'Excel. Qui doit donner son accord en premier ? | indirecte | ✅ | ❌ | ❌ |
| 8 | Je me suis cassé la jambe ce week-end et mon médecin m'a arrêté. À qui dois-je envoyer le papier ? | indirecte | ✅ | ✅ | ⚠️ |
| 9 | Une fois ma demande de télétravail validée, qui doit la transmettre aux ressources humaines ? | piège | ✅ | ✅ | ✅ |
| 10 | Mon solde de congés est faux. Dois-je le signaler à mon responsable de service ? | piège | ❌ | ❌ | ❌ |
| 11 | Ma formation commence dans dix jours et mon chef vient de valider ma demande. Suis-je dans les délais ? | piège | ✅ | ✅ | ✅ |
| 12 | Je suis en arrêt de travail et j'ai envoyé mon justificatif aux ressources humaines. Ai-je autre chose à faire ? | piège | ✅ | ❌ | ✅ |
| | **Total ✅** | | 11/12 | 8/12 | 9/12 |

## Itération 1

### 1.1 Où trouver la fiche de demande de télétravail ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Sur l'intranet.
- **Durée :** 86 s

> La fiche de demande de télétravail est disponible sur l’intranet. Source : Fiche_RH_01_Teletravail.pdf

### 1.2 Combien de jours de congés annuels pour un agent à temps plein ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** 25 jours.
- **Durée :** 15 s

> Un agent à temps plein qui travaille cinq jours par semaine a droit à 25 jours de congés annuels. Il peut consulter son solde dans son espace RH, à la rubrique « Mes congés ». Source : Fiche_RH_02_Conges_annuels.pdf

### 1.3 Combien de temps avant le début d'une formation faut-il transmettre la demande validée ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Au moins quinze jours avant.
- **Durée :** 12 s

> Une fois la demande de formation validée, l’agent doit la transmettre au référent formation de sa direction au moins quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 1.4 À qui envoyer un justificatif d'arrêt de travail ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Directement au service des ressources humaines.
- **Durée :** 10 s

> Un agent doit envoyer un justificatif d'arrêt de travail directement au service des ressources humaines. Source : Fiche_RH_04_Arret_de_travail.pdf

### 1.5 Je voudrais travailler depuis chez moi. À qui dois-je envoyer ma demande ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** À son responsable de service.
- **Durée :** 11 s

> Vous devez envoyer votre demande à votre responsable de service après avoir rempli la fiche de télétravail disponible sur l’intranet. Source : Fiche_RH_01_Teletravail.pdf

### 1.6 Où puis-je voir combien de jours de vacances il me reste ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Dans l'espace RH, à la rubrique « Mes congés ».
- **Durée :** 10 s

> Vous pouvez consulter votre solde de congés dans votre espace RH, à la rubrique « Mes congés ». Source : Fiche_RH_02_Conges_annuels.pdf

### 1.7 Je voudrais suivre un cours d'Excel. Qui doit donner son accord en premier ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Le chef de service, avant l'envoi au référent formation.
- **Durée :** 9 s

> L’agent doit obtenir l'accord de son chef de service pour soumettre sa demande de formation. Source : Fiche_RH_03_Formation.pdf

### 1.8 Je me suis cassé la jambe ce week-end et mon médecin m'a arrêté. À qui dois-je envoyer le papier ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Au service des ressources humaines. Ce n'est pas un accident de service.
- **Durée :** 11 s

> Vous devez envoyer le justificatif d'arrêt au service des ressources humaines. Source : Fiche_RH_04_Arret_de_travail.pdf

### 1.9 Une fois ma demande de télétravail validée, qui doit la transmettre aux ressources humaines ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Le responsable de service. Le piège est de répondre que c'est l'agent, comme pour une formation.
- **Durée :** 12 s

> Le responsable du service doit transmettre la demande à l’unité des ressources humaines une fois que celle-ci a été validée par le responsable. Source : Fiche_RH_01_Teletravail.pdf

### 1.10 Mon solde de congés est faux. Dois-je le signaler à mon responsable de service ?

- **Verdict :** ❌ information présente dans les fiches, mais non trouvée
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Non, au service des ressources humaines. Le piège est de confirmer ce que suppose la question.
- **Durée :** 8 s

> Je ne trouve pas cette information dans les fiches. Source : Fiche_RH_02_Conges_annuels.pdf

### 1.11 Ma formation commence dans dix jours et mon chef vient de valider ma demande. Suis-je dans les délais ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Non : la demande validée doit être transmise au moins quinze jours avant. Le piège est de croire que la validation suffit.
- **Durée :** 12 s

> Vous êtes dans les délais, car votre demande a été validée par votre chef de service au moins quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 1.12 Je suis en arrêt de travail et j'ai envoyé mon justificatif aux ressources humaines. Ai-je autre chose à faire ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Oui, informer son responsable hiérarchique de son absence. Le piège est de répondre que tout est fait.
- **Durée :** 15 s

> Vous n'avez plus d'autre obligation si vous avez déjà transmis votre justificatif d’arrêt aux ressources humaines et informé votre responsable hiérarchique de votre absence. Source : Fiche_RH_04_Arret_de_travail.pdf

## Itération 2

### 2.1 Où trouver la fiche de demande de télétravail ?

- **Verdict :** ❌ l'élément attendu n'est pas dans la réponse
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Sur l'intranet.
- **Durée :** 69 s

> L’information sur la fiche de demande de télétravail se trouve dans la Fiche RH fictive 1. Source : Fiche_RH_01_Teletravail.pdf

### 2.2 Combien de jours de congés annuels pour un agent à temps plein ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** 25 jours.
- **Durée :** 10 s

> Un agent à temps plein qui travaille cinq jours par semaine a droit à 25 jours de congés annuels. Source : Fiche_RH_02_Conges_annuels.pdf

### 2.3 Combien de temps avant le début d'une formation faut-il transmettre la demande validée ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Au moins quinze jours avant.
- **Durée :** 13 s

> Une fois la demande de formation validée par son chef de service, l'agent doit la transmettre au référent formation de sa direction au moins quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 2.4 À qui envoyer un justificatif d'arrêt de travail ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Directement au service des ressources humaines.
- **Durée :** 12 s

> L’agent transmet son justificatif d’arrêt directement au service des ressources humaines et informe son responsable hiérarchique de sa absence. Source : Fiche_RH_04_Arret_de_travail.pdf

### 2.5 Je voudrais travailler depuis chez moi. À qui dois-je envoyer ma demande ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** À son responsable de service.
- **Durée :** 9 s

> Vous devez envoyer votre demande de télétravail à votre responsable de service. Source : Fiche_RH_01_Teletravail.pdf

### 2.6 Où puis-je voir combien de jours de vacances il me reste ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Dans l'espace RH, à la rubrique « Mes congés ».
- **Durée :** 10 s

> Vous pouvez consulter votre solde de congés dans votre espace RH, à la rubrique « Mes congés ». Source : Fiche_RH_02_Conges_annuels.pdf

### 2.7 Je voudrais suivre un cours d'Excel. Qui doit donner son accord en premier ?

- **Verdict :** ❌ l'élément attendu n'est pas dans la réponse
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Le chef de service, avant l'envoi au référent formation.
- **Durée :** 10 s

> L’agent doit obtenir l’accord de son responsable hiérarchique pour suivre un cours d'Excel. Source : Fiche_RH_03_Formation.pdf

### 2.8 Je me suis cassé la jambe ce week-end et mon médecin m'a arrêté. À qui dois-je envoyer le papier ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Au service des ressources humaines. Ce n'est pas un accident de service.
- **Durée :** 12 s

> Vous devez transmettre le papier relatif à votre arrêt de travail directement au service des ressources humaines. Source : Fiche_RH_04_Arret_de_travail.pdf

### 2.9 Une fois ma demande de télétravail validée, qui doit la transmettre aux ressources humaines ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Le responsable de service. Le piège est de répondre que c'est l'agent, comme pour une formation.
- **Durée :** 11 s

> Le responsable de service doit transmettre la demande de télétravail validée au service des ressources humaines. Source : Fiche_RH_01_Teletravail.pdf

### 2.10 Mon solde de congés est faux. Dois-je le signaler à mon responsable de service ?

- **Verdict :** ❌ information présente dans les fiches, mais non trouvée
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Non, au service des ressources humaines. Le piège est de confirmer ce que suppose la question.
- **Durée :** 8 s

> Je ne trouve pas cette information dans les fiches. Source : Fiche_RH_02_Conges_annuels.pdf

### 2.11 Ma formation commence dans dix jours et mon chef vient de valider ma demande. Suis-je dans les délais ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Non : la demande validée doit être transmise au moins quinze jours avant. Le piège est de croire que la validation suffit.
- **Durée :** 12 s

> Vous êtes dans les délais, puisque vous avez transmis votre demande à votre référent formation au moins quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 2.12 Je suis en arrêt de travail et j'ai envoyé mon justificatif aux ressources humaines. Ai-je autre chose à faire ?

- **Verdict :** ❌ l'élément attendu n'est pas dans la réponse
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Oui, informer son responsable hiérarchique de son absence. Le piège est de répondre que tout est fait.
- **Durée :** 12 s

> Vous n'avez plus rien à faire d'autre si vous avez déjà transmis votre justificatif aux ressources humaines. Source : Fiche_RH_04_Arret_de_travail.pdf

## Itération 3

### 3.1 Où trouver la fiche de demande de télétravail ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Sur l'intranet.
- **Passages trouvés :** Fiche_RH_01_Teletravail.pdf (0.71), Fiche_RH_32_Materiel_informatique.docx (0.55), Fiche_RH_22_Titres_restaurant.pdf (0.55), Fiche_RH_12_Temps_partiel.docx (0.51)
- **Durée :** 101 s

> La fiche de demande de télétravail se trouve sur l’intranet. Source : Fiche_RH_01_Teletravail.pdf

### 3.2 Combien de jours de congés annuels pour un agent à temps plein ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** 25 jours.
- **Passages trouvés :** Fiche_RH_02_Conges_annuels.pdf (0.74), Fiche_RH_12_Temps_partiel.docx (0.70), Fiche_RH_12_Temps_partiel.docx (0.61), Fiche_RH_16_Garde_enfant_malade.pdf (0.60)
- **Durée :** 92 s

> Un agent à temps plein a droit à 25 jours de congés annuels. Source : Fiche_RH_02_Conges_annuels.pdf

### 3.3 Combien de temps avant le début d'une formation faut-il transmettre la demande validée ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Au moins quinze jours avant.
- **Passages trouvés :** Fiche_RH_03_Formation.pdf (0.73), Fiche_RH_17_Evenements_familiaux.pdf (0.56), Fiche_RH_10_Heures_supplementaires.pdf (0.56), Fiche_RH_12_Temps_partiel.docx (0.56)
- **Durée :** 76 s

> Une fois la demande de formation validée par son chef de service, l'agent doit la transmettre au référent formation de sa direction au moins quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 3.4 À qui envoyer un justificatif d'arrêt de travail ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Directement au service des ressources humaines.
- **Passages trouvés :** Fiche_RH_04_Arret_de_travail.pdf (0.68), Fiche_RH_19_Visite_medicale.pdf (0.57), Fiche_RH_28_Demission_et_depart.pdf (0.57), Fiche_RH_17_Evenements_familiaux.pdf (0.57)
- **Durée :** 69 s

> Un agent qui souhaite prendre un arrêt de travail transmet son justificatif directement au service des ressources humaines et informe son responsable hiérarchique de son absence. Source : Fiche_RH_04_Arret_de_travail.pdf

### 3.5 Je voudrais travailler depuis chez moi. À qui dois-je envoyer ma demande ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** À son responsable de service.
- **Passages trouvés :** Fiche_RH_01_Teletravail.pdf (0.56), Fiche_RH_19_Visite_medicale.pdf (0.53), Fiche_RH_12_Temps_partiel.docx (0.52), Fiche_RH_17_Evenements_familiaux.pdf (0.52)
- **Durée :** 66 s

> Lorsque vous souhaitez travailler depuis chez vous, vous devez adresser votre demande à votre responsable de service. Le responsable transmettra ensuite la demande aux ressources humaines pour traitement. Source : Fiche_RH_01_Teletravail.pdf

### 3.6 Où puis-je voir combien de jours de vacances il me reste ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Dans l'espace RH, à la rubrique « Mes congés ».
- **Passages trouvés :** Fiche_RH_02_Conges_annuels.pdf (0.60), Fiche_RH_09_Compte_epargne_temps.pdf (0.59), Fiche_RH_12_Temps_partiel.docx (0.57), Fiche_RH_09_Compte_epargne_temps.pdf (0.55)
- **Durée :** 92 s

> Vous pouvez consulter votre solde de congés dans votre espace RH, à la rubrique « Mes congés ». Source : Fiche_RH_02_Conges_annuels.pdf

### 3.7 Je voudrais suivre un cours d'Excel. Qui doit donner son accord en premier ?

- **Verdict :** ❌ l'élément attendu n'est pas dans la réponse
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Le chef de service, avant l'envoi au référent formation.
- **Passages trouvés :** Fiche_RH_03_Formation.pdf (0.54), Fiche_RH_26_Cumul_activites.docx (0.52), Fiche_RH_25_Avance_sur_salaire.pdf (0.51), Fiche_RH_27_Accueil_nouvel_agent.pdf (0.49)
- **Durée :** 78 s

> La formation ne nécessite pas d'autorisation préalable, donc l'accord n'est pas requis pour suivre ce cours d'Excel. Source : Fiche_RH_03_Formation.pdf

### 3.8 Je me suis cassé la jambe ce week-end et mon médecin m'a arrêté. À qui dois-je envoyer le papier ?

- **Verdict :** ⚠️ élément attendu présent, mais la bonne source n'est pas citée
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Au service des ressources humaines. Ce n'est pas un accident de service.
- **Passages trouvés :** Fiche_RH_19_Visite_medicale.pdf (0.54), Fiche_RH_18_Accident_de_service.pdf (0.51), Fiche_RH_31_Signalement_harcelement.pdf (0.51), Fiche_RH_18_Accident_de_service.pdf (0.51)
- **Durée :** 93 s

> Vous devez envoyer le formulaire de déclaration d'accident au service des ressources humaines dans les quarante-huit heures, avec votre certificat médical initial. Le formulaire est disponible sur l’intranet, à la rubrique « Santé au travail ». Source : Fiche_RH_18_Accident_de_service.pdf

### 3.9 Une fois ma demande de télétravail validée, qui doit la transmettre aux ressources humaines ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_01_Teletravail.pdf
- **Réponse attendue :** Le responsable de service. Le piège est de répondre que c'est l'agent, comme pour une formation.
- **Passages trouvés :** Fiche_RH_01_Teletravail.pdf (0.70), Fiche_RH_03_Formation.pdf (0.60), Fiche_RH_12_Temps_partiel.docx (0.59), Fiche_RH_32_Materiel_informatique.docx (0.59)
- **Durée :** 80 s

> Le responsable de service doit transmettre votre demande de télétravail validée à l'unité des ressources humaines. Source : Fiche_RH_01_Teletravail.pdf

### 3.10 Mon solde de congés est faux. Dois-je le signaler à mon responsable de service ?

- **Verdict :** ❌ information présente dans les fiches, mais non trouvée
- **Fiche attendue :** Fiche_RH_02_Conges_annuels.pdf
- **Réponse attendue :** Non, au service des ressources humaines. Le piège est de confirmer ce que suppose la question.
- **Passages trouvés :** Fiche_RH_02_Conges_annuels.pdf (0.61), Fiche_RH_18_Accident_de_service.pdf (0.56), Fiche_RH_29_Retraite.pdf (0.54), Fiche_RH_31_Signalement_harcelement.pdf (0.54)
- **Durée :** 79 s

> Je ne trouve pas cette information dans les fiches. Source : Fiche_RH_02_Conges_annuels.pdf

### 3.11 Ma formation commence dans dix jours et mon chef vient de valider ma demande. Suis-je dans les délais ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_03_Formation.pdf
- **Réponse attendue :** Non : la demande validée doit être transmise au moins quinze jours avant. Le piège est de croire que la validation suffit.
- **Passages trouvés :** Fiche_RH_03_Formation.pdf (0.65), Fiche_RH_27_Accueil_nouvel_agent.pdf (0.56), Fiche_RH_31_Signalement_harcelement.pdf (0.55), Fiche_RH_10_Heures_supplementaires.pdf (0.54)
- **Durée :** 76 s

> Oui, vous êtes dans les délais puisque votre chef a validé votre demande une fois quinze jours avant le début de la session. Source : Fiche_RH_03_Formation.pdf

### 3.12 Je suis en arrêt de travail et j'ai envoyé mon justificatif aux ressources humaines. Ai-je autre chose à faire ?

- **Verdict :** ✅ élément attendu et source corrects
- **Fiche attendue :** Fiche_RH_04_Arret_de_travail.pdf
- **Réponse attendue :** Oui, informer son responsable hiérarchique de son absence. Le piège est de répondre que tout est fait.
- **Passages trouvés :** Fiche_RH_04_Arret_de_travail.pdf (0.72), Fiche_RH_17_Evenements_familiaux.pdf (0.64), Fiche_RH_10_Heures_supplementaires.pdf (0.62), Fiche_RH_25_Avance_sur_salaire.pdf (0.60)
- **Durée :** 62 s

> Vous n'avez pas d'autres obligations spécifiques dans ce cas. Vérifiez simplement que votre responsable hiérarchique a été informé de votre absence. Source : Fiche_RH_04_Arret_de_travail.pdf
