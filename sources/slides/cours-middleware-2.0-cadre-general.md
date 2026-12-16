<!-- Slide number: 1 -->
# middlewares pour les applications d’entrepriseCadre général d’intégration d’applications

JC Ferry

middlewares pour les applications d'entreprise
date
slide 1

### Notes:

<!-- Slide number: 2 -->
Cadre général d’intégration
????
Appli B
Appli A

![](Picture2.jpg)

middlewares pour les applications d'entreprise
slide 2

### Notes:

<!-- Slide number: 3 -->
# Que signifie « intégrer » ?
Echanger de l’information

Déléguer un traitement de l’information

<!-- Slide number: 4 -->
# Grands types de transport
Transport synchrone : l’initiateur de l’échange attend la réponse du partenaire pour continuer son travail
« Web services »
Mais également d’autres variantes spécifiques
Souvent une logique « transactionnelle »

Transport asynchrone : l’initiateur de l’échange n’attend pas la réponse du partenaire pour continuer son travail,mais pourra recevoir une  réponse ultérieurement
Transport de masse : échange de fichiers
Transport de message : échange de message unitaire

<!-- Slide number: 5 -->
# Principaux formats d’échange
Binaire

« CSV »

XML

JSON

<!-- Slide number: 6 -->
# Comment « intégrer » ?
Chaque application doit apporter une « demi interface »
Pour émettre des données
Pour recevoir des données

Eventuellement un tiers intermédiaire est nécessaire
Pour adapter la sortie de l’un à l’entrée de l’autre

<!-- Slide number: 7 -->
# Architecture générique d’une application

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

<!-- Slide number: 8 -->
# Quels moyens standards offerts par une application ?
En entrée
En sortie
Par l’IHM

Par l’AS

Par les batches

Par la base de données

Par l’IHM

Par l’AS

Par les batches

Par la base de données

<!-- Slide number: 9 -->
# Intégration Manuelle
Intégration manuelle :
Un utilisateur intervient dans la transmission des informations entre deux applications
Motivations :
Rapidité d’implémentation
Souplesse pour des processus complexes
Freins/limites
Sécurité
Contrôles de cohérence des données
Pertes de données
Principaux mécanismes
Saisie manuelle dans écrans d’IHM
Chargement de fichiers
Extraction de fichiers

<!-- Slide number: 10 -->
# Intégration IHM
Intégration par l’IHM :
Une application s’appuie sur l’IHM existante d’une autre application pour fournir le service ou intègre directement son IHM avec les services de cette autre application
Motivations :
Découplage fonctionnel des règles de gestion
Minimisation des échanges et copies de données entre applications
Vitesse de mise en œuvre
Performance
Freins/limites
Sécurité
Cohérence visuelle et ergonomie
Contraintes techniques selon les modalités
Passage et partage de contexte et de cohérence de parcours entre les 2
Principaux mécanismes
Redirection d’URL
iFrame
Widget/portlet
Avec ou non un tiers applicatif commun de médiation
Usage des services d’une autre application

<!-- Slide number: 11 -->
# Intégration AS
Intégration par l’AS :
Une application s’appuie sur son AS pour s’intégrer
Motivations :
Tiers naturel pour porter le service
Freins/limites
Propagation de l’identité du tiers à l’origine
Principaux mécanismes de sortie
Exposition de (web) services
Envoi de messages
Envoi de fichiers
Intégration directe dans base cible
Principaux mécanismes d’entrée
Consommation de (web) services
Réception de messages
Réception de fichiers
Extraction directe depuis base cible

<!-- Slide number: 12 -->
# Intégration B	atch
Intégration par le Batch :
Une application s’appuie sur des traitements batch pour s’intégrer
Motivations :
Tiers naturel pour porter des traitements de masse
Freins/limites
Tiers non adapté à des traitements synchrones ou à des messages rapides unitaires
Principaux mécanismes de sortie
Envoi de messages
Envoi de fichiers
Export direct vers base cible
Principaux mécanismes d’entrée
Réception de messages
Réception de fichiers
Import direct depuis base source

<!-- Slide number: 13 -->
# Intégration B	ase de données
Intégration par la base de données :
Une application s’appuie sur l’accès (direct) à sa base de données pour s’intégrer
Motivations :
Tiers porteur d’une interface d’accès normalisée et « naturelle » (SQL)
Freins/limites
Difficulté pour les tiers applicatifs AS & IHM pour « voir » ce qui se passe dans la base de données
Expose le modèle de données aux applications partenaires
Impose des mécanismes de sécurité base de données
Principaux mécanismes de sortie
Accès direct aux tables
Accès aux tables via des vues
Accès à des tables d’interface de sortie
Principaux mécanismes d’entrée
Accès direct aux tables
Accès aux tables via des vues
Accès à des tables d’interface d’entrée

<!-- Slide number: 14 -->
Cadre général d’intégration
Appli B
Appli A

![](Picture2.jpg)

Outils et solutions d’intégration
Appli A
Appli B
middlewares pour les applications d'entreprise
date
slide 14

### Notes:

<!-- Slide number: 15 -->
# Cadre général d’intégration« Compatibilité »
Manuel
Lecture visuelle
Export de fichiers

IHM
Exposition d’URL
Exposition de pages
Exposition de portlets
Exposition de fragments d’IHM
Post IHM
IHM standard

AS
Exposition de service
Consommation de service
Envoi de message
Envoi de fichier
Envoi dans base cible

Batch
Envoi de message
Envoi de fichier
Accès base distante écriture

Base de données
Accès direct aux tables
Accès aux tables via des vues
Accès tables d’interface de sortie
Manuel
Saisie IHM
Import de fichiers

IHM
Redirection d’URL
iFrame
Portlets
Intégration fragments d’IHM
Appel de service
IHM standard
GET IHM

AS
Consommation de service
Exposition de service
Réception de message
Réception de fichier
Extraction de la base source

Batch
Réception de message
Réception de fichier
Accès base distante lecture

Base de données
Accès direct aux tables
Accès aux tables via des vues
Accès tables d’interface de sortie

<!-- Slide number: 16 -->
Cadre général d’intégration
Appli B
Appli A

![](Picture2.jpg)
Outils et solutions d’intégration
Appli A
Appli B
middlewares pour les applications d'entreprise
date
slide 16

### Notes:

<!-- Slide number: 17 -->
# Les grands choix d’intégration
Copier les données ou non

Synchrone, asynchrone fil de l’eau, asynchrone de masse « batch », IHM

Réutilisabilité/approche service

Tiers intermédiaire ou non entre applications

Répartition des traitements entre les 2 ou 3 tiers

Choix de sécurité

<!-- Slide number: 18 -->
# Les traitements d’intégration
Emission / extraction
En réponse à une demande
Détection d’événements
Extraction des données
Intégration / réception
Acquisition technique
Validation des données (format, intégrité référentielle, intégrité sémantique)
Intégration dans les bases métier
Traitements associés
Transformation de format
Grands formats techniques XML, csv, JSON
Formats logiques des données (dates, montants, etc)

<!-- Slide number: 19 -->
# Les traitements d’intégration
Transcodification
Les données dans l’application A sont codifiées pour normaliser la saisie d’information, cette codification n’est pas nécessairement partagée
Taux de TVA, type de client, type de produit, poids, codes pays, etc…
Enrichissement
La donnée reçue fait référence implicite à des données non transférées, il peut être nécessaire d’enrichir la donnée, par exemple par des référentiels transverses partagés
Routage/orchestration
Entre les deux applications, la relation peut être plus complexe
1 -> N
1 parmi N
1 -> N en séquences
N en orchestration avec une logique intermédiaire
Cette logique gagne à ne pas être dans les applications, pour ne pas intégrer de la connaissance de la complexité du SI dans les applications
C’est une vraie logique de service : un guichet frontal qui masque la complexité
