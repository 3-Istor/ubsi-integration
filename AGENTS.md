# Règles pour les agents (et pour nous)

## La boucle (à chaque session)

1. **Lire** `docs/PROGRESS.md` puis `docs/LEARNINGS.md`. Ne pas refaire ce qui est fait, ne pas répéter une erreur notée.
2. **Changer le modèle**, jamais un rendu à la main : `model/*.yaml` d'abord, puis `make explorer`.
3. **Vérifier** : `make check` doit être vert. Une nouvelle règle de cours = une règle dans `harness/check.py` **et** un test qui la casse exprès dans `tests/`.
4. **Décider par écrit** : un choix d'archi qui a une alternative crédible = un ADR (`docs/adr/NNNN-titre.md`, modèle dans `0000-template.md`).
5. **Apprendre** : toute erreur trouvée (par le harnais, un relecteur, le prof) → une ligne dans `docs/LEARNINGS.md` : ce qui s'est passé, la règle qui l'aurait évité, et si cette règle est maintenant automatisée.
6. **Passer la main** : mettre à jour `docs/PROGRESS.md` (fait, en cours, prochaine étape).

## Règles

- Le prof note **les flux** : tout flux porte `data`, `tech`, `mode`, `pattern`, et à terme `owner`.
- Une affirmation sur un produit (Salesforce, Zuora, Talend…) qui peut avoir changé se vérifie à la source et se cite.
- Ne jamais écrire le nom du client réel dont s'inspire le cas.
- Les réponses du prof vont dans `model/questions.yaml` (`answer`), avec la date.
- Relecture : une PR qui change la cible est relue par quelqu'un (humain ou agent) qui ne l'a pas écrite.
