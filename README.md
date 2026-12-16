# UBSI Intégration : Programme Commerce

Réponse d'« intégrateur » à l'appel d'offres du cours UBSI (middlewares et urbanisation) :
la cible d'architecture d'un SI commerce B2B multi-entités, ses flux d'intégration, et les états
stables intermédiaires qui y mènent.

**Le modèle est la source unique.** Applications, flux, fonctions, données et états sont décrits en
YAML dans [`model/`](model/). Tout le reste en sort : la page d'exploration, les schémas, et bientôt
les slides. Un harnais vérifie le modèle contre les principes du cours à chaque commit.

## Démarrer

```bash
make check     # harnais d'archi + tests
make explorer  # construit explorer/dist/index.html : carte S0 → S3, catalogues, fiches technos
```

## Où est quoi

| Dossier | Contenu |
|---|---|
| [`docs/subject/`](docs/subject/) | analyse du sujet et specs v0 |
| [`sources/`](sources/) | transcript vérifié du cours du 16/12, slides des cours (pptx + texte extrait) |
| [`model/`](model/) | **le modèle** : `states`, `applications`, `flows`, `functions`, `data-objects`, `technologies`, `questions` |
| [`harness/`](harness/) | les règles d'architecture exécutables (un seul maître écrivain, pas d'accès BDD direct, pas de mauvais mélange de technos…) |
| [`tests/`](tests/) | chaque règle est testée dans les deux sens : le modèle passe, un modèle cassé exprès est refusé |
| [`explorer/`](explorer/) | la page d'étude, générée depuis le modèle |
| [`docs/adr/`](docs/adr/) | les décisions d'architecture et leurs alternatives |
| [`docs/LEARNINGS.md`](docs/LEARNINGS.md) | ce qu'on a appris, erreurs comprises : la boucle d'apprentissage |
| [`docs/PROGRESS.md`](docs/PROGRESS.md) | où on en est, et par quoi commence la prochaine session |

## Livrables attendus par le prof

1. L'existant affiné. 2. La cible : briques, rôles, flux (données + techno). 3. 1 à 2 états
intermédiaires sur le même fond de carte (« dessin animé »). Chaque rupture de protocole est
expliquée. Pas de plan projet, pas de chiffrage.

## Travailler avec une IA (Claude Code, Codex, OpenCode)

Lire [`AGENTS.md`](AGENTS.md) : la boucle à suivre et les règles du dépôt.
