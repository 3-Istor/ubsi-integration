# Spec 003 · États intermédiaires (S1, S2)

« Comment on fait pour bouger les projets sans qu'ils soient tous dans une dépendance linéaire » ; « des zones tampons pour fonctionner dans des modes hybrides » ; « des photos d'états stables » ; « pas du dual run : des vases communicants ».

## Exigences

| # | Exigence | Vérifié par | Statut |
|---|---|---|---|
| I1 | Chaque état est **stable** : pas de flux vers une brique absente, pas de brique isolée | harnais R1, R6 | fait |
| I2 | Chaque état fait tourner les processus clés de bout en bout : vendre en ligne, vendre par un commercial, facturer, servir un client, lancer une campagne | rejeu de processus (spec 005) | à faire |
| I3 | Pour chaque donnée, un seul maître **dans chaque état** (pas seulement dans la cible) | harnais : R5 étendu par état | à faire |
| I4 | Chaque état nomme ses **zones tampons** : la brique qui absorbe le retard d'un stream (façade ERP, golden copy, adaptateur CRM legacy → événements) | annotation par état | à faire |
| I5 | Test de découplage : pour chaque stream, « s'il a 6 mois de retard, qu'est-ce qui casse ? » a une réponse écrite | `docs/specs/003-decouplage.md` (à écrire) | à faire |
| I6 | Deux trajectoires comparées au moins (MDM d'abord vs Salesforce d'abord) | ADR | à faire |
| I7 | Vases communicants : à chaque état, chaque périmètre (entité × offre) est servi par un seul système | tableau périmètre × état | à faire |
