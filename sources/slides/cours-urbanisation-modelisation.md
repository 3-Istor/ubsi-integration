<!-- Slide number: 1 -->
# Urbanisation du SIModélisation et choix
URSI
Introduction générale
1
26/05/2025

![](Picture7.jpg)

### Notes:

<!-- Slide number: 2 -->
# Urbanisation et modélisation du SIObjectifs
Comme tout élément à construire, il faut une méthode et des outils pour construire et faire vivre le SI
Pour les applications et les logiciels, on a des modèles (Modélisation MERISE, UML, etc… )
Pour le SI, il faut aussi un modèle qui permette de raisonner à l’échelle du SI
A la différence des applications, il est très rare qu’on réfléchisse sur un SI « from scratch », on réfléchit plus souvent à son évolution, ou a minima à des projets de transformation
Les objectifs sont donc souvent :
De satisfaire les besoins fonctionnels,
D’améliorer l’agilité du SI (capacité à évoluer vite et à coûts limités)
De limiter les coûts de fonctionnement (maintenance et exploitation)
D’améliorer le niveau de service (performance, fluidité de l’information, etc)
De maîtriser les risques (obsolescence, incidents d’exploitation, sécurité informatique, …)
2
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 3 -->
# Architecture & Urbanisme
Dans la vie

![europa-gd-paris.jpg](Espaceréservéducontenu6.jpg)
3
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 4 -->
# Architecture & Urbanisme
… et pour un SI ?

![](Image5.jpg)

![modeler-logistique.png](Image6.jpg)
4
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 5 -->
# Architecture & Urbanisme
#1 :  Vision globale

![sydney.jpg](Image5.jpg)
Donner une visibilité globale du SI
      à tous les acteurs
         pour améliorer leur 		  efficacité collective.

          processus
         fonctions
       applications
      données de références
    données de transactions
flux fichiers, messages, synchrones
5
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 6 -->
# Architecture & Urbanisme
#2 :  Cohérence
Alignement aux besoins métier de « bout en bout »
Cohérence transversale des données et des processus

![gears wheels design , industrial background Stock Photo - 13802855](Picture2.jpg)
Agilité face
aux évolutions
Efficacité dans
la durée
Faire contribuer les projets à la dynamique d’ensemble en orientant les choix projets vers des décisions cohérentes
6
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 7 -->
# Architecture & Urbanisme
#3 :  Choisir la trajectoire

![http://farm8.staticflickr.com/7268/6907731218_c00e23f418_b.jpg](Picture2.jpg)
Identifier  toutes les options et leurs conséquences, court/moyen/long terme

Pas de réponse absolue à des questions absolues

Remettre les choix locaux des projets dans leur perspective SI

Piloter la transformation du SI

7
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 8 -->
# Architecture & Urbanisme
Principes d’architecture

![rembrandt Moise et les tables de la loi](Picture2.jpg)
Les choix d’urbanisme et d’architecture s’appuient sur des règles partagées, compréhensibles et largement reconnues

Des règles qui peuvent être enfreintes des raisons tactiques ou stratégiques.

… qui doivent s’enrichir et évoluer avec le SI et son environnement
8
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 9 -->
# Architecture & Urbanisme
Des modèles pour appréhender la complexité
Application
Logistique
Gestion
commerciale
Plateforme
d’intégration

![traitement](Picture95.jpg)

![traitement](Picture95.jpg)

![format](Picture100.jpg)

![traitement](Picture95.jpg)

![format](Picture100.jpg)

![format](Picture68.jpg)

![traitement](Picture95.jpg)

![format](Picture100.jpg)

![format](Picture100.jpg)

csv

NFS

dat

FTP

![](Picture10.jpg)

![](Picture16.jpg)

![](Picture16.jpg)
SCHED1

![player_time](Picture25.jpg)
SCHED2

![player_time](Picture25.jpg)

![](Image85.jpg)

![modeler-logistique.png](Image84.jpg)

9
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 10 -->
# Urbanisation du SIPlans de modélisation

![](Image2052.jpg)
10
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 11 -->
# Urbanisation du SIPlans de modélisation – Plan métier
Le plan métier adresse l’organisation du travail et des collaborateurs de l’entreprise
Il modélise l’organisation des utilisateurs en termes de rôles et de distribution de ces rôles entre les acteurs
Historiquement vue très « hiérarchique »
Avec des « silos » assez étanches entre grands domaines de l’entreprise : la comptabilité/finance, les RH, les ventes, le marketing, les achats, etc…
Mais cette organisation est battue en brèche en partie par les « purs players » qui « repensent » complètement les business models et les modèles d’organisation classique
Il modélise également les processus de l’entreprise
Les processus définissent qui fait quoi quand dans le fonctionnement de l’entreprise
Les processus ont une vision plus « décloisonnée » et de bout en bout
Mais restent encore souvent découpés et segmentés, avec des questions souvent mal résolues des périmètres de responsabilité aux frontières
Le plan métier concerne en théorie moins l’IT que l’organisation (quelque fois rassemblés dans une DOSI)
Mais ce plan interfère de plus en plus avec l’IT, dans la mesure où
L’IT gouverne et structure de plus en plus l’organisation du travail, c’est la « digitalisation » de l’entreprise, voire son « uberisation »
Les cloisonnements et les dysfonctionnements de l’organisation se reflètent dans le SI
11
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 12 -->
# Urbanisation du SIPlans de modélisation – Plan fonctionnel
Le plan fonctionnel se veut un plan intermédiaire de réflexion
Indépendant du plan métier
Indépendant du plan applicatif
L’objectif de ce plan est de raisonner de manière « neutre » sur le SI, pour l’urbaniser de manière « optimale »
Cette modélisation n’est pas indépendante des plans métier et appli
Le SI doit servir efficacement une organisation humaine
Le SI doit obéir à des règles de construction
La modélisation fonctionnelle porte sur
Modélisation des fonctions : c’est ce qui décrit ce que fait le SI pour ses utilisateurs
Modélisation des données : c’est moins mis en avant, mais c’est en fait l’essentiel du SI, c’est le modèle de l’information manipulée par le SI et de ses échanges entre les fonctions
12
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 13 -->
# Urbanisation du SIPlans de modélisation – Plan applicatif
Le plan applicatif décrit comment est construit le SI en termes de développement applicatif
Il décrit principalement :
Le périmètre des fonctions de chaque application
Les données gérées par les applications
Les flux et échanges qui permettent des les intégrer entre elles, avec le choix de copier ou non les données entre les applications selon leurs typologies de besoins d’accès
Le plan applicatif définit également les grandes lignes de l’architecture de ces applications
Choix progiciel versus développement spécifique
Choix technologiques (filières) des développements spécifiques
Mais à cette échelle, il n’est pas question d’architecture logicielle détaillée
Structure des couches logicielles, modèles de données détaillés, etc
L’objectif du plan applicatif est d’arbitrer les frontières et de concevoir l’intégration du SI de manière transversale
13
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 14 -->
# Urbanisation du SIPlans de modélisation – Plan technique
Le plan technique décrit comment est construit le SI en termes techniques
Le plan technique décrit les architectures techniques qui supportent les applications
Les middleware (serveurs d’application, bases de données, outils de reporting, ESB, ETL, etc)
Les services techniques transverses (annuaires, GED, etc)
Les socles d’infrastructure (poste de travail, serveur, stockage, réseau)
Les outils d’exploitation
Les objectifs sur ce plan sont principalement de gérer la sécurité du SI, la tenue du niveau de service et l’optimisation des coûts de fonctionnement
14
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 15 -->
# Urbanisation du SIPlans de modélisation

![](Image2052.jpg)

![](Picture2.jpg)
15
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 16 -->
# Plan métier
Objectifs de la modélisation
Comprendre la chaîne de valeur de l’entreprise : chaîne de valeur principale et chaîne de valeur de support
Documenter les processus métier pour partager une représentation des cinématiques clés des activités des utilisateurs autour du SI
Identifier l’organisation des différents acteurs métier (internes et externes) autour du SI, et plus spécifiquement cerner les différents rôles
Comprendre ce qui est partagé entre les différents acteurs, en faisant la part de ce qui «semble » être partagé de ce qui l’est vraiment et à quelle étendue
Partager une vision et un vocabulaire commun des données permettant de clarifier les notions essentielles et transverses du SI
16
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 17 -->
# Plan métier
Choix du plan métier
Organisation du travail
Séparation des tâches
Séquencement des activités
Automatisation et outillage « IT » des activités

Organisation du partage et de la collaboration
Partage de l’information
Partage des fonctions
Partage et délégation des rôles
17
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 18 -->
# Plan métier – Chaîne de valeur
La notion de chaîne de valeur est une notion simple (un modèle de l’entreprise) pour appréhender la valeur ajoutée d’une entreprise (très proche de celle sur la TVA), la valeur ajoutée étant :
Ce qu’on vend
Moins  ce qu’on achète
La chaîne de valeur décrit les principales activités de l’entreprise qui contribuent à cette valeur ajoutée
De manière directe (qui portent le travail « productif » : achat / production / vente
De manière indirecte (en support aux activités principales qui contribuent directement, comme IT ou RH)

La chaîne de valeur est un point d’entrée simplifié à des concepts métiers plus complexes, comme notamment les notions de « business capability » qui décrivent de manière plus précise les différentes missions opérationnelles de l’entreprise au niveau métier/business
See : https://www.mindtools.com/ajhsltf/porters-value-chain
18
07/12/2017
Séminaire Architecture - Formalisme

<!-- Slide number: 19 -->
# Plan métier – Chaine de valeur
Représentation « classique » de Porter
Chaine de valeur principale
Chaine de valeur support

![](Picture2.jpg)
19
07/12/2017
Séminaire Architecture - Formalisme

<!-- Slide number: 20 -->
# Plan métier – chaîne de valeur
Chaine de valeur principale

Chaine de valeur support

20
07/12/2017
Séminaire Architecture - Formalisme

<!-- Slide number: 21 -->
# Plan métier

![](Picture10.jpg)
Principaux outils de modélisation
Rôles
Permissions associées
Affectation dans l’organisation

Organisation
Organisation hiérarchique fonctionnelle
Organisation business unit
Organisation matricielle

Processus clé
Activités
Rôles
Enchaînements

![](Picture8.jpg)

![](Picture9.jpg)
21
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 22 -->
# Plan métier
Modèle du plan métier
Rôle
Périmètre
Contient
Activité
Utilise
Donnée
Produit
Processus
22
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 23 -->
# Plan métier
Modèle des processus métier
Macro processus
Grands enchaînements de la chaîne de valeur de l’entreprise, souvent attachés à une direction fonctionnelle principale, et faisant collaborer plusieurs acteurs
Par exemple : recruter de nouveaux clients, traiter les commandes client, facturer les clients,…

Rôles
Rôles internes d’employés
Rôles clients par rapport à l’entreprise
Rôles fournisseurs/sous traitants.partenaires externes collaborant à certains processus
Formalisme : liste simple

Activités
Actions menées par les rôles dans le cadre du processus
Décrit le contexte dans lequel ces activités sont menées
Les activités sont séquencées par des liens
Certaines activités sont distinguées pour expliciter le diagramme (choix/décision, début/fin de processus, lien vers un autre processus)

23
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 24 -->
# Plan métier
Représentation visuelle (à adapter selon outil)
Rôle 5
Rôle 4
Rôle 3
Rôle 2
Rôle 1
ActiviitéChoix 1
Activité3
Activité2
Activité1
Activité4
Activité3
24
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 25 -->
# Plan métier
Modèle étendu du plan métier : Modélisation des données
Avant tout un lexique/glossaire partagé

Modèle de données conceptuel simplifié identifiant les principales entités manipulées par le projet et leurs relations avec arité

Modéliser les données par l’exemple
Phrases de définition qui expriment les relations entre les données
Donner des exemples concrets des données

Les données sont associées à des activités
Ces activités utilisent des données
Ou les créent

25
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 26 -->
# Plan métier
Modèle étendu du plan métier : Notion de périmètre
Un périmètre « isole » ou   « spécialise » les activités métier, ce qui amènera ensuite dans le SI à spécialiser des fonctions et/ou cloisonner la visibilité et le partage des données

Clé de lecture essentielle sur le plan métier et sur le SI

Axe d’organisation et de séparation des données ou des activités qui permet à l’entreprise
De scaler en séparant les activités non reliées
De s’adapter à des contextes spécifiques

Exemples de périmètres métier :
Périmètre de produits ou de services
Périmètre de marché (pays ou marque par exemple)
Périmètre de clients (B2B versus B2C par exemple, grands comptes versus SMB)

26
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 27 -->
# Urbanisation du SIPlans de modélisation – Plan fonctionnel

![](Image2052.jpg)

![](Picture2.jpg)
27
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 28 -->
# Urbanisation du SIModélisation fonctionnelle – Les fonctions - 1
La modélisation des fonctions est habituellement une modélisation hiérarchique :
Domaines, sous domaines
Zones, Quartiers, Îlots
Cette vue hiérarchique est sensée représenter une structure qui donne une vision de la séparation des fonctions
Les clés de ces regroupements sont doubles
Des fonctions relatives aux mêmes données
Des fonctions en support à des processus cohérents par les mêmes utilisateurs
28
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 29 -->
# Urbanisation du SIModélisation fonctionnelle – Les fonctions - 2
Ventes
Relation Client
Marketing
Achats
Logistique
Référentiels
Décisionnel
Comptabilité
RH
26/05/2025
Présentation Majeure SIGL 3.0
29

<!-- Slide number: 30 -->
# Urbanisation du SIModélisation fonctionnelle – Les données - 1
Au niveau SI, l’objectif n’est pas une modélisation technique des données
L’objectif est de capturer trois choses
L’identification macroscopique des principales données du SI
Les principales relations entre ces données
L’usage de ces données dans les principales zones fonctionnelles
Parmi ces données il y a les données de référentiel
Les données de référentiel sont les données qui supportent l’ensemble des événements du SI pour les qualifier
Deux grands sous ensembles
Données de référence « statiques » : devises, pays, adresses, codes tva, etc
Données maîtres dynamiques  : clients, fournisseurs,
Les données de transaction, elles, supportent les différents événements des processus du SI : commandes, factures, bons de livraison, ventes, etc…
30
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 31 -->
# Urbanisation du SIModélisation fonctionnelle – Les données 2
Banque
Commande
Fournisseur
Vente Internet
Fournisseur
Client
Produit
Paiement
Facture
Fournisseur
Ticket
Magasin
Bon Livraison
Avis d’ expédition
Bon Livr
Magasin
Magasin
Entrepôt
Commande
Magasin
31
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 32 -->
# Urbanisation du SINotion de périmètre
Les sociétés sont rarement homogènes, et sont souvent segmentées
Segmentation en filiales ou business units ou marques
Segmentation organisationnelle (magasin, région, …)
Segmentation en familles de produits
Segmentation en canal de vente : Internet, Vente indirecte, Magasin en propre, Magasin en franchise
Segmentation en pays
Le SI se trouve souvent segmenté en conséquence pour certaines fonctions selon ces périmètres
Avec des solutions spécifiques, des déclinaisons spécifiques ou des données spécifiques plus ou moins fortement cloisonnées
32
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 33 -->
# Urbanisation du SIChoix de la modélisation fonctionnelle
La structuration des fonctions avec leurs données associées
Comment découper les fonctions ?
Quelles fonctions regrouper ou séparer ?
Le partage des fonctions selon les périmètres
Quelle spécialisation des fonctions selon les périmètres ?
Quelle commonnalité d’usage et de paramétrage des fonctions ?
Quelle centralisation des fonctions ?
Le partage des données selon les périmètres
Partage et visibilité des données de référentiel
Partage et visibilité des données de transaction
33
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 34 -->
# Urbanisation du SIIllustration dans le contexte du TP
La structuration des fonctions avec leurs données associées
Séparation ou non du back office et des ventes magasin ?
Séparation du back office magasin et des achats ?
Séparation des achats et du référentiel produit ?
Le partage des fonctions selon les périmètres
Gestion de stock entrepôt versus magasin ?
Gestion de stocks Internet versus entrepôts magasin ?
Quelles fonctions partager entre périmètre Darty et Fnac ?
Centralisation ou décentralisation des back offices ?
Le partage des données selon les périmètres
Partage et visibilité des données client entre Darty et Fnac ?
Quelles informations partager sur les clients entre les magasins ?
Quelles informations partager entre Internet et les magasins sur les clients ?
34
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 35 -->
# Urbanisation du SIComment faire les choix ?
Critères métier
Tenir compte de l’organisation métier : on ne peut pas regrouper des fonctions qui ne sont pas pilotées et utilisées par des organisations métiers disjointes sans qu’elles aient une volonté forte de collaboration
Critères applicatifs
Un critère fort et structurant sont les progiciels : le découpage fonctionnel doit s’inspirer de la segmentation proposée par les progiciels, le niveau de partage être aligné avec les capacités des progiciels à faire cohabiter les modèles de partage de l’information des différents périmètres considérés
Critères techniques
La centralisation et le partage sont d’autant plus difficiles que les populations visées sont hétérogènes, physiquement distribuées et nombreuses
La centralisation est un enabler métier, mais c’est aussi un facteur de risque et de rigidité technique
Mais il n’y a pas de « vrais » critères fonctionnels absolus
Le seul vrai principe c’est qu’il ne faut pas faire des choix techniques qui s’imposent au métier sans adhésion métier.
Et qu’il ne faut pas sous estimer les contraintes techniques qui découlent des choix métiers
Les choix applicatifs sont souvent plus le reflet de l’organisation (métier et DSI) et de la structuration des projets que d’un choix  planifié à log terme
Il est plus important en tout cas d’apporter l’adhésion que d’atteindre une vision idéale
Il y a un risque important que le modèle fonctionnel ne serve à rien s’il n’est pas enraciné dans la réalité applicative et technique d’un côté, et bien aligné avec la structure métier de l’autre
35
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 36 -->
# Urbanisation du SIPlans de modélisation – Plan applicatif

![](Image2052.jpg)

![](Picture2.jpg)
36
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 37 -->
# Plan Applicatif
Objectifs de modélisation
Déterminer des périmètres d’application

Identifier les liens entre les applications, et limiter leur couplage

Comprendre la circulation des données dans le SI

Vérifier que les principes fondamentaux d’urbanisation et d’intégration sont respectés

Planifier la mise en œuvre et les évolutions

Maîtriser le patrimoine

37
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 38 -->
# Plan Applicatif
Choix du plan applicatif
Arbitrer ce qui est dans le périmètre ou non d’une application
En termes de données
En termes de fonctions et de traitement

Choisir le rôle des applications par rapport aux données
Stockage ou non de la donnée
Usage ou modification (selon les facettes)

Choisir les mécanismes d’intégration les plus adaptés
En fonction des objectifs et (vrais) besoins fonctionnels
Dans une palette de pattern d’intégration éligibles

Choisir les modalités d’implémentation
Services SaaS, Progiciels (on premise)
Développements spécifiques

38
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 39 -->
# Plan Applicatif
Qu’est ce qu’une « application » ?
Arbitrer ce qui est dans le périmètre ou non d’une application
En termes de données
En termes de fonctions et de traitement

Choisir le rôle des applications par rapport aux données
Stockage ou non de la donnée
Usage ou modification (selon les facettes)

Choisir les mécanismes d’intégration les plus adaptés
En fonction des objectifs et (vrais) besoins fonctionnels
Dans une palette de pattern d’intégration éligibles

Choisir les modalités d’implémentation
Services SaaS, Progiciels (on premise)
Développements spécifiques

39
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 40 -->
# Plan Applicatif
Modèle du plan applicatif
Une application est un élément autonome du SI, porteur de données et de services exposés au SI (services utilisateur ou services applicatifs)
A priori les golden copy + API associées à la gestion des objets partagés du SI sont des applications, mais d’un type un peu particulier
Une application manipule des données
Parce qu’elle en est le créateur principal
Parce qu’elle les utilise, soit par copie locale soit par accès distant
Les données échanges des flux
Un flux matérialise un échange inter applicatif POINT à POINT et transporte des données
Un flux peut être associé à un (voire deux) demi flux /service exposé(s) par les applications concernées

Application
Utilise
Produit
Donnée
Flux
40
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 41 -->
# Plan Applicatif
Cartographie applicative des flux
Un modèle extrêmement simple
Tout échange est répertorié et identifié par couple producer/consumer data
Le sens des données, l’initiateur, le mode d’échange
La nature des données échangées

Suppose qu’on identifie bien les applications dans un référentiel

La clé est que cet élément structure les projets dès leur cadrage

Avec des enrichissements plus ou moins évolués selon les contextes
Des éléments de mise en oeuvre
Des éléments fonctionnels
Des éléments d’usage
Des éléments de classification
Des dates (identification, mise en oeuvre, retrait)
41
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 42 -->
# Plan Applicatif
Exemple de cartographie de flux (autre légende)

![](Picture7.jpg)

![](Picture8.jpg)
42
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 43 -->
# Plan Applicatif
Pourquoi découper le plan applicatif ?
L’option monolithe n’est pas soutenable ni possible
C’était la promesse des ERPs : une seule application pour toute l’entreprise

C’est d’abord un sujet d’organisation humaine
C’est très difficile de construire toute une ville d’un coup
La réalité est qu’une ville se construit et se rénove par quartiers

C’est aussi un sujet de mutualisation des besoins
La probabilité de faire émerger des besoins communs sur des sous ensembles est plus grande que sur un ensemble de fonction très large
La manière dont les investissements sont menés par les éditeurs sont de traiter les besoins d’un marché large

C’est aussi un sujet plus cruellement humain de répartition du pouvoir dans une entreprise
Derrière le SI, il y a une organisation avec des directions métier
Chacun veut légitimement s’approprier un des outils essentiels de sa performance
43
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 44 -->
# Plan Applicatif
Comment découper le plan applicatif ?
Une fois qu’on s’est dit qu’on veut « découper » il faut définir une « méthode » de découpage avec une « abstraction » qui permet
la construction du SI par parties
d’assembler ces parties

Il faut donc une  »abstraction » qui matérialise ce découpage, une notion de modularité

Et il faut des propriétés qui garantissent que ce découpage est « possible » et « durable »
On doit pouvoir faire évoluer un module sans impacter un autre module
Il faut pouvoir arrêter un module sans arrêter l’ensemble
Il faut « minimiser » les liens avec les autres modules
44
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 45 -->
# Plan Applicatif
Qu’est ce qu’une « application » ?
Une des méthodes de découpage est un découpage en applications
A peu de chose près une application est un élément du lego de la construction des SI
Une application est principalement définie par
Un stock de données que seule l’application peut accéder
Une capacité d’interaction avec les utilisateurs pour qu’ils saisissent ou accèdent à des données
Une capacité de traitement des données de l’application
Des mécanismes d’intégration avec les autres applications qui leur permettent de communiquer
Des mécanismes d’opération qui garantissent la capacité à arrêter, démarrer, mettre à jour, sauvegarder, restaurer l’application sans impacter les autres
 Cette méthode fonctionne et est éprouvée dans tous les SI de toutes les entreprises
IHM

Data
45
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 46 -->
# Plan Applicatif
Architecture générique d’une application

![Man](Graphic25.jpg)
Utilisateur

IHM

AS

Batch

Base de données
BROWSER
AS
AS
AS
Batches
Batches
Batches

<!-- Slide number: 47 -->
# Plan Applicatif
Y a-t-il d’autres manières de voir le découpage ?
Cette méthode de découpage n’est cependant pas universelle et se heurte à des situations spécifiques où ce modèle atteint ces limites

Il y a 3 grands autres modèles de vision du découpage d’un SI
Le modèle « ERP »
Le modèle « Data centric »
Le modèle « Micro services »

Aucun de ces modèles alternatifs n’a prouvé à date son universalité
Par contre ils ont un véritable sens sur des sous ensembles du SI
47
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 48 -->
# Plan Applicatif
Quels critères influencent le découpage ?
Quel que soit le modèle de découpage adopté, il reste la question de « où on découpe »
Il n’y a pas de réponses magiques à un « bon » découpage. Un bon découpage est fait par un « bon architecte ». Hélas il n’y a pas de règles formalisées qui permettraient de faire ce découpage de manière « automatique » ou au moins « rationnalisée »
Mais quelques critères influent le découpage :
L’organisation humaine (standards d’organisation dans les entreprises) utilisatrice
La séparation des fonctions « front office »  des fonctions « back office »
L’organisation projet
La structure de l’offre disponible en progiciels (et maintenant services SaaS)
L’autonomie (forte) des fonctions pour certaines missions (contraintes techniques) et les contraintes de niveau de service (SLA)
Sinon une forte connexité des données et traitements (analyse en composantes connexes de graphe), avec peu de « liens » entre les éléments
48
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 49 -->
# Plan Applicatif
Le modèle « standard »
IHM
IHM

IHM

Data
Data
Data
IHM
IHM

Data
49
Data
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 50 -->
# Plan Applicatif
Le modèle « ERP universel »
IHM

Data
Data
Data
Data
Data
Data
Data
Séminaire Architecture - Formalisme
07/12/2017
50

<!-- Slide number: 51 -->
# Plan Applicatif
Le modèle « Data centric»
IHM
IHM
IHM
IHM
IHM

Data
Data
Data
Data
Data
Data
Data
07/12/2017
51
Séminaire Architecture - Formalisme

<!-- Slide number: 52 -->
# Plan Applicatif
Le modèle « Micro services »
IHM
IHM
IHM
API
API

API
API
Data
Data

API
API
Data

API
Data

Data
Data
52
Data
Séminaire Architecture - Formalisme

<!-- Slide number: 53 -->
# Plan Applicatif
Quelques règles de découpage …
Un sponsor métier clair et idéalement unique
Une population d’usagers assez homogène
Des fonctions fortement liées entre elles (notamment par les données manipulées)
Une nombre limité d’applications pour un même utilisateur, surtout pour un process business
Pas deux applications écrivain de la même donnée, limiter la réplication des données
Une seule implémentation des règles métier complexes
Usage de solutions standards du marché
Minimiser le spécifique et les adaptations dans les solutions standard du marché
Minimiser la complexité des composants de forte criticité
Ne pas mixer des « workloads » très différentes dans la même application
Pas tous les œufs dans  le même panier
53
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 54 -->
# Plan Applicatif
Quelle méthode ?
Méthode expérimentale & pragmatique …

S’appuyer sur les pratiques communes des SI

S’appuyer sur les offres du marché (progiciels & offres SaaS)

Imaginer plusieurs scenarii et les évaluer par rapport aux objectifs
54
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 55 -->
# Du métier aux applications
Et dans la vraie vie ?
La théorie
Les projets réels
Un besoin métier
Une conception fonctionnelle
Une ou plusieurs nouvelles applications
Des applications modifiées
Des applications supprimées
Le besoin métier est exprimé en termes de solution (l’outil X ou Y, comme SalesForce ou SAP ou Magento) plus que de vrais besoins
On se rend compte que la “solution” en réalité pose des questions complexes de choix de mise en oeuvre, et donc il faut revenir aux besoins fonctionnels et souvent à l’organisation métier
La mise en oeuvre de la solution demande un effort d’intégration au SI souvent prédominant à l’effort de mise en oeuvre de la solution
Enfin les applications qu’on pensait supprimer pour les remplacer demeurent parce qu’on a “oublié” de remplacer certaines fonctions mal connues de ces (anciennes) applications
55
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 56 -->
# Urbanisation du SIPlans de modélisation – Plan technique

![](Image2052.jpg)

![](Picture2.jpg)
56
26/05/2025
Présentation Majeure SIGL 3.0

<!-- Slide number: 57 -->
# Plan Technique
Objectifs de modélisation
Maîtriser les grands socles et leur obsolescence

Maîtriser les évolutions

Maîtriser les opérations

Maîtriser les risques

57
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 58 -->
# Plan Technique
Choix du plan technique
Choix d’hébergement
On premise
Public cloud
Private cloud / hybrid cloud
Choix des socles technologiques
Langages, frameworks de développements
Socles middleware et d’intégration
Socles de stockage
Choix de sécurité & réseau
Infrastructure réseau globale
Infrastructures de sécurité associées
Choix d’opération
Outils d’exploitation & d’automatisation
Devops & modèle  de collaboration avec les équipes projet
Niveau d’externalisation des opérations
58
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 59 -->
# Plan Technique
Modèle SOI
Services utilisateurs
Poste de travail
Bureautique
Messagerie
Téléphonie
…
Services applications
ERP
Décisionnel
Intranet
…
Services applications génériques
Frontal de flux
Décisionnel
Reporting
Référentiel
GED
Input/Output mgt
Portail
Archivage
Contrôle d’accès
Framework applicatif
…
Services middleware
Serveur d’application
Base de données
ETL
EAI
Transfert de fichier
…
Services ressources
Espace de stockage
Partition serveur
Accès réseau LAN
Accès internet
…
Services physiques
Stockage
Serveur
LAN
WAN/MAN
Hébergement
Robotique
…
Services opération
Supervision
Provisionning
Sauvegarde
Ordonnancement
Reporting
….
Services projet
Gestion d’envir.
Intégration technique
Test de performance
….
59
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 60 -->
# Plan Technique
Cloud model aws

![](ContentPlaceholder7.jpg)
60
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 61 -->
# Découpage applicatif
Exemple AWS – Order To Deliver

![User with solid fill](Graphic13.jpg)

![User with solid fill](Graphic15.jpg)
Customer Systems
Produit
Order
Deliver
APIs
Account
Produits
Produits
Order
Account
Administrateur
Order Status
Configuration
Tech platform
Order
Provisionning
Order
Ressource
Product configuration
Ressource usage
Utilisateurs
Order Execution
Ressource
Ressource
Ressource
Ressource usage
61
Ressource usage
Ressource usage
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 62 -->
# Découpage applicatif
Exemple Edition B2B – Redact to publish

![User with solid fill](Graphic9.jpg)

![User with solid fill](Graphic14.jpg)
Produit
Comptes
sales
Redact
Publish
Contenu
Abonnements
Utilisateurs
Produits
sources
Meta data
Stats d’usage
Droits
Modèles
Contenus
bruts
Contenus
transformés
Preview
print
PDF
Publish
Modèles
Meta data
Recherches
Comptes
Modèles
Usages
Abonnements
62
Usages
Activité utilisateurs
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 63 -->
# Du métier aux applications
Exemple #0
Je veux implémenter un reporting de qualité, adapté à mes clients et à mes fonds …
Contexte : société d’asset management (gestion de fonds d’investissement)
On a différents outils de gestion des fonds selon les typologies de fonds (fonds euros, fonds actions, fonds assurance vie, edge funds,…)
Le reporting est très réglementé, et fait référence à des indices du marché, à des éléments de référentiel des sous jacents, aux éléments techniques du contenu des portefeuilles, ...
Le reporting est un calcul intensif d’indicateurs, avec une profondeur d’historique qui remonte à l’ouverture du fonds, et avec des ratios de progression sur différentes périodes d’analyse
Le reporting est adapté selon les clients, ou a minima les canaux de distribution des fonds,
Le reporting contient des données calculées mais aussi des contenus rédactionnels des gérants,
Le reporting est mis à disposition des clients sous différents canaux digitaux, dans certains cas en marque blanche, produit sous forme papier/pdf ou consultable en ligne, certains indicateurs et éléments sont fournis sous forme d’APIs aux différents partenaires de l’éco système

63
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 64 -->
# Du métier aux applications
Exemple #1
Je veux implémenter une market place sur mon eCommerce historique …
Contexte : société de retail B2C pure player eCommerce
Permettre de faire commandes hybrides multi vendeurs (dont l’offre propre)
Permettre aux vendeurs de décrire leur offre (produits, prix), de proposer des promotions et d’animer le contenu marketing associé à leur produit (photos, univers, …)
Permettre de présenter une offre cohérente avec les différents vendeurs, sans cannibaliser l’offre en propre
Permettre un paiement unique pour une commande avec divers moyens de paiement
Permettre des moyens de livraison spécifique au vendeur, tout en conservant un checkout commun
Assurer un service client commun, mais avec la possibilité de s’intégrer avec le service client du vendeur de manière fluide

64
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 65 -->
# Du métier aux applications
Exemple #2
Je veux refondre mon process Order To Cash,
Contexte : cadre B2B, abonnement à des services digitaux
Prise de commande eCommerce
Prise de commande via un commercial avec élaboration d’un devis avec des règles de pricing très complexes
Facturation de l’abonnement dans différentes formules (pre/post payé, mensuel ou annuel, avec ou sans engagement)
Processus de réabonnement avec application d’évolutions tarifaires standard et spécifiques
Recouvrement et relance client
Calcul de la prime des commerciaux sur la base des ventes et des facturations
Comptabilité client & analytique
Comptabilité générale

65
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 66 -->
# Du métier aux applications
Exemple #3
Je veux faire de l’IA pour réduire le churn de mes clients
Contexte : service digital B2C avec mix d’abonnement et d’achats one shot possibles depuis plusieurs canaux
Ventes in app, ventes eCommerce en propre, ventes plateformes tierces
Critères à prendre en compte : comportement d’usage des services, incidents de paiement, échéances de réabonnement, commandes et achats dans le temps
IA : doit permettre d’identifier une forte probabilité de churn et ses causes probables et proposer des
Communications push vers le client (mail, SMS, app, …)
Communication à l’initiative du client (appel au centre de service, …)

66
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 67 -->
# Du métier aux applications
Exemple #4
Je veux refondre ma relation client autour d’une nouvelle plateforme CRM Salesforce
Contexte : Business B2B de services digitaux, avec différents types de client (B2C, PME, grands comptes). Certains clients peuvent acheter certains produits (les plus simples) en digital depuis une plateforme eCommerce.
Les commerciaux veulent avoir le maximum d’information sur les clients (données de référentiel, segmentation, données de vente et de facturation, données d’usage, …)
Les commerciaux souhaitent s’appuyer sur les outils de marketing digital (ciblage, campagnes multi canal, …) pour animer leur base de prospects et de clients)
Les commerciaux ont besoin de créer des devis complexes, adossés à une offre produit assez large

67
Séminaire Architecture - Formalisme
07/12/2017

<!-- Slide number: 68 -->
# Du métier aux applications
Exemple #5
Je veux réconcilier la demande commerciale avec les capacités de mon outil industriel pour proposer un plan optimal de production et d’allocation de la production aux différents marchés
Contexte : Industriel automobile qui vend dans plus de 30 marchés dans le monde, avec des moyens de production répartis dans le monde, à la fois pour les différents composants et pour l’assemblage des véhicules
Prendre en compte les ventes qui sont structurées par marché, et qui décrivent des prévisions de vente à différentes échéances, avec une maille de description assez grossière des typologies de véhicules
Prendre en compte le référentiel commercial des structures de ventes de chaque marché, avec les éléments associés de tarification
Prendre en compte l’historique des ventes connues à une maille très détaillée pour prévoir les ventes futures
Prendre en compte l’état des différents stocks centraux et locaux dans le calcul du « à produire » et du délai de production
Prendre en compte les contraintes industrielles (capacités) des différents sites et éléments constitutifs des véhicules, ainsi que les contraintes logistiques de coûts/délais associés au transport
Utiliser un produit standard du marché pour faire le calcul de l’optimisation et du rapprochement entre offre et demande pour proposer le meilleur « mix »

68
Séminaire Architecture - Formalisme
07/12/2017
