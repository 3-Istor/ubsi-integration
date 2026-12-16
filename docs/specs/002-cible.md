# Spec 002 · Cible (S3)

« Il faut que vous disiez ce que font chacune de ces briques et les flux qui relient ces briques », « avec quelle technologie et quels outils, éventuellement en réutilisant quoi de l'existant ».

## Exigences

| # | Exigence | Vérifié par | Statut |
|---|---|---|---|
| C1 | Chaque brique cible a un rôle d'une ligne et les fonctions qu'elle porte (catalogue des fonctions) | `model/functions.yaml` : toute fonction a une brique cible | fait (v0) |
| C2 | Chaque objet de données a **un** maître écrivain, ou un partage par périmètre explicite | harnais R5 | fait |
| C3 | Aucun accès direct en base entre applications | harnais R3 | fait |
| C4 | Synchrone = Apigee, asynchrone = Kafka, batch = Talend, sans mélange | harnais R4 | fait |
| C5 | Chaque flux cible a un pattern du cours (golden copy, frontal ERP, orchestrateur…) | harnais W1, test `test_every_target_flow_has_pattern` | fait |
| C6 | Chaque flux cible a un business owner | harnais W2 | à faire (décision de groupe) |
| C7 | Les briques ajoutées à la liste du prof (MDM, référentiel produit, CMP, orchestrateur commande) sont justifiées par un ADR | `docs/adr/` | partiel : ADR-0003 |
| C8 | Les connecteurs natifs éditeur (Zuora ↔ Salesforce, Salesforce → Kafka) sont soit utilisés, soit écartés par écrit | ADR-0005 | proposé |
| C9 | RGPD by design : base légale et source par contact, CMP consultée avant tout envoi | flux CMP → Adobe/CDP/Salesforce ; recherche 02 | partiel |
| C10 | Une nouvelle acquisition (N+1ᵉ société) s'ajoute sans changer l'architecture | revue : liste de ce qu'il faut faire pour l'ajouter | à faire |

## Ouvert (questions au prof, `model/questions.yaml`)

Datalake « seule source de la donnée client » ; choix du CPQ ; nouvelles offres seulement dans Zuora ; ouverture des droits d'accès ; paiement.
