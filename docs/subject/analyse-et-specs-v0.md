# Projet UBSI Intégration — Programme Commerce
## Analyse du sujet et specs v0 (brouillon, avant les questions au prof)

Sources : transcript du cours du 16/12/2026, slides 52-58 de « Principes & patterns d'intégration » (v5), cours middleware 1.2 (services) et 2.0 (cadre général), cours Urbanisation (plans de modélisation).

---

## 1. Ce qui est demandé (ce que le prof a dit)

**Le rôle.** Nous sommes un grand intégrateur (« Accenture, Capgemini ») qui répond à un appel d'offres. Ce n'est pas un projet de dev ni un plan projet. C'est **de l'architecture d'intégration en avant-vente**.

**Les livrables (≈ 4 slides)**, idéalement « en dessin animé » sur **un fond de carte commun** : quand on fait suivant, suivant, on voit les briques apparaître ou disparaître au même endroit.

1. **L'existant affiné** : le schéma simplifié du prof, précisé.
2. **La cible** : chaque brique, ce qu'elle fait, et les flux entre briques.
3. **1 ou 2 états intermédiaires** (« photos » d'états *stables* du SI, max 3 entre début et fin, fin comprise), éventuellement plusieurs trajectoires.

**Ce qui compte pour la note : les flux.**
- Un flux n'est pas un trait : il porte **les données véhiculées** et **la techno d'intégration** (API Apigee, ETL Talend, Kafka, golden copy, fichiers…).
- **À chaque rupture de protocole, expliquer comment elle fonctionne** : la « petite chaîne de liaison » qui justifie chaque lien.
- Contrairement au TP (points à points directs sans techno d'intégration), il faut ici **utiliser les middlewares**.
- Justifier les patterns choisis (slide 58).

**Le découplage, c'est le cœur de la partie 2.** Les streams doivent pouvoir livrer sans dépendance linéaire : un stream en avance ou en retard ne bloque pas les autres grâce à des **zones tampons** et des **modes hybrides intermédiaires**.

**Ce qui n'est pas demandé**
- Le switch technique entre états (on suppose une bascule instantanée, le week-end ; en B2B, 95 % des ventes se font hors week-end).
- Le chiffrage (mais le prof aimerait un ordre de grandeur du coût du programme pour comparer).
- Le planning (utile pour nous, pas livrable).
- Le setup des progiciels : Salesforce = bloc de 12-18 mois sur 3 entités ; Zuora = 18 mois pour le socle, ≥ 4 ans pour 3 entités.

**« Pas du dual run ».** C'est des **vases communicants** : l'ancien continue sur ce que le nouveau ne traite pas (ou plus). On change une roue, puis un moteur. Le double run ne sert qu'en phase de recette.

**Calendrier.** Les questions se posent maintenant ; une première esquisse de cible commence en cours. Au prochain cours : réponses aux questions complémentaires, puis on finit la cible et on fait les états intermédiaires. Groupes de 5-6 personnes, stables.

---

## 2. Contexte métier (synthèse)

- Groupe B2B multi-entités (sociétés rachetées, pratiques historiques propres) : **3 lignes de produits** de contenus pro (santé, droit… → livres devenus texte navigable, cherchable, lu par l'IA) et services documentaires, vendus **par abonnement**.
- **5 pays**, entités juridiques distinctes ; France d'abord. CA ≈ 1 Md€ (montant exact à confirmer).
- **Les marques restent** (type Vidal, Dalloz), mais **le commerce est mutualisé** : un seul CRM (sales + care, ouvert aux call centers partenaires), un seul CPQ, un seul socle digital, **un seul espace client multi-marques** (le client choisit : vue cloisonnée par marque ou unifiée, une facture ou plusieurs).
- **Vision data-centric** : une seule vérité client pour tous, quel que soit le canal d'entrée (« vous avez fait une demande en digital, votre compte est actif, je vous envoie l'URL »).
- **Capacité d'acquisition** : pouvoir intégrer d'autres sociétés plus tard → la cible doit **absorber une N+1ème entité** (c'est un critère de qualité implicite fort).
- Données d'usage des services : hors scope, mais à rendre exploitables (care, fidélisation).

---

## 3. Existant (à affiner : c'est le livrable 1)

| Brique | État | Intégration actuelle |
|---|---|---|
| eCommerce ×3 | même socle technique, 3 instances, offre modélisée différemment | batch / ETL |
| Marketing digital | Adobe Campaign, 3 instances, pratiques hétérogènes, campagnes mail de masse, bases faites à la main | batch |
| CRM legacy (français, en voie de disparition) | CPQ « light » intégré : grille de 10 000 lignes et 18 critères, ressaisie dans l'ERP | batch journalier |
| CPQ legacy ×2 (« 1½ » : un socle, deux déclinaisons) | **branché directement sur la base de 2 ERP** (jusqu'au brouillon de commande) | accès BDD direct ← **anti-pattern du cours** |
| ERP ×3 | un par ligne de produits, progiciels devenus du spécifique, en voie d'obsolescence ; portent aussi le **catalogue produit** (pas de référentiel produit) | ETL |
| Référentiel client | dev spécifique de 10 ans, « unifié » mais cloisonné par entité, doublons, clients et prospects mélangés, contacts non qualifiés | ETL, synchro pleine d'anomalies |
| Data platform | datalake brut (données ERP en vrac, un peu de CRM), quelques datamarts BI | ETL |

**À préciser dans « l'existant affiné »** : quels ERP alimentent quel eCommerce, où naît une commande web, comment la facture remonte à l'espace client (s'il existe), qui maîtrise le client aujourd'hui (le principe « un seul maître écrivain » est violé partout).

---

## 4. Cible donnée par le prof

| Domaine | Brique cible | Statut |
|---|---|---|
| eCommerce | Magento, un seul core décliné / instancié par marque | décidé |
| Self care | dev spécifique, unifié, quelques spécificités par entité | décidé |
| App mobile | dev spécifique iOS + Android, « IA ready », usage des services + self care | décidé |
| IAM clients/prospects | **Okta**, fédération d'identité pour les grands comptes | décidé |
| IAM collaborateurs | **Microsoft Entra ID** (« Azure ») | décidé |
| CRM | **Salesforce** (sales + care) | décidé |
| CPQ | Salesforce CPQ **et/ou** Zuora CPQ | **ouvert** |
| Référentiel produit | à créer (inexistant aujourd'hui) | **TBD** |
| Référentiel client | nouvel outil + gestion RGPD (consentements, exercice des droits) | **TBD** |
| Marketing digital | Adobe Campaign conservé + **CDP** à côté | CDP **TBD** |
| ERP / facturation | **Zuora** unique, les 3 ERP vivent encore 3 à 5 ans | décidé |
| Data | un seul socle datalake/BI, **seule source de la donnée client** (?!), sur l'existant AWS | décidé (à clarifier) |
| Intégration | **Talend** (ETL), **Kafka** (async/événementiel), **Apigee** (API management interne + externe) | imposé |
| Dev spécifique | stack libre, homogène (BDD + serveur d'app + front SPA) | libre |

> ⚠️ **Fait nouveau qui pèse sur le choix du CPQ** : Salesforce ne vend plus de licences Salesforce CPQ aux nouveaux clients (« end of sale », pas « end of life ») ; son successeur est Revenue Cloud Advanced. Un nouveau client en 2027 ne peut donc plus partir sur « le CPQ de Salesforce » classique : c'est Revenue Cloud ou Zuora CPQ. Bon argument d'intégrateur à placer dans la réponse.

---

## 5. Lecture « intégrateur » : les briques qui manquent

Le prof a dit : « il en manque, il y en a qui ne sont pas matérialisées ». Candidats :

1. **MDM client** (match & merge des 3 entités + prospects achetés) → pattern *Fédération de référentiels* du cours, puis *Golden copy* diffusée par API, Kafka et fichiers.
2. **Référentiel produit / catalogue d'offres** (PIM/PCM) : aujourd'hui dans les ERP. Il faut **un seul maître écrivain de l'offre** qui alimente Magento ×N, CPQ, Zuora et les 3 ERP legacy pendant la transition (traduction des nouvelles offres en codes legacy ? ou nouvelles offres uniquement dans Zuora ?).
3. **CMP / consent management** (RGPD by design) : consentements par finalité (prospection, opt-in nouveautés/up-sell, finalité contractuelle), propagés à Adobe, CDP, Salesforce, call centers partenaires.
4. **Couche d'orchestration commande** (*Orchestrateur métier* du cours) : une commande web ou un devis signé doit être routé vers Zuora (nouvelles offres) **ou** vers l'ERP legacy (offres historiques, avenants, upsell sur un abonnement existant). C'est **la zone tampon clé** du lotissement.
5. **Agrégation de facturation pour l'espace client** (golden copy factures/contrats multi-ERP) : sinon le self care unifié dépend de 4 systèmes de facturation.
6. **Event backbone** : topics Kafka métier versionnés + schema registry, DLQ et recyclage (pattern *Errors & recycling*), corrélation et monitoring des flux.
7. **Provisioning des droits d'accès** aux services digitaux (« votre compte est actif, voici l'URL ») : la commande déclenche l'ouverture des droits, avec Okta et les plateformes de contenu. Hors scope ou pas ? **→ question**.
8. **Paiement / PSP** (eCommerce + prélèvements B2B) : Zuora Payments ?

---

## 6. Premiers principes de la cible (à justifier slide par slide)

Rattachés au cours, pour que chaque choix se défende :

- **Un seul maître écrivain par donnée** : client = MDM (golden record) ; compte, opportunité et devis = Salesforce ; offre/produit = référentiel produit ; abonnement et facture = Zuora (et ERP legacy pour leur stock) ; consentement = CMP ; comportement = CDP.
- **Pas d'accès direct aux données** : on supprime le CPQ-dans-la-base-ERP ; tout passe par Apigee (sync) ou Kafka (async).
- **Préférer l'asynchrone** : événements métier (`CustomerUpserted`, `QuoteAccepted`, `OrderPlaced`, `SubscriptionActivated`, `InvoiceIssued`, `ConsentChanged`) sur Kafka. Le synchrone est réservé au pricing en direct, à l'éligibilité et à la lecture du self care, via Apigee (front/back API : BFF devant le legacy).
- **Idempotence, désordre et pas de delta seul** : clé métier et version sur chaque événement, consommateurs idempotents, réconciliation Talend nocturne en « voiture balai » entre MDM, Salesforce et Zuora.
- **Golden copy** pour les gros consommateurs batch (Adobe, datalake) : Talend en fichiers, Kafka pour les consommateurs temps réel, API pour les consommateurs stateless.
- **Frontal ERP** : les 3 ERP legacy + Zuora cachés derrière **une façade unique** (API et événements « commande », « contrat », « facture »). C'est elle qui rend la migration ERP invisible aux streams CRM, digital et data → **le découplage demandé en partie 2**.
- **Ne pas mélanger les écosystèmes** : pas de synchrone sur Kafka, pas d'orchestration métier dans Apigee ou dans un ETL (anti-pattern « orchestrateur dans l'ESB »).

---

## 7. Catalogue de flux v0 (à valider)

Format attendu par le prof : émetteur → récepteur, données, mode, techno, pattern, et chaque rupture de protocole.

| # | De → vers | Données | Mode | Techno (chaîne) | Pattern |
|---|---|---|---|---|---|
| F01 | Sources (ref. legacy, Salesforce, Magento, fichiers achetés) → MDM | client, prospect, contact | async + batch | Kafka (CDC Debezium/connecteur) · Talend (fichiers) | Fédération de référentiels |
| F02 | MDM → consommateurs | golden record client | event + API + fichier | Kafka `customer.v1` · Apigee `/customers` · Talend → S3 | Golden copy |
| F03 | Référentiel produit → Magento ×N, CPQ, Zuora, ERP legacy | offre, prix catalogue, mapping de codes legacy | event + batch | Kafka `offer.v1` · Talend pour les ERP legacy | Golden copy |
| F04 | Magento / self care → CPQ | configuration → prix | sync | Apigee → API pricing | Digital front & back |
| F05 | Salesforce (devis accepté) / Magento (panier payé) → orchestrateur commande | commande | async | Kafka `order.placed.v1` | Orchestrateur métier |
| F06 | Orchestrateur → Zuora ou ERP legacy | souscription / avenant | async → sync | Kafka → adaptateur → API Zuora / Talend → ERP | Frontal ERP (rupture de protocole à expliquer) |
| F07 | Zuora + ERP legacy → self care, Salesforce | contrats, factures, paiements | event + API | Kafka `invoice.issued.v1` → golden copy facturation → Apigee | Golden copy |
| F08 | CMP → Adobe, CDP, Salesforce, call centers | consentements par finalité | event | Kafka `consent.v1` (+ API de contrôle avant envoi) | Pub/sub |
| F09 | CDP ↔ Adobe Campaign | audiences, segments, réactions | batch + event | connecteurs natifs / Talend | Data prep |
| F10 | Tous → datalake AWS | tout | batch + stream | Talend · Kafka Connect S3 | Datalake & BI (bronze/silver/gold) |
| F11 | Okta ↔ apps clients ; Entra ID ↔ apps internes | identité | sync | OIDC / SAML, fédération grands comptes | Authentification |
| F12 | Commande activée → plateformes de services | droits d'accès | async | Kafka `entitlement.v1` | (à confirmer) |

---

## 8. Pistes d'états intermédiaires (idées, à tester)

- **S0 – existant affiné.**
- **S1 – « on pose le système nerveux »** : Kafka, Apigee et Talend en place ; MDM client en lecture (golden copy alimentée depuis le référentiel legacy) ; Salesforce déployé sur une entité, CRM legacy pour les deux autres ; **façade ERP** devant les 3 ERP (rien ne change derrière).
- **S2 – « nouvelles offres »** : référentiel produit + CPQ + Zuora pour les **seules nouvelles offres** ; l'orchestrateur route nouvelles → Zuora, historiques → ERP legacy (vases communicants) ; Magento fusionné ; self care lit la golden copy facturation multi-ERP.
- **S3 – cible** : MDM maître, CDP + CMP, ERP legacy décommissionnés au fil des renouvellements, CRM legacy éteint.
- **Trajectoire alternative** : MDM client d'abord (risque minimal, valeur data immédiate) **vs** Salesforce d'abord (valeur métier visible). À comparer dans la présentation : le prof l'a ouvert explicitement.

**Test de « stabilité » de chaque état** (notre vérification) : chaque donnée a exactement un maître écrivain, chaque consommateur a une source pour chaque donnée dont il a besoin, aucun flux ne pointe vers une brique absente, et les processus métier clés (vendre en ligne, vendre via un commercial, facturer, servir un client, faire une campagne) passent de bout en bout.

---

## 9. Proposition de pipeline de vérification (pour « totalement correct et valide »)

1. **Le modèle comme source unique** : applications, données, flux et états décrits en YAML (Noodle). Les 4 slides et le catalogue de flux sont **générés**, jamais dessinés à la main → ils ne peuvent pas diverger.
2. **Règles d'architecture exécutables** (fitness functions), tirées des principes du cours : un seul maître écrivain par donnée et par état ; pas d'accès BDD direct dans la cible ; chaque flux a données, mode, techno, pattern et owner ; chaque rupture de protocole a un adaptateur nommé ; pas de synchrone sur Kafka ; chaque événement a une clé d'idempotence.
3. **Rejeu des processus métier** sur chaque état (« le parcours d'une commande web existe-t-il de bout en bout en S2 ? ») → sorties en diagrammes de séquence.
4. **Preuve exécutable optionnelle** : un mini-banc docker-compose (Kafka + schema registry + quelques stubs) qui joue les flux clés, avec tests d'idempotence, de désordre et de DLQ. Ça montre que les flux sont *possibles*, pas seulement dessinés.
5. **Relecture croisée** par un agent qui n'a pas produit le modèle, contre la grille du prof (slide 58 + transcript).

---

## 10. Noodle : ce qui existe et ce qui manque

**Existe déjà** : vues topology, sequence, landscape, catalog et matrix ; `status: planned|deprecated` + `target` ; `state: diff` (ajouts et suppressions sur fond grisé, même layout) ; primitives messaging (queues en tuyaux, routes broker, DLQ) ; lint qui refuse un diagramme illisible.

**Manque pour ce projet** (features à ajouter, si validé) :
1. **Plateaux N-états** : `phases: [S0, S1, S2, S3]` et `since` / `until` par élément et par flux, plus une vue `at: S2` qui rend un état sur **le même fond de carte** → exactement le « dessin animé » du prof. Aujourd'hui, `planned/deprecated` ne gère qu'un avant/après.
2. **Flux d'intégration riches** : `data`, `mode` (sync / async / batch), `pattern`, `via: [apigee, kafka:topic, talend-job]` (la chaîne de liaison), `owner` ; le label et le catalogue en découlent.
3. **Vue catalogue de flux** (tableau généré) et **vue « chaîne de liaison »** d'un flux (chaque saut et chaque rupture de protocole).
4. **Règles d'archi en lint** (`noodle check`) : celles du §9.2.
5. **Export animé** : une séquence de slides ou un SVG/HTML qui enchaîne S0 → S3 (rejoint les phases 2 et 4 de la roadmap Noodle).
