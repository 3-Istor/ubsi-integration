# 0006 — Un seul maître du devis : le CPQ (devis négociables Magento désactivés)

- Statut : proposé · Date : 2026-12-16 · Principe : « Un seul maître écrivain de la donnée »

## Contexte
Magento B2B sait gérer des comptes société, des prix par société et des devis négociés ; Salesforce et le CPQ aussi (recherche 01). Trois maîtres possibles pour un devis.

## Options
1. **CPQ maître** : Magento appelle le CPQ pour le prix (Apigee) ; un devis négocié passe par Salesforce/CPQ ; les devis négociables Magento restent éteints.
2. Magento maître des devis web, CPQ des devis commerciaux : deux sources, deux règles de prix.
3. Salesforce maître de tout devis, Magento simple vitrine : plus de vente en ligne autonome pour les cas simples, contraire à l'objectif du prof.

## Proposition
Option 1 : une seule mécanique de prix, ce que le prof demande (« un seul CPQ de référence… cohérent avec la facturation »).
