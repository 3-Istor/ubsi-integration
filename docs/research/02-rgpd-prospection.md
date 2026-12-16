# Recherche 02 · RGPD et prospection : ce que la cible doit permettre

Pas un avis juridique : un cadrage pour savoir quels flux et quelles données la CMP doit porter. Vérifié le 16/12/2026.

- **Particuliers (B2C), e-mail et SMS** : consentement préalable (article L.34-5 du CPCE). Exception : client existant, produits ou services analogues, avec opposition simple.
- **Professionnels (B2B), e-mail** : un régime d'opposition (opt-out) suffit si le message est en rapport avec la profession de la personne, avec information et droit d'opposition. La CNIL recommande une case à cocher, jamais pré-cochée.
- **Durcissement en cours** : la CNIL a fait de la prospection une priorité de contrôle et encadre les pixels de suivi dans les e-mails (consentement préalable).
- **Fichiers achetés** : la preuve du consentement ou de l'information doit suivre la donnée ; la transmission à des partenaires est encadrée.

## Ce que ça impose à l'architecture

1. Chaque contact porte **sa base légale et sa source** (achat de fichier, site, commercial) : attributs du MDM, pas seulement de la CMP.
2. La CMP est **consultée avant chaque envoi** (Adobe, CDP, call centers partenaires) : un flux synchrone de contrôle ou une liste de suppression poussée en continu par Kafka.
3. Les médecins, avocats… sont des professionnels, mais certains utilisent une adresse personnelle : le statut B2B ou B2C se décide **par contact**, pas par société.
4. Les pixels de suivi des campagnes dépendent d'un consentement : flux « consentement » → Adobe Campaign aussi.

Sources : [CNIL, prospection par courrier électronique](https://www.cnil.fr/fr/la-prospection-commerciale-par-automates-dappel), [CNIL, communications électroniques](https://www.cnil.fr/fr/communication-electronique-quelles-regles), [CNIL × Bpifrance, fiche relation client](https://WWW.CNIL.FR/sites/cnil/files/atoms/files/bpi-cnil-rgpd_fiche_2_ameliorez-maitrisez-votre-relation-client_0.pdf), [CMS, prospection et RGPD](https://cms.law/fr/fra/legal-updates/prospection-commerciale-et-rgpd-vers-un-durcissement-du-cadre-juridique).
