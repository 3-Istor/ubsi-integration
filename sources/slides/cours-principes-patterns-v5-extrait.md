<!-- Slide number: 1 -->
# UBSIPrincipes & patterns d’intégration

JC Ferry

(promotion 2023)
middlewares pour les applications d'entreprise
date
slide 1

### Notes:

<!-- Slide number: 2 -->
# Principes & patternsPourquoi ?
Un SI qui repose très fortement sur l’integration

Une combinatoire assez explosive

Des solutions technologiques aux cycles de vie de plus en plus courts

Des échecs cuisants…

 Un besoin de “gouverner” l’intégration
middlewares pour les applications d'entreprise
date
slide 2

### Notes:

<!-- Slide number: 3 -->
# Principes & patternsComment ?
Des principes pour permettre à chacun de raisonner localement

Des patterns qui sont des exemples de référence dont il est bon de s’inspirer
middlewares pour les applications d'entreprise
date
slide 3

### Notes:

<!-- Slide number: 4 -->
# Principes d’urbanisation
Un seul maître écrivain de la donnée

Revenir à la source de chaque donnée

Separation of concerns – “Need to know”

Service orientation

Zones d'urbanisation

middlewares pour les applications d'entreprise
date
slide 4

### Notes:

<!-- Slide number: 5 -->
# Principes d’urbanisationUn seul maître écrivain de la donnée

middlewares pour les applications d'entreprise
date
slide 5

### Notes:

<!-- Slide number: 6 -->
# Principes d’urbanisationRevenir à la source de la donnée

middlewares pour les applications d'entreprise
date
slide 6

### Notes:

<!-- Slide number: 7 -->
# Principes d’urbanisationSeparation of concerns

middlewares pour les applications d'entreprise
date
slide 7

### Notes:

<!-- Slide number: 8 -->
# Principes d’urbanisation(Micro)Service orientation
Construire des ensembles applicatifs qui exposent et consomment des services

Ne pas échanger des données pour « répliquer » les données (et les) services localement dans chaque application

Mutualiser les besoins pour faire émerger un « vrai » service, simple à consommer
middlewares pour les applications d'entreprise
date
slide 8

### Notes:

<!-- Slide number: 9 -->
# Principes d’urbanisationRespect des zones d'urbanisme
Découpler (digital) front / back

Alimenter la zone data

Utiliser les référentiels d'entreprise

Assurer le découplage des périmètres

Maîtriser la complexité des systèmes centraux
middlewares pour les applications d'entreprise
date
slide 9

### Notes:

<!-- Slide number: 10 -->
# Principes d’intégration
Pas d’accès direct aux données d’une application

Pas de partage (implicite) de données

Un (business) owner pour chaque traitement

Pas de solution centrale unique magique

Documentation, Documentation, Documentation…

Tests, tests, tests, tests (d’intégration) …
middlewares pour les applications d'entreprise
date
slide 10

### Notes:

<!-- Slide number: 11 -->
# Principes d’intégrationNe pas accéder directement aux données

middlewares pour les applications d'entreprise
date
slide 11

### Notes:

<!-- Slide number: 12 -->
# Principes d’intégrationNe pas partager des données

middlewares pour les applications d'entreprise
date
slide 12

### Notes:

<!-- Slide number: 13 -->
# Principes d’intégrationUn business owner pour chaque traitement

?

middlewares pour les applications d'entreprise
date
slide 13

### Notes:

<!-- Slide number: 14 -->
# Principes d’intégrationPas de solution magique centrale

middlewares pour les applications d'entreprise
date
slide 14

### Notes:

<!-- Slide number: 15 -->
# Principes d’intégrationDocumentation, Documentation,….
Identifier explicitement les applications

Identifier explicitement les flux d’intégration

Documenter les formats et les contrats de services

Connaître les clients de ses services

Suivre les usages
middlewares pour les applications d'entreprise
date
slide 15

### Notes:

<!-- Slide number: 16 -->
# Principes d’intégrationTests, tests, tests, …
Les tests d’intégration sont rendus complexes
par la multiplicité des acteurs & compétences,
par la complexité des (souvent nombreuses) technologies

Les tests prennent (beaucoup) de temps dans le cadre de l’intégration au SI

Les tests doivent au plus tôt gérer des données « réelles »
En volumétrie
En « qualité »

La constitution d’un environnement de test est souvent un sujet à part entière

Tester en mode projet pour la première « MEP », mais surtout tester la non régression de manière automatisée
middlewares pour les applications d'entreprise
date
slide 16

### Notes:

<!-- Slide number: 17 -->
# Principes techniques
It will (always) fail

It will change (often)

Idempotence – At least once, possibly many

Prefer asynchronous over synchronous

Do not rely on ordering

Do not trust delta only

Design for dummies,

Messaging is NOT for dummies,

No bad mix of technologies

middlewares pour les applications d'entreprise
date
slide 17

### Notes:

<!-- Slide number: 18 -->
# Principes d’intégrationIt will always fail
Pour de nombreuses raisons :
Erreurs & incidents techniques
Erreurs applicatives
Erreurs fonctionnelles et métier

Design to handle failures smartly
Générer des erreurs explicites
Préparer les modes opératoires pour les remédier
Outiller la reprise
Prévoir les effets boule de neige

middlewares pour les applications d'entreprise
date
slide 18

### Notes:

<!-- Slide number: 19 -->
# Principes d’intégrationIt will change (often)
Pour de nombreuses raisons :
Erreurs & incidents techniques
Erreurs applicatives
Erreurs fonctionnelles et métier
Gérer les évolutions
Versionner les traitements d’intégration
Versionner les contrats d’interface
Assurer la compatibilité arrière
Anticiper les évolutions dans les contrats de service
Anticiper la cohabitation de plusieurs versions
Gérer la migration des clients
Communiquer, planifier, accompagner

middlewares pour les applications d'entreprise
date
slide 19

### Notes:

<!-- Slide number: 20 -->
# Principes d’intégrationIdempotence – at least once
Il est difficile, mais faisable, de ne pas perdre de données
En tout cas d’en perdre le moins possible

Il est très difficile, et dans le cas général impossible de garantir l’intégrité transactionnelle des échanges

Donc tout échange doit pouvoir être rejoué sans générer d’incident et être « prévu » dans les contrats d’interface

middlewares pour les applications d'entreprise
date
slide 20

### Notes:

<!-- Slide number: 21 -->
# Principes d’intégrationPrefer asynchronous over synchronous
Les échanges asynchrones limitent (fortement) le couplage entre les systèmes

Couplages en termes de disponibilité et de performances

Mais aussi couplage en termes d’évolutions

Ce n’est pas parce qu’on fait des APIs qu’elles doivent être nécessairement être utilisées dans des échanges synchrones entre les applications

middlewares pour les applications d'entreprise
date
slide 21

### Notes:

<!-- Slide number: 22 -->
# Principes d’intégrationDo not rely on ordering
Les échanges (surtout) asynchrones ne garantissent dans le cas général l’ordre de traitement

L’ordre apparent des données dans l’application source ne préjuge pas forcément de l’ordre d’extraction

L’ordre d’extraction ne préjuge pas de l’ordre de transport

L’ordre de transport ne préjuge pas de l’ordre d’intégration et/ou de traitement aval

Prévoir une gestion explicite appli!cative des échanges out of ordre
middlewares pour les applications d'entreprise
date
slide 22

### Notes:

<!-- Slide number: 23 -->
# Principes d’intégrationDo not trust delta only
Les échanges qui ne traitent que ce qui a été changé sont évidemment (beaucoup) plus efficace et fluides

Mais… il y aura des erreurs (cf points précédents)

Il faut des mécanismes de reprise et de resynchronisation

Soit en procédure de resynchronisation exceptionnelle

Soit par des processus fonctionnels de « voiture balai »

A minima il faut des outils de contrôle de cohérence
middlewares pour les applications d'entreprise
date
slide 23

### Notes:

<!-- Slide number: 24 -->
# Principes d’intégrationDesign for dummies
L’intégration entre systèmes applicatifs est complexe en soit (alignement, coordination, différences technologiques, …)

La complexité technologique de l’intégration doit être limitée pour ne pas accentuer cette complexité

Il faut également penser que les technos modernes d’aujourd’hui seront les technologies obsolètes de demain

Ceux qui exploitent ou maintiennent les solutions ne sont pas les génies qui les ont créées
middlewares pour les applications d'entreprise
date
slide 24

### Notes:

<!-- Slide number: 25 -->
# Principes d’intégrationMessaging & event is not for dummies
La gestion à base de message et encore plus à base d’événements est structurellement beaucoup plus complexe à appréhender

Il y a un « ticket d’entrée » assez lourd à l’introduction d’un socle de messaging dans toutes les équipes de la DSI
Conception purement « métier »
Développement
Architecture technique
Exploitation

Il faut donc s’assurer avant d’opter pour ces solutions de la maturité des équipes et à limiter le nombre des technologies de ce type
middlewares pour les applications d'entreprise
date
slide 25

### Notes:

<!-- Slide number: 26 -->
# Principes d’intégrationNo bad mix of technologies
Chaque éco système a ses règles, il est mauvais de les mélanger dans les scénarios d’intégration

Exemple #1 : Synchronous over asynchronous
Exemple #2 : Eco système « data »
Exemple #3 : Eco système « microsoft »
Exemple #4 : Eco système « ESB »

middlewares pour les applications d'entreprise
date
slide 26

### Notes:

<!-- Slide number: 27 -->
# Patterns
Un pattern est un modèle général éprouvé qui correspond à des cas d’usage assez fréquents

On distingue plusieurs niveaux de patterns
Pattern d’urbanisation
Pattern d’intégration

“Anti patterns” : Presque aussi important que des patterns, des modèles d’intégration qui ne fonctionnent pas “vraiment” au niveau opérationnel
middlewares pour les applications d'entreprise
date
slide 27

### Notes:

<!-- Slide number: 28 -->
# Patterns d’urbanisation
Fédération de référentiels

Golden Copy

Digital front & back APIs

Frontal ERP

Orchestrateur métier

DataPrep

Business Intelligence

middlewares pour les applications d'entreprise
date
slide 28

### Notes:

<!-- Slide number: 29 -->
# Patterns d’urbanisationFédération de référentiels – le problème
La fédération de référentiels est un cas d’usage fréquent dans les SI complexes et riches, où on a le besoin de fédérer plusieurs sources de données non coordonnées pour établir la « meilleure » vérité concernant un référentiel
Dans les cas simples et « bien urbanisés », il s’agit d’une simple consolidation / aggrégation
Mais dans le cas général on doit passer par un véritable processus de « match & merge »
Cas d’usages fréquents : identités, client, produit
middlewares pour les applications d'entreprise
date
slide 29

### Notes:

<!-- Slide number: 30 -->
# Patterns d’urbanisationFédération de référentiels – le problème

![null](Picture2.jpg)

<!-- Slide number: 31 -->
# Patterns d’urbanisationFédération de référentiels – le pattern
E

T

L
Source 1
MDM
Source 2
Golden
Staging
Match
Merge
Source 3
Source 4
middlewares pour les applications d'entreprise
date
slide 31

### Notes:

<!-- Slide number: 32 -->
# Patterns d’urbanisationGolden copy – le problème
Un système maître naturel d’une donnée qu’on a besoin de largement partager
Par la nécessité de massifier le traitement pour une prise en compte globale des sources

Avec des consommateurs très différents
Des « vieux » systèmes capables uniquement de prendre en compte les données par batches
Des applications ou solutions plus modernes capables d’intégrer les données en « temps réel »
Des besoins d’usage d’API de consommateurs stateless

Cas d’usage :
la plupart des référentiels d’entreprise (fédérés ou non), souvent enclavés dans des systèmes back legacy
Mais également des données transactionnelles structurellement partagées par de nombreux outils qui « consomment » une donnée très critique
middlewares pour les applications d'entreprise
date
slide 32

### Notes:

<!-- Slide number: 33 -->
# Patterns d’urbanisationGolden copy – le pattern
API
Consumer 1
Event

ESB,
Kafka,
…
ETL
Consumer 2
Golden Copy
Files
Source
Consumer 3
Event

ESB
Kafka
…
Consumer 4
middlewares pour les applications d'entreprise
date
slide 33

### Notes:

<!-- Slide number: 34 -->
# Patterns d’urbanisationDigital front & back APIs – le problème
Un système front offre un parcours digital « fluide » (UX) à ses clients sur différents supports (mobile, web, …)
Ces fronts géniaux ont peu/pas de capacités d’assemblage de plusieurs services
Souvent ces services ont des besoins très spécifiques de chaque page ou étape d’interaction

Avec des services élémentaires très différents
Des « vieux » systèmes avec des contraintes de données d’entrée et des formats de sorties pas du tout « json » (plutôt XML)
Des besoins d’enchaînements de plusieurs appels pour enrichir ou compléter les données
Des besoins d’usage d’API de consommateurs stateless

Cas d’usage :
Le checkout dans un site eCommerce
Front digital d’une plateforme de services (ex : Rb&B, …)

middlewares pour les applications d'entreprise
date
slide 34

### Notes:

<!-- Slide number: 35 -->
# Patterns d’urbanisationDigital front & back APIs – le pattern
Partners
Mobile App
Web Site
API
ESB
Legacy System 1
Legacy System 2
Legacy System 3
Legacy System 3
middlewares pour les applications d'entreprise
date
slide 35

### Notes:

<!-- Slide number: 36 -->
# Patterns d’urbanisationERP ou solution SaaS – le problème
Certains systèmes sont des solutions « sur étagère » avec leur propre écosystème et ont un poids très important dans le SI
Ils forment un point d’accumulation de beaucoup de flux
Ils ont leur propre langage qui n’est pas naturellement aligné

La spécificité de ce besoin :
Beaucoup de flux en « étoile »
Des transformations assez lourdes et complexes
Un besoin fort de contrôle centralisé des échanges
Volonté d’isolation du SI d’une trop forte dépendance à un outil tiers par ailleurs central

Cas d’usage :
ERP Finance/comptable
CRM SalesForce

middlewares pour les applications d'entreprise
date
slide 36

### Notes:

<!-- Slide number: 37 -->
# Patterns d’urbanisationERP ou solution SaaS – le pattern
Application
Métier 3
Application
Métier 1
Application
Métier 2
ESB / ETL / API

ERP ou Service SaaS
middlewares pour les applications d'entreprise
date
slide 37

### Notes:

<!-- Slide number: 38 -->
# Patterns d’urbanisationOrchestrateur métier – le problème
Un orchestrateur de plusieurs systèmes pour articuler un processus métier entre plusieurs acteurs et étapes :
Des événements issus de plusieurs systèmes
Plusieurs systèmes acteurs et distribués à coordonner
Des partenaires externes à coordonner

La spécificité de ces besoins :
Une interaction événementielle, très « temps réel »,
Un state diagram complexe et très combinatoire,
Beaucoup de systèmes connectés, avec des disponibilités et modalités d’interaction très différents,
Une quasi impossibilité à prédire l’ordre des événements,
Une exigence de robustesse et de niveau de service

Cas d’usage :
Checkout (principalement synchrone)
(Distributed) Order Management System (fortement asynchrone)
Middle finance (Transaction Settlement) (fortement asynchrone)
Transportation Management System (fortement asynchrone)
middlewares pour les applications d'entreprise
date
slide 38

### Notes:

<!-- Slide number: 39 -->
# Patterns d’urbanisationOrchestrateur métier – le pattern
Application
Métier 3
Application
Métier 1
Application
Métier 2
Adapteur
Adapteur
Adapteur
Bus événementiel (ex : Kafka)
Orchestrateur métier (Application)
middlewares pour les applications d'entreprise
date
slide 39

### Notes:

<!-- Slide number: 40 -->
# Patterns d’urbanisationOrchestrateur métier – l’anti pattern
Application
Métier 3
Application
Métier 1
Application
Métier 2
ESB
Orchestrateur métier
middlewares pour les applications d'entreprise
date
slide 40

### Notes:

<!-- Slide number: 41 -->
# Patterns d’urbanisationDataPrep – le problème
De plus en plus de systèmes sont « datacentric »
Ils forment un point d’accumulation de beaucoup de flux (entrants)
Ils doivent préparer la donnée issue des systèmes opérationnels pour des systèmes qui sont optimisés pour un usage

La spécificité de ces besoins :
Des gros volumes de données à traiter
Des enrichissements de données multi sources
Plusieurs étapes et séquences d’enrichissement
Un format cible souvent spécifique et optimisé pour un usage

Cas d’usage :
Solutions d’optimisation (ex : supply chain)
Solutions de machine learning
Socle Datalake & BI (partiellement)

middlewares pour les applications d'entreprise
date
slide 41

### Notes:

<!-- Slide number: 42 -->
# Patterns d’urbanisationDataprep– le pattern
Application
Métier 3
Application
Métier 1
Application
Métier 2

ETL

Service Data cible
middlewares pour les applications d'entreprise
date
slide 42

### Notes:

<!-- Slide number: 43 -->
# Patterns d’urbanisationDatalake & BI – le problème
Le graal c’est la data : au-delà des généralités, c’est un besoin profond de consolider de la data pour des usages multiples et éviter la complexité pour son exploitation
A des fins de restitutions et d’analyse (BI & reporting)
Mais au-delà besoin de rassembler en un seul point des données sinon éparses dans le SI
En particulier pendant de grands programmes de transformation

La spécificité de ces besoins :
Des gros volumes de données à traiter
Des enrichissements de données multi sources
Plusieurs étapes et séquences d’enrichissement
Des formats sources qui changent beaucoup
Une qualité de données source complexe à maîtriser
Des besoins très « locaux » qui cohabitent avec des besoins très « larges »
Une vision à la fois transverse et distribuée à combiner
Avec souvent peu de vraie convergence sur les données à l’échelle de l’entreprise

Cas d’usage :
Socle Datalake
Plateforme BI

middlewares pour les applications d'entreprise
date
slide 43

### Notes:

<!-- Slide number: 44 -->
# Patterns d’urbanisationDatalake & BI– le pattern
Application
Métier 3
Application
Métier 1
Application
Métier 2
ETL
Datalake ou ODS ou DataVault

Contrôles & Logs
ETL
DatawareHouse – Silver/Golden

ETL
Datamarts
Datamarts
Datamarts

middlewares pour les applications d'entreprise
date
slide 44

### Notes:

<!-- Slide number: 45 -->
# Patterns d’integrationChoix techniques clés
Niveau de service

Batch & file based integration

Change data capture

Errors & recycling

Logs & monitoring

Authentification

middlewares pour les applications d'entreprise
date
slide 45

### Notes:

<!-- Slide number: 46 -->
# Patterns d’intégrationNiveau de service
Dans tous les cas d’intégration il y a des exigences métier
Exigences de performances (volumes, délais de traitement)
Exigences de taux de pertes de données
Exigences de délais de détection des incidents
Exigences de délais de résolution des incidents

Les points clés à traiter :
Identifier les impacts des flux sur le business et décliner les exigences métier sur les flux
Essayer d’affaiblir le niveau de service, souvent par une redondance fonctionnelle
Implémenter des mécanismes qui permettent de soutenir ce niveau de service

Technos type
Pas un enjeu technologique, c’est un avant tout enjeu organisationnel et projet

Cas d’usage :
Tous les cas d’intégration

middlewares pour les applications d'entreprise
date
slide 46

### Notes:

<!-- Slide number: 47 -->
# Patterns d’intégrationBatch & file based integration
L’échange de fichiers reste un mécanisme très versatile d’intégration :
Très facile à mettre en œuvre
Très facile à opérer pour les exploitants, notamment pour « reprendre » en cas d’incidents

Les points clés à traiter :
Le transport des fichiers
La sécurité des fichiers
Le stockage des fichiers
L’ordonnancement
La relance et la reprise sur erreur

Technos type
Outils de MFT
Outils de stockage de données cloud (S3 like)

Cas d’usage :
ERP
Partenaires externes
Data

middlewares pour les applications d'entreprise
date
slide 47

### Notes:

<!-- Slide number: 48 -->
# Patterns d’intégrationChange data capture
L’intégration a des besoins de plus en plus forts d’intégration fluide et événementielle, mais les applications source ne sont pas toujours « nativement » prévues pour l’événementiel

Les points clés à traiter :
Détection de modifications
Extraction des données
Intégrité fonctionnelle
Transport aval

Technos type
Traitements applicatifs natifs de génération d’événements
Triggers + tables d’événements
Connecteurs natifs
Kafka ou ETL propriétaire pour le transport

Cas d’usage :
Anciennes applications difficiles à faire évoluer
Alimentation décisionnel

middlewares pour les applications d'entreprise
date
slide 48

### Notes:

<!-- Slide number: 49 -->
# Patterns d’intégrationErrors & recycling
Dans tous les cas d’intégration il y a des erreurs, techniques, applicatives ou métier
Il est indispensable de gérer ces erreurs, qui dans certains cas peuvent représenter des enjeux financiers très importants

Les points clés à traiter :
Détection des erreurs
Stockage des données rejetées
Procédures de recyclage
Notification des applications partenaires

Technos type
Pas de technos standards
Etrangement « oublié » de tous les outils d’intégration
Souvent des « patterns » classiques

Cas d’usage :
Tous les cas d’intégration
En priorité les cas d’usage asynchrones

middlewares pour les applications d'entreprise
date
slide 49

### Notes:

<!-- Slide number: 50 -->
# Patterns d’intégrationLogs & monitoring
L’intégration est une activité invisible et complexe, qu’il faut surveiller, comprendre et faire progresser de manière constante
Il est indispensable de gérer ces erreurs, qui dans certains cas peuvent représenter des enjeux financiers très importants

Les points clés à traiter :
Génération de logs et normalisation du format
Eléments de corrélations entre les rebonds
Collecte et centralisation des logs
Détection des anomalies dans les logs,
Détection des non événements
Alerte des acteurs « run »
Information des « clients » (métier et applicatif)
Analyse, reporting & dashboard
Attention aux données sensibles dans les logs (données personnelles, données sensibles)

Technos type
Outils de centralisation de logs (ELK, Splunk, Graylog, …)
Outils de supervision (Centreon, Zabbix, NewRelic, Dynatrace, Datadog)
Outils data (K de ELK, Grafana, outils de BI type PowerBI ou Tableau)

Cas d’usage :
Tous les cas d’intégration
En priorité les cas d’usage asynchrones

middlewares pour les applications d'entreprise
date
slide 50

### Notes:

<!-- Slide number: 51 -->
# Patterns d’intégrationAuthentification
Les échanges (réseau) entre systèmes sont une des vulnérabilités des SI puisqu’ils sont des points d’entrée potentiels dans le SI
L’authentification est un élément clé de la sécurité
Pour s’assurer que le partenaire est bien celui qu’il prétend être

Les points clés à traiter :
Authentification des personnes utilisateur
Authentification des personnes administrateur
Authentification mutuelle des plateformes (A2A)
Propagation des identités (dans certains cas)
Gestion des secrets et interactions avec les outils devops
Mise à jour des secrets

Technos type
Technologies et standards d’authentification (OAUTH, TLS & certificats)
Outils d’API Management
Outils de gestion des secrets

Cas d’usage :
Tous les cas d’intégration
Accent particulier sur les accès synchrones
middlewares pour les applications d'entreprise
date
slide 51

### Notes:

<!-- Slide number: 52 -->
# Use case Programme Commerce
Définir une architecture d’intégration pour un nouveau SI commerce dans un contexte B2B dans un groupe multi entités, commercialisant des offres de produits d'abonnement à des produits de contenus digitaux (livres, revues, services documentaires & IA) sur 3 domaines d'usage
Périmètres fonctionnels en présence
Marketing digital : permet d’animer la prospection digitale et de générer des leads, à partir de base de prospection constituée à partir des leads digitaux et des bases de prospection froide
eCommerce(s) : permet de vendre certains produits en digital directement
CRM : assure le processus de prospection et de vente de produits et services à des clients
CPQ (plusieurs) : permet de faire un devis pour l’achat de produits définis dans un ERP
Espace client(s) : permet de voir ses produits & contrats souscrits, ses factures, faire des modifications des contrats
ERP (plusieurs) : spécialisés par périmètres de produits, permet de gérer les commandes et la  facturation des produits
Référentiel client : permet de gérer les clients et éventuellement les prospects à prospecter (base de prospection froide)
Datalake : permet de consolider l'ensemble de la data du SI et porte fonctions de BI

<!-- Slide number: 53 -->
# Use case Programme CommerceObjectifs métier du programme
Une vision par grande ligne de produit (3 grands domaines, 5 pays avec des entités juridiques distinctes) avec une offre refondue et unifiée, portée par un seul SI commerce
Déclinaison France pour commencer
Puis par pays
Un seul CRM pour tous les acteurs de la relation client pour une expérience unifiée et une approche "centrée client"
Forces de vente
Equipes de customer care
Partenaires externes (call centers)
Un seul CPQ de référence pour toutes les ventes (conseiller et digitales) et cohérente avec le moteur de facturation de l'ERP
Cohérence forte de toute les offres
Développement de l'upsell et du cross sell
Un nouveau socle de vente digital unifié
Pour proposer l'offre, initier les devis et dans les cas simples (packages standards) conclure la vente
Générer des leads à reprendre en temps réel ou différé par les forces de vente
Une seule expérience digitale, mais déclinée par marque et offres de produits, vision transverse pour les clients multi marques, en cohérence avec la vision CRM
Gestion de la pression commerciale et marketing
Cohérence de l'expérience client entre digital, commercial et conseiller customer success
Une vision data centric avec un partage complet de la donnée avec le client en digital et avec les équipes internes (vente et support)
Avec des capacités de pilotage du commerce (nouvelles ventes, churn, performance commerciale, ARR moyen, etc)
Et d'exploiter les usages des services délivrés comme levier de vente et de customer success.
Données d'usage des services hors scope du programme mais devront pouvoir être exploitées pour le service aux clients et les programmes de fidélisation des clients

<!-- Slide number: 54 -->
# Use case Programme CommerceArchitecture existante
Un socle eCommerce techniquement identique mais avec 3 instances disjointes sans cohérence de modélisation de l'offre
Un CRM legacy intégré en batch (journalier) avec le reste du SI
Le CRM intègre un CPQ basique, mais très manuel et avec ressaisie dans l'ERP ensuite
Un CPQ 1 ½ (un même socle, deux déclinaisons) en intégration directe dans l'ERP (va jusqu'à un draft de commande)
Obsolète, et beaucoup de saisies manuelles et ressaisies codifications de la commande ensuite
3 ERPs, un par ligne de produits en voie d'obsolescence, sur souches de progiciels mais aujourd'hui développement spécifique
1 référentiel client, à peu près unifié, mais avec un usage réel encore très cloisonné par entité (et des données par entité)
Référence les entrerprises, les professionnels / professions libérales, et les contacts associés (sans qualification normée des contacts)
Qualité de données médiocre, mélange de données client et de données de prospection, synchronisation avec beaucoup d'anomalies avec tous les outils
1 outil de marketing digital très focus campagnes de masse mail,  avec un socle produit Adobe Campaign unifié, mais 3 instances distinctes avec des pratiques hétérogènes
Lourdeurs et difficultés à mener des campagnes de prospection, notamment à exploiter efficacement des fichiers de prospection
1 data platform qui aujourd'hui est surtout un datalake brut de données mal qualifiées et avec quelques datamarts pour la BI

<!-- Slide number: 55 -->
# Use case Programme CommerceArchitecture existante
eCommerce

eCommerce
eCommerce
Marketing
Adobe
CRM
Legacy
CPQ
light
CPQ
Legacy
CPQ
Legacy

ETL
ERPs
ETL
ERPs
ETL
ERPs
ETL

Référentiel client

ETL

Data platform

<!-- Slide number: 56 -->
# Use case Programme CommerceArchitecture cible (principes)
Un seul eCommerce (Magento – nouvelle instance fusionnée)
Un self care digital unifié (dev spécifique)
Une app mobile (dev spécifique déclinée en IOS & Android, IA ready, pour l'usage des services digitaux, self care)
Un seul IDP pour toutes les fonctions digitales client/prospect (Okta) avec fédération d'identité pour les grands comptes
Un seul IDP pour les collaborateurs (Microsoft Azure)
Un seul CRM (Salesforce)
Un seul CPQ (CPQ de Salesforce et/ou CPQ Zuora)
Un référentiel produit cible (TBD)
Un référentiel client cible (TBD) avec une solution de gestion RGPD pour les consentements et exercices de droits (TBD)
Un outil de marketing digital cible (Adobe Campaign + CDP TBD)
Un ERP unique (Zuora), mais avec les 3 existants en transition
Un seul socle datalake/BI seule source de la donnée client
Intégration avec ETL Talend, Kafka, et API Apigee

<!-- Slide number: 57 -->
# Use case Programme CommerceOrganisation programme
Stream Marketing digital
Refonte eCommerce pour passer de 3 eCommerce à un seul cible unifié
Refonte self care
Refonte appli mobile
Déploiement CDP unique et fusion des 3 instances Adobe Campaign
Stream CRM & CPQ
Trois sous projets : vente, care et devis
Vente : process de prospection et de vente (nouvelles ventes, upsell, cross sell)
Care : process de support client, de campagnes de réabonnement et de fidélisation client
Devis : outil commun de modélisation de configuration et de pricing des offres pour les clients
Stream Référentiel client
Stream en charge de consolider le référentiel client et plus largement toute l'information client en conformité forte RGPD
Fusion de la data client actuellement cloisonnée par entité juridique
Mise en qualité de la data client
Mise en qualité de la data de prospection (et support à l'acquisition de fichiers de prospection)
Choix d'une nouvelle architecture et déploiement itératif
Stream ERP
Mise en place socle Zuora, avec modélisation des offres et produits, de la tarification et des modalités d'abonnement (durée d'engagement, évolutions tarifaires, modalités de paiement)
Déploiement progressif sur les périmètres de client et produit
Cible prioritaire nouvelles offres cibles
Stream Data platform
Stream transverse non dédié commerce de construction et de développement de la data platform
Plan d'ingestion des données des systèmes source
Production de données à valeur ajoutée (Silver / Gold / Datamart)
Mise à disposition de données pour les applications du SI

<!-- Slide number: 58 -->
# Use case Programme CRMVotre mission – AO intégrateur
Proposer une vision d'architecture cible
Applications cible
Flux d'intégration cibles

Proposer une stratégie de découplage des différents projets d'évolution par intégration
En justifiant vos patterns d'intégration

Proposer un lotissement des projets de mise en œuvre avec des déploiements progressifs et itératifs
Avec une vision des états intermédiaires de ce lotissement
En montrant comment les évolutions peuvent être faites de manière découplées entre les projets
