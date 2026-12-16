<!-- Slide number: 1 -->
# middlewares pour les applications d’entreprisenotions de service et de contrat de service

JC Ferry

middlewares pour les applications d'entreprise
date
slide 1

### Notes:

<!-- Slide number: 2 -->
introduction
objectifs
Introduction à la notion de services
Faire percevoir les contraintes clés pour le choix de solutions d’entreprise
Quelques rudiments sur les aspects performances, disponibilité & exploitation

plan
S.O.A
Contrat de service
Eléments sur les performances
Eléments sur la disponibilité
middlewares pour les applications d'entreprise
date
slide 2

### Notes:

<!-- Slide number: 3 -->

![](Picture2.jpg)
Service

middlewares pour les applications d'entreprise
date
slide 3

### Notes:

<!-- Slide number: 4 -->
Notion de service
Un service correspond à une tâche exécutée par un fournisseur de service pour le compte d’un client
Dans la vie courante …
Services de renseignement,  Services de téléphonie
En informatique, un service se traduit par un échange d’informations entre fournisseur et client
Dans le cas général, le client n’est pas toujours l’initiateur …
La notion de service masque complètement les moyens et ressources pour la mise en œuvre
Notion de couplage « faible »
Tout le service est défini par un « contrat » qui détermine ce qui lie client et fournisseur
Plus le « couplage » est faible, plus la solution est robuste

middlewares pour les applications d'entreprise
date
slide 4

### Notes:

<!-- Slide number: 5 -->
Elements clés d’un service
Un contrat fonctionnel = objectif de l’échange
Définit ce que fait le service
Soit un accès aux données, un calcul, ou une mise à jour
Un contrat de données = contenu de l’échange
Définit la structure des données
Et leur sémantique
Un contrat d’interface technique = modalités
Protocoles, formats de données, etc...
Un contrat de service = engagements
Le contrat de service définit l’engagement du fournisseur
... Et du client ! Pensez aux conditions et limites qui s'appliquent à vous quand vous acceptez les conditions d'usage des services auxquels vous souscrivez (téléphonie, mail, jeux videos, …)

middlewares pour les applications d'entreprise
date
slide 5

### Notes:

<!-- Slide number: 6 -->
S(ervice) O(riented) A(rchitecture)
Le principe d’une architecture orientée services est de décomposer un système complexe en “services”
Chacun de ses composants fournit ou consomme des services aux autres composants du système
Pour des systèmes très complexes, cette approche peut être appliquée à plusieurs niveaux d’échelle
Le “dogme” de la S.O.A est que ces services sont (très) réutilisables au niveau de l’entreprise
Exemples de services : comptabilisation d’une facture, émission d’une commande, calcul d’un niveau de stock, etc...
La réalité est souvent différente ... Il y a beaucoup d'échanges "uniques" entre applications avec peu/pas de réutilisation
L’approche service est en tout cas une “bonne” méthode d’approche de l’intégration des SI

middlewares pour les applications d'entreprise
date
slide 6

### Notes:

<!-- Slide number: 7 -->
Principales typologies de service
Services pour la distribution de traitements
Plus vraiment envisageable de faire tous les traitements d’un SI dans un seul serveur/process
L’exécution immédiate d’un traitement (avec ou sans réponse)
L’exécution différée d’un traitement (avec ou sans réponse)
Le traitement peut être limité à un accès à une donnée
Le traitement peut être unitaire ou de masse
Services pour la distribution de données
Souvent nécessaire du fait de la distribution des traitements
Réplication de données (full vs delta)
Diffusion de données
Notification d’événements
Concentration de données
middlewares pour les applications d'entreprise
date
slide 7

### Notes:

<!-- Slide number: 8 -->
Contrat d’échange
Indépendamment du protocole, des données sont échangées entre fournisseur et client du service avec
Un format technique (ASCII ou binaire par exemple)
Un format logique (ie les informations échangées)
Habituellement on distingue :
Une entête
Une « payload » qui porte effectivement les données
La payload est souvent structurée par un contrat formel
IDL, WSDL, format de fichier
Eventuellement normes fonctionnelles (ex : EDI, SWIFT, etc…)
La description des données est
soit 100 % connue du client et du fournisseur (couplage fort)
Partiellement par le client et le fournisseur (couplage faible)
middlewares pour les applications d'entreprise
date
slide 8

### Notes:

<!-- Slide number: 9 -->
XML ….
XML s’est imposé comme l’esperanto des échanges informatiques
Un format techniquement neutre
Un format « auto décrit » via XSD et WSDL (SOAP) dans une grammaire qui exprime la syntaxe et une partie de sémantique
Les forces de XML :
Permet l’interopérabilité technique des systèmes sans éléments propriétaires incontrôlables
A favorisé la synergie et la collaboration de multiples éditeurs
Les limites de XML :
Les performances (liées à la lourdeur de XML)
Des normes complexes et rarement respectées à 100%
XML est un langage et en porte toute la complexité
XML ne normalise rien sur le fond : uniquement sur la forme
middlewares pour les applications d'entreprise
date
slide 9

### Notes:

<!-- Slide number: 10 -->
JSON….
JSON, tiré par la « transformation digitale », très emprunt des besoins fronts
Un format techniquement neutre
Un format « auto décrit »
Les forces de JSON :
Beaucoup des qualités de XML
Beaucoup moins de complexité
Les limites de JSON:
Simple… voire simpliste
La complexité se réintroduit via des initiatives pour réintroduire du schéma dans le schemaless…
JSON schema
SWAGGER (OpenAPI)
middlewares pour les applications d'entreprise
date
slide 10

### Notes:

<!-- Slide number: 11 -->
Is API something else ???
SOAP et la SOA sont morts, vive les APIs et les micro services !!!
En quoi est ce différent ? Pas grand-chose …
Une philosophie un peu différente, plus pragmatique et moins abstraite
Une logique de construction des services, autour de la notion de ressource (REST) qui fait un levier plus fort sur http et de la notion d’objets

Mais tout ne s’exprime pas (encore) en services…
middlewares pour les applications d'entreprise
date
slide 11

### Notes:

<!-- Slide number: 12 -->
Et la préhistoire….
Formats métiers (EDI, SWIFT), mais évoluent tous vers XML ou JSON
Format « CSV » encore très utilisé par sa simplicité et sa densité
Format de fichiers ou messages spécifiques (ex : progiciel SAP & IDOC)
middlewares pour les applications d'entreprise
date
slide 12

### Notes:

<!-- Slide number: 13 -->

![](Picture2.jpg)
Contrat de service

middlewares pour les applications d'entreprise
date
slide 13

### Notes:

<!-- Slide number: 14 -->
Contrat de service
Un service informatique est caractérisé par :
Son cadre d’usage
Ses caractéristiques de performances
Ses caractéristiques en termes de risques
Son coût
Un contrat de service définit des engagements sur ces axes qui ne sont pas indépendants
L’usage influe sur les performances
La couverture des risques se fait (souvent) au détriment des performances
Le coût a à l’évidence un lien avec les axes précédents
Cette notion de contrat de service est essentielle pour toute solution informatique

middlewares pour les applications d'entreprise
date
slide 14

### Notes:

<!-- Slide number: 15 -->
Contrat de serviceL’usage
L’usage d’un service couvre plusieurs facettes
Les plages de service
La description de la charge de travail
La répartition du travail entre les “clients”
Le comportement dans le temps de la charge
Les évolutions de l’usage dans le temps
Quelques exemples de charge
Une charge interactive
Une charge batch
Dans le contexte plus spécifique des middlewares d’entreprise :
Une charge de service synchrone
Une charge de service asynchrone

middlewares pour les applications d'entreprise
date
slide 15

### Notes:

<!-- Slide number: 16 -->
Contrat de serviceLes performances
Les performances d’un service adressent la relation entre deux points :
Le travail à effectuer
Le temps requis pour le faire
Le travail à effectuer contient
non seulement le traitement de l’information,
mais également les surcoûts éventuels liés à la distribution du traitement et données
Le temps couvre plusieurs aspects
La puissance : ie combien de travail par unité de temps
La latence : ie le temps d’attente pour avoir le résultat
La constance des temps : ie le caractère régulier et prévisible
N’ont de sens que dans le contexte d’un usage

middlewares pour les applications d'entreprise
date
slide 16

### Notes:

<!-- Slide number: 17 -->
Contrat de serviceLes risques
Les principaux risques (DICP)
Risques d’indisponibilité
Risques de pertes ou corruption de données
Risques de confidentialité
Risques de preuve
Le risque nul n’existe pas,
Encore moins dans un système distribué !!!
Les middlewares ont une part clé dans leur maîtrise
L’intégrité du système global doit s’appuyer sur un comportement déterministe et fiable du middleware
Mais les produits sont rarement capables de tenir un contrat de service sans hypothèses plus fortes sur l’usage
Car dans le cas général, le risque sur un système logiquement ou physiquement distribué est très complexe à couvrir
middlewares pour les applications d'entreprise
date
slide 17

### Notes:

<!-- Slide number: 18 -->
Contrat de serviceLes coûts
Les coûts matériels et logiciels
Ils sont directement liés à la puissance informatique développée
Le coût de la puissance n’est pas linéaire
Ils induisent des coûts récurrents (maintenance)
Les coûts de projet
Coûts de mise en oeuvre initiale
Et coûts récurrents qui en découlent
Les coûts d’opération
Ils sont essentiellement liés au nombre d’objets à opérer
Et à la complexité de l’architecture
Il n’y a pas de solution sans une évaluation des coûts
Et les coûts récurrents sont souvent prépondérants
middlewares pour les applications d'entreprise
date
slide 18

### Notes:

<!-- Slide number: 19 -->

![](Picture2.jpg)
Performances
Quelques points de réflexion
Exemples
middlewares pour les applications d'entreprise
date
slide 19

### Notes:

<!-- Slide number: 20 -->
PerformancesIdées reçues
la performance d’un système est relative (aucun n’est performant ou peu performant dans l’absolu)
il y a (encore) des limites et des seuils difficiles (ou impossibles) à franchir
Exemples : un échange réseau a une latence 1000 fois supérieure  à un échange intra machine, un accès disque a une latence de qq ms, etc...
le but n’est jamais d’être le plus performant possible, mais de satisfaire les besoins
on peut néanmoins souhaiter connaître les performances maximales (= aux limites) d’un système pour de bonnes raisons (capacity planning...)

middlewares pour les applications d'entreprise
date
slide 20

### Notes:

<!-- Slide number: 21 -->
PerformancesCompromis entre 3 termes
l'optimisation d'un système est la recherche d'un compromis entre 3 termes
la performance élémentaire (exemple: temps de réponse)
la capacité à tenir une charge importante (exemple: nombre d'utilisateurs concurrents)
la consommation de ressources (exemple: secondes cpu cumulées)
c'est un curseur à 3 pôles, lorsqu'on favorise un axe, on défavorise au moins un des deux autres
exemple Oracle:
petite charge: 1 write / commit
favorise TR contre charge et coût
forte charge: 1 write / plusieurs commits
favorise charge contre TR et coût
perf élémentaire

tenue de charge
conso ressources
middlewares pour les applications d'entreprise
date
slide 21

### Notes:

<!-- Slide number: 22 -->
PerformancesGoulet d’étranglement
= facteur limitant = ressource critique
dans des conditions données, élément définissant les performances globales du système car tous les autres éléments l’attendent
grandes familles de goulets d’étranglement
mémoire
cpu
entrées/sorties (accès disques, réseau, imprimantes…)
ressource de synchronisation (verrou): processus en attente les uns des autres sur un point de synchronisation
un goulet d’étranglement ne se manifeste que s’il n’y en a pas un plus fort qui le masque
middlewares pour les applications d'entreprise
date
slide 22

### Notes:

<!-- Slide number: 23 -->
PerformancesExemples de points de mesure
mémoire
mémoire physique disponible/utilisée
mémoire virtuelle disponible/utilisée
activité de pagination (swap)
entrées/sorties disque
débit périphérique par périphérique (regroupé par axe, décomposé par système de fichier)
latence
entrées/sorties réseau
débit (donc saturation)
latence
cpu
décomposition de l’activité cpu en système/utilisateur/inactif/périph
répartition entre les cpu (sont-ils tous actifs?)
changements de contexte
ressource de synchronisation (verrou)
nombres d’échec d’acquisition de verrou
temps de rétention d’un verrou
durées d’attente de mise a disposition d’un verrou
malheureusement, il n’est pas forcément évident de connaître tous les verrous d’un système…
middlewares pour les applications d'entreprise
date
slide 23

### Notes:

<!-- Slide number: 24 -->

![](Picture2.jpg)
Disponibilité
Quelques définitions
Des probabilités
Mécanismes
middlewares pour les applications d'entreprise
date
slide 24

### Notes:

<!-- Slide number: 25 -->
DisponibilitéQuelques définitions
La disponibilité adresse la problématique du comportement d’un système face à des pannes
En cas de sinistre majeur on parle plutôt de continuité
Le taux de disponibilité
Le RTO mesure le délai de remise en service
Le RPO mesure la perte de données

middlewares pour les applications d'entreprise
date
slide 25

### Notes:

<!-- Slide number: 26 -->
DisponibilitéDes probabilités …
MTBF : Mean Time Between Failures
Le taux de disponibilité intègre non seulement les incidents matériels, mais également les autres incidents ou arrêts de service (éventuellement planifiés)
La première cause d’indisponibilité est … humaine !!
La disponibilité de deux composants branchés en série est ?? .???? de la disponibilité des deux composants
La disponibilité de deux composants branchés en parallèle = ???
Dans un système complexe, le plus souvent, les composants fonctionnent … en série !!!

middlewares pour les applications d'entreprise
date
slide 26

### Notes:

<!-- Slide number: 27 -->
DisponibilitéMécanismes
Le cœur de la disponibilité est l’élimination des SPOFs (Single Point of Failure)
L’élimination des SPOFs n’élimine par les risques : elle les réduit
Les « gros » incidents sont souvent des défaillances multiples
Deux méthodes principales :
La bascule d’un système sur un autre de « secours »
La répartition des traitements sur plusieurs systèmes
Les stocks de données sont toujours un problème, car très difficiles à dupliquer …
En cas d’incident, le comportement doit être connu : le traitement est effectué ou non

middlewares pour les applications d'entreprise
date
slide 27

### Notes:

<!-- Slide number: 28 -->

![](Picture2.jpg)
Exploitabilité
Exploitation ???
Points clés
middlewares pour les applications d'entreprise
date
slide 28

### Notes:

<!-- Slide number: 29 -->
Exploitation ???
Le métier de l’exploitation ou de la production est très similaire à celui de la production industrielle
Mais on n’est pas encore à l’ère industrielle …
Le rôle de la production est d’assurer le bon fonctionnement de la chaîne de production et notamment de :
Assurer la maintenance,
Gérer les pannes et incidents,
Superviser la production,
Planifier la production et la capacité,
Faire évoluer les processus et les gammes avec un impact minimal sur la production

middlewares pour les applications d'entreprise
date
slide 29

### Notes:

<!-- Slide number: 30 -->
ExploitationPoints d’attention clé
L’exploitation d’un SI est de plus en plus complexe du fait de l’intégration de tous les composants
Les principaux facteurs de complexité du middleware
Les probabilités sont contre nous … (nombre de systèmes)
La difficulté de maîtriser les interactions entre systèmes, notamment avant, pendant ou après des incidents
L’hétérogénéité technologique et applicative des composants impliqués
L’absence d’outils communs et transverses permettant l’analyse et la correction des anomalies
On ne conçoit pas un système uniquement pour le fonctionnement « normal »
… mais pour pallier les différents types d’incidents
Et aider les exploitants à assurer le service

middlewares pour les applications d'entreprise
date
slide 30

### Notes:

<!-- Slide number: 31 -->

![](Picture2.jpg)
compléments
questions sur cours :
Jean-christophe.ferry@enioka.com - 06 10 35 02 57
téléchargement slides :
http://sigl.epita.net/private/
ce support de cours est la propriété de Grégoire Barbier et JC Ferry, tous droits réservés
middlewares pour les applications d'entreprise
date
slide 31

### Notes:
