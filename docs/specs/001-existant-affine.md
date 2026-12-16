# Spec 001 · Existant affiné (S0)

Le prof : « l'existant dont je vous ai fait un schéma simplifié, mais que vous allez préciser, parce que vous avez été obligés de le préciser ».

## Exigences

| # | Exigence | Vérifié par | Statut |
|---|---|---|---|
| E1 | Toute brique citée slides 54-55 est dans `model/applications.yaml` avec `states: [S0, …]` | revue contre la slide 54 | fait |
| E2 | Chaque flux de S0 a données, mode (batch), techno, et sa nature : ETL, accès BDD direct, ressaisie manuelle | harnais R2 + revue | partiel : la ressaisie manuelle n'est pas un flux du modèle |
| E3 | Les anti-patterns de l'existant sont nommés sur le schéma : CPQ branché en base ERP, ressaisie CPQ light → ERP, référentiel client multi-maîtres | flux `mode: direct-db` + annotations | partiel |
| E4 | Les trous de la description du prof sont comblés par des **hypothèses marquées** (`hypothesis: true`) : commande web → ERP, facture → client, alimentation d'Adobe | revue | à faire |
| E5 | Le chemin d'une commande web et celui d'une vente par un commercial passent de bout en bout dans S0 | rejeu de processus (spec 005) | à faire |

## Hypothèses à faire valider (questions au prof)

1. Les 3 eCommerce passent-ils commande à « leur » ERP en batch ?
2. Les factures sont-elles envoyées par l'ERP (papier/PDF) sans espace client ?
3. Adobe Campaign est-il alimenté par des exports manuels ou par l'ETL ?
