# 0001 — Le modèle YAML est la source unique ; schémas et page en sont générés

- Statut : accepté · Date : 2026-12-16 · Principe : « Documentation, documentation… », « Tests, tests… »

## Contexte
Le livrable, c'est 4 slides « en dessin animé » sur un fond de carte commun, avec des flux justifiés un par un. À la main, 4 schémas divergent dès la première modification.

## Options
1. Schémas dessinés à la main (draw.io, PowerPoint) : rapide au début, incohérences garanties ensuite, rien à tester.
2. **Modèle en YAML + rendus générés** (page d'étude, puis Noodle pour les schémas) : coût initial, mais une seule vérité, vérifiable par le harnais.
3. Outil d'archi d'entreprise (Archi/ArchiMate) : riche, mais lourd pour un groupe de 5-6 et peu scriptable.

## Décision
Option 2. Le même modèle donne la carte de chaque état, les catalogues et le contrôle.

## Conséquences
Toute modification passe par `model/`. Les rendus Noodle (prochaine étape) remplaceront la carte simplifiée de la page.
