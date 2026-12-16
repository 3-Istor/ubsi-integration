# 0004 — Synchrone par Apigee, asynchrone par Kafka, gros volumes par Talend ; jamais de mélange

- Statut : accepté · Date : 2026-12-16 · Principes : « Prefer asynchronous », « No bad mix of technologies », « Do not rely on ordering », « Idempotence »

## Décision
- **Apigee** : seulement les besoins temps réel d'un utilisateur (prix, éligibilité, lecture self care). Pas de logique métier.
- **Kafka** : tout fait métier (`*.v1`, clé = id de contrat ou de compte, version, consommateurs idempotents, DLQ).
- **Talend** : batch, fichiers, ERP legacy, datalake, réconciliation nocturne (« do not trust delta only »).
Contrôlé par la règle R4.
