# Recherche 01 · Ce que les outils imposés savent déjà faire entre eux

Vérifié le 16/12/2026 sur la documentation des éditeurs. Chaque point dit ce qu'il change pour notre cible.

## Zuora ↔ Salesforce : un connecteur natif existe

- Le connecteur Zuora pour Salesforce CRM (ex-Zuora 360) pousse vers Salesforce les comptes de facturation et leurs objets liés : abonnements, factures, paiements, moyens de paiement, avoirs. Il synchronise aussi le catalogue produit.
- Le lien se fait par le champ « CRM Account ID » de Zuora : un compte Zuora sans ID de compte Salesforce n'est pas synchronisé.
- Modes : manuel, planifié, à la demande (depuis Salesforce) et temps réel ; les volumes consomment les limites d'API Salesforce (Bulk API).
- Un autre connecteur relie Salesforce CPQ à Zuora (comptes, hiérarchies de comptes, commandes et avenants).

**Conséquence pour nous** : le flux « factures et abonnements vers Salesforce » peut passer par ce connecteur natif plutôt que par Kafka. C'est un vrai choix à justifier (ADR-0005) : connecteur éditeur (rapide, maintenu, mais point à point et invisible du bus) contre événements Kafka (découplé, rejouable, mais à construire). Et il impose une règle : **l'ID du compte Salesforce doit exister avant le compte Zuora** → l'ordre de création compte client → compte de facturation est un flux à dessiner.

Sources : [Zuora 360 overview](https://docs.zuora.com/en/zuora-platform/integration/integration-hub/zuora-360-plus-and-zuora-360/zuora-360-overview), [sync types](https://docs.zuora.com/en/zuora-platform/integration/integration-hub/core-connectors-and-applications/zuora-360/zuora-360-overview/zuora-360-sync-types-for-billing-accounts-and-related-objects), [Salesforce CPQ ↔ Zuora accounts](https://docs.zuora.com/zuora-platform/integration/integration-hub/billing-connector-for-salesforce-cpq/salesforce-cpq-connector-sync/accounts-sync-between-salesforce-cpq-and-zuora).

## Salesforce → Kafka : connecteurs CDC et Platform Events

- Le connecteur Kafka Connect « Salesforce CDC » capte les créations, modifications, suppressions d'enregistrements Salesforce et les écrit dans un topic. Un connecteur « Platform Events » fait de même pour des événements métier définis dans Salesforce.
- Livraison **au moins une fois** : après un redémarrage, des doublons sont possibles. Une seule tâche par connecteur.
- Les Platform Events sont conservés 72 h (haut volume) ou 24 h (standard) côté Salesforce pour le rejeu.
- Un connecteur « sink » écrit dans Salesforce depuis Kafka.

**Conséquence** : « devis accepté » et « compte modifié » peuvent sortir de Salesforce sans code, et le principe du cours « Idempotence, at least once, possibly many » n'est pas théorique : les consommateurs doivent dédoublonner (clé d'événement + version).

Sources : [Salesforce CDC source](https://docs.confluent.io/kafka-connectors/salesforce/current/change-data-capture/overview.md), [Platform Events source](https://docs.confluent.io/kafka-connectors/salesforce/current/platformevents/overview.md), [connecteurs Salesforce](https://docs.confluent.io/kafka-connectors/salesforce/current/overview.md).

## Magento (Adobe Commerce) B2B : comptes société, catalogues partagés, devis négociés

- Le module B2B ajoute les comptes société (divisions, utilisateurs, rôles), des catalogues partagés avec des prix par société, et des devis négociables entre acheteur et vendeur avant commande.

**Conséquence** : recouvrement avec le CPQ et le CRM. Qui porte le devis négocié d'un grand compte : Magento, le CPQ ou Salesforce ? Qui porte la hiérarchie société ? Notre réponse proposée : Magento expose, le CPQ calcule, Salesforce porte la relation ; les devis négociables de Magento restent désactivés pour éviter un second maître des devis (ADR-0006, à valider).

Sources : [Adobe Commerce B2B introduction](https://experienceleague.adobe.com/en/docs/commerce-admin/b2b/introduction), [API REST B2B](https://developer.adobe.com/commerce/webapi/rest/b2b/).

## Okta : fédération des grands comptes

- Okta se connecte à tout fournisseur d'identité d'entreprise en SAML ou OIDC ; quand la relation B2B s'arrête, couper la connexion révoque tous les utilisateurs du partenaire. L'administration peut être déléguée aux partenaires.
- Côté Okta Customer Identity (Auth0), « B2B Connect » gère des « Organizations » et l'auto-configuration SSO par le client (Entra ID, Google Workspace, Okta Workforce, ADFS…).

**Conséquence** : la fédération d'un grand compte est un flux d'identité à dessiner (IdP du client → Okta → nos applis) et un objet de donnée (« organisation » Okta) à relier au compte client du MDM.

Sources : [Okta, Integrate Enterprise Identities](https://www.okta.com/fr-fr/solutions/projects/integrate-enterprise-identities/), [Auth0 B2B Connect Enterprise](https://auth0.com/docs/get-started/b2b-connect-enterprise).

## CDP en B2B : profils de comptes

- Adobe Real-Time CDP B2B Edition unifie des profils de personnes **et de comptes** depuis plusieurs sources, avec rapprochement lead → compte. Les profils de comptes sont réservés à cette édition.
- Alternative : Salesforce Data 360 (nom de Data Cloud depuis octobre 2025).

**Conséquence** : en B2B, une CDP « B2C » ne suffit pas ; il faut l'édition qui connaît le compte. Et la CDP ne remplace pas le MDM : elle consomme le golden record.

Sources : [Account profiles, RT-CDP B2B](https://experienceleague.adobe.com/en/docs/experience-platform/rtcdp/account/account-profile-overview), [Salesforce Data 360](https://www.salesforce.com/ap/products/data/).
