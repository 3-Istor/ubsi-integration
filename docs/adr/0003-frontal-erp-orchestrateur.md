# 0003 — Une façade unique devant les ERP, qui devient l'orchestrateur de commande

- Statut : proposé · Date : 2026-12-16 · Patterns : Frontal ERP, Orchestrateur métier

## Contexte
Zuora arrive en 18 mois puis se déploie en ≥ 4 ans ; les 3 ERP legacy vivent 3 à 5 ans. Salesforce, Magento et le self care ne doivent pas suivre ce calendrier.

## Options
1. Chaque front appelle le bon ERP : chaque front connaît la migration → couplage maximal.
2. Routage dans Apigee ou dans Talend : orchestration dans le middleware, anti-pattern du cours (slide 40).
3. **Application d'orchestration de commande**, alimentée par Kafka, qui route nouvelles offres → Zuora, historiques → ERP legacy, et expose contrats et factures.

## Décision
Option 3 : c'est la zone tampon qui permet aux streams CRM, digital et ERP d'avancer sans s'attendre.

## À valider
Est-ce une brique « dev spécifique » acceptable pour le prof ? (question posée)
