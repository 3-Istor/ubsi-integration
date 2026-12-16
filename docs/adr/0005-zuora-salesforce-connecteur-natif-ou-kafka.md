# 0005 — Abonnements et factures vers Salesforce : connecteur natif Zuora ou événements Kafka ?

- Statut : proposé · Date : 2026-12-16 · Principes : « Prefer asynchronous », « No bad mix of technologies », « Design for dummies »

## Contexte
Les commerciaux et le care doivent voir contrats et factures dans Salesforce. Zuora fournit un connecteur Salesforce (comptes, abonnements, factures, paiements, catalogue), lié par l'ID de compte Salesforce (recherche 01).

## Options
1. **Connecteur natif Zuora → Salesforce** : rien à construire, maintenu par l'éditeur ; mais point à point, hors du bus, consomme les limites d'API Salesforce, et ne voit pas les factures des 3 ERP legacy.
2. **Événements Kafka** (`invoice.issued.v1`, `subscription.*`) consommés par un connecteur sink Salesforce : un seul chemin pour Zuora et le legacy (via la golden copy facturation), rejouable ; mais à construire et à exploiter.
3. **Les deux** : natif pour Zuora, Kafka pour le legacy : deux mécanismes pour la même donnée.

## Proposition
Option 2 pour la cible, parce que Salesforce doit montrer **toutes** les factures (Zuora et legacy) de la même façon pendant 3 à 5 ans ; le connecteur natif peut servir en état intermédiaire S2 si le bus n'est pas prêt (zone tampon). À valider en groupe.
