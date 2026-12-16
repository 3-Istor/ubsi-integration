# Spec 004 · Catalogue de flux et chaîne de liaison

« Un trait avec les données qu'on va véhiculer et le type de techno » ; « chaque fois qu'il y a une rupture de protocole, vous devez expliquer comment elle fonctionne » ; « la petite chaîne de liaison qui explique chaque lien et pourquoi il est fait comme ça ».

## Format d'un flux

`id`, `from`, `to`, `data` (objet du catalogue de données), `mode`, `tech`, `pattern`, `owner`, `states`, et pour un flux à rupture de protocole une `chain` : la liste des sauts.

Exemple (F19, commande nouvelle offre → Zuora) :

| Saut | De → vers | Protocole | Ce qui se passe | Garanties |
|---|---|---|---|---|
| 1 | Magento → Kafka `order.placed.v1` | Kafka (producer) | événement publié après paiement | clé = id de compte, au moins une fois |
| 2 | Kafka → orchestrateur | Kafka (consumer group) | lecture, dédoublonnage par `orderId` + version | idempotent |
| 3 | orchestrateur → Apigee → API Zuora | HTTPS REST, OAuth2 | création de la souscription | retry avec clé d'idempotence, DLQ si rejet métier |
| 4 | Zuora → Kafka `subscription.activated.v1` | webhook → adaptateur → Kafka | confirmation | rejouable |

## Exigences

| # | Exigence | Vérifié par | Statut |
|---|---|---|---|
| F1 | Tout flux qui change de protocole (Kafka → REST, fichier → Kafka, webhook → Kafka) a une `chain` | harnais (règle à ajouter) | à faire |
| F2 | Tout saut asynchrone dit sa clé d'ordre, son idempotence, sa DLQ | revue de `chain` | à faire |
| F3 | Le catalogue est **généré** du modèle (table Markdown + page) | `make explorer` | partiel (page) |
