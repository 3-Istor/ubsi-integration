# 0002 — Un seul maître écrivain par objet de donnée, partage par périmètre explicite sinon

- Statut : proposé · Date : 2026-12-16 · Principe : « Un seul maître écrivain de la donnée »

## Contexte
Aujourd'hui, le client est écrit dans le référentiel legacy, le CRM et 3 ERP ; d'où « une synchronisation avec beaucoup d'anomalies ».

## Options
1. Maître unique par objet (MDM pour le client) : clair, mais Salesforce veut écrire des attributs commerciaux.
2. **Maître unique par attribut ou par périmètre**, déclaré dans `model/data-objects.yaml` (`master_split`) : abonnements et factures en Zuora pour les nouvelles offres, ERP legacy pour les historiques.
3. Multi-maîtres avec résolution de conflits : refusé, c'est l'existant.

## Décision
Option 2, contrôlée par la règle R5 du harnais.
