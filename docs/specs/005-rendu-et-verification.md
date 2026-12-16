# Spec 005 · Rendu « dessin animé » et pipeline de vérification

## Rendu

- Le modèle `model/` est traduit en système Noodle (`phases: [S0, S1, S2, S3]`, `since`/`until` par brique et par flux), une vue `map` et une vue `map-diff` qui partagent la même mise en page.
- `noodle render … -phase Sx` produit une image par état, toutes les briques à la même place : next, next, next.
- Feature Noodle correspondante : spec 011 « phases » (branche `feat/011-phases` de TheGostsniperfr/Noodle).

## Vérification, du plus automatique au plus humain

1. `make check` : règles d'architecture (R0-R6), avertissements (W1-W3), tests qui cassent chaque règle exprès.
2. Lint Noodle : un schéma illisible (traits qui traversent des boîtes, labels qui se chevauchent) n'est pas produit.
3. Rejeu des processus métier sur chaque état (à construire) : liste de flux ordonnés par processus, vérifiée par le harnais.
4. Relecture croisée par quelqu'un qui n'a pas écrit la cible, contre la grille du prof (slide 58 + transcript).
5. Après le cours : réponses du prof → `model/questions.yaml` → erreurs → `docs/LEARNINGS.md`.
