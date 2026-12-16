# Progress

## Fait (16/12/2026)
- Transcript vérifié du cours, slides extraites (`sources/`).
- Analyse et specs v0 (`docs/subject/`).
- Modèle v0 : 24 briques, 33 flux, 4 états (S1 et S2 = pistes), 21 fonctions, 14 objets de données.
- Harnais : 7 règles bloquantes + 3 warnings, 10 tests. Page d'étude générée depuis le modèle.

## Fait (16/12/2026, soir)
- Specs par livrable (`docs/specs/001` à `005`), recherches outils et RGPD (`docs/research/`), ADR-0005 et ADR-0006, 3 questions de plus pour le prof.
- Noodle : feature « phases » (spec 011) sur la branche `feat/011-phases`, pour le dessin animé.

## En cours
- Poser les questions au prof (`model/questions.yaml`, 12 questions classées).

## Prochaine session
1. Reporter les réponses du prof dans `model/questions.yaml`, puis mettre à jour modèle et ADR.
2. Affiner l'existant (S0) : flux manquants (commande web → ERP, facture → client).
3. Business owners des flux (W2).
4. Générer le système Noodle depuis `model/` (spec 005) et rendre S0 → S3 ; rendus Noodle : plateaux S0 → S3 sur le même fond de carte (features Noodle à ajouter, voir `docs/subject/analyse-et-specs-v0.md` §10).
5. Chaîne de liaison détaillée des flux à rupture de protocole (Kafka → API Zuora, Talend → Kafka).
