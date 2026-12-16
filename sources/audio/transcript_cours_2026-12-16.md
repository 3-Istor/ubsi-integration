# Transcript — Cours UBSI, présentation du projet « Programme Commerce » (16/12/2026)

- Source : `recording2026-12-16_20-03-47.m4a` (27 min 41 s, mono 44,1 kHz)
- Moteur : Whisper large-v3-turbo (faster-whisper, int8, beam 5, VAD), langue forcée FR
- Vérification : 7 passages douteux retranscrits une seconde fois avec un lexique métier ; 119 mots sur 5 323 (2,2 %) ont une confiance < 0,35, presque tous des mots-outils ; aucune coupure : les segments couvrent 00:01 → 27:41.
- Corrections appliquées (29) : termes métier mal reconnus (« référencier » → référentiel, « 7K » → self care, « Octa » → Okta, « Apg » → Apigee, « que summer care » → customer care, « compels d'APN sortant » → campagnes d'appels sortants, « obsell » → upsell…).
- `[?]` = correction probable mais pas certaine ; `[inaudible]` = non récupérable.
- Le nom du client réel dont s'inspire le cas n'est volontairement pas retranscrit (le prof a dit ne pas vouloir qu'on puisse le retrouver).
- Passage reconstruit à 14:09 : « Un seul socle datalake, mais on construit sur l'existant, c'est de l'AWS » (les deux passes donnent « socle d'Actalake … c'est de la WS ») → **à confirmer avec le prof**.
- Montants (19:00) : le prof se corrige : 2 Md€ → **1 Md€ de CA**, « au niveau global européen » ; puis « 500 millions », sans qu’on sache si c’est le périmètre du programme → à confirmer.

---

[00:01.04] D'accord ? Donc le cadre, c'est un grand programme de refonte du commerce, d'une société, d'un métier, et de commercialiser en B2B, encore une fois, ça s'inspire de [client réel, nom volontairement non retranscrit], mais c'est un cas un peu simplifié pour que ça ne soit pas trop hyper métacomplexe et que je n'ai pas trop d'éléments de contexte à vous donner.
[00:20.96] Donc B2B, trois grandes lignes de produits, de services sur des contenus qui correspondent à des natures de contenus et des services documentaires qu'on peut mettre autour de ces contenus.
[00:31.88] C'est du contenu professionnel. Donc je connais la santé, je peux donner des services de diagnostics, de recommandations, de recherches, etc.
[00:43.74] Donc vous voyez ça comme il y a du contenu intellectuel et des services qui permettent de voir le contenu brut, qui est à l'origine rédactionnel, livre, et qui se transforme en ce moment en texte navigable,
[01:01.70] cherchable, compris par une IA. Ok ? Donc on fait des services de plus en plus élaborés sur une matière brute qui est le sachant qui a écrit toute sa science dans Wikipédia en gros.
[01:11.08] Vous voyez la philosophie de l'offre. Et donc il y a trois familles contenues avec des sociétés qui ont été rachetées. Donc elles ont chacune leur propre pratique historique.
[01:22.94] L'objectif de ce programme c'est de dire maintenant j'ai une offre commune pour tous mes clients avec une approche commerciale, mutualisée, des bonnes pratiques et je vais être capable d'acheter d'autres sociétés plus tard.
[01:33.12] Donc pour faire ça, j'ai une plateforme commerciale unique. Ok ? Et donc ce programme a comme objectif, sur la base de l'existant, de construire cette plateforme commerciale.
[01:44.38] Les grandes fonctionnalités de cette plateforme commerciale, c'est des outils de marketing digital. Donc marketing digital c'est capable de faire des campagnes e-mail, des campagnes sur les réseaux sociaux,
[01:55.12] de mettre des pubs, des accroches quand vous naviguez sur le site web pour essayer de vous retenir, collecter de l'information en vous concernant pour vous re-pinger partout où on peut.
[02:03.20] Enfin vous connaissez un peu tous les trucs qui va autour du marketing digital. Donc on s'attend à voir tout cet outillage de marketing digital à la fois de la prospection chaude et de la prospection froide.
[02:13.95] C'est à dire je peux acheter un fichier de c'est quoi tous les médecins de la terre à qui je pourrais vendre mon bazar.
[02:20.25] Ben tous les médecins de la terre à qui je peux vendre mon bazar, il y a un registre, je peux les prendre un par un, leur téléphoner. Ça ne veut pas dire que c'est mes clients.
[02:28.03] Deuxième point, l'e-commerce. Ah oui, en 2027 des produits digitaux, non on ne fait pas toc toc à la porte pour vendre des encyclopédie.
[02:35.47] Donc on va vendre beaucoup en digital. Même si c'est du B2B. CRM, moi j'ai quand même à avoir des forces de vente.
[02:43.70] Parce que même si je ne vais pas aller toquer chez tout le monde, si je vends à Orange ou à la BNP pour certains contenus,
[02:50.58] je ne vais pas leur vendre des contenus de santé à eux, mais bref selon la nature des clients, il y a des grands comptes.
[02:55.60] Et ces grands comptes, je vais aller les voir, discuter avec eux, j'aurai des commerciaux qui vont les voir régulièrement,
[03:00.22] qui connaissent leurs clients et qui vont entretenir leurs relations.
[03:02.92] Puis un CRM, ça sert aussi au care, customer care, customer success.
[03:06.44] C'est-à-dire une fois que j'ai vendu, le client utilise mes outils, et puis ça chie, ça merde, il n'est pas content,
[03:11.62] il fait des réclamations, il veut étendre son contrat, il veut le résilier, il veut ajouter un utilisateur, en enlever un.
[03:16.72] Bref, il veut du service autour du produit et du service qu'il a acheté.
[03:21.02] Donc le CRM, c'est les deux facettes, sales et care.
[03:25.92] CPQ, Configure, Price and Quote.
[03:28.38] Vous allez sur Amazon, vous achetez une VM, vous cliquez, puis à la fin, vous dites que c'est 2$ par heure.
[03:34.25] Bon, c'est un sain CPQ, c'est clair ?
[03:36.98] C'est la partie qui, en fonction de ce que vous avez configuré, donne le prix.
[03:42.45] Là, c'est un modèle d'abonnement, ça vous dit que ça coûtera tant par an, par mois ou par unité d'œuvre.
[03:47.92] Donc c'est le modèle d'abonnement, configuré en fonction des produits que vous souscrivez, et en fonction de ça, qui va vous faire une facturation B2B.
[03:58.34] Alors non, le CPQ ne fait pas la facturation, le CPQ ne fait que faire le pricing.
[04:03.48] Derrière, il y a un ERP, qui est plus bas, et l'ERP, c'est son job de prendre une commande qui a été faite par un client qui dit,
[04:11.08] « Hey, j'ai acheté 3 VM, je dis VM pour transposer dans votre monde, mais là, ce n'est pas des VM qu'on vend, c'est du contenu et des abonnements à des services digitaux. »
[04:20.56] Mais j'ai vendu tel et tel service, à un moment, on s'était dit que ça coûtait 3€ par mois.
[04:27.18] Tous les mois, je vais t'envoyer une facture de 3€, on est d'accord, puisque tu l'as acheté.
[04:30.98] Donc soit je vais débiter directement sur ton compte, je t'émettrai une facture parce qu'on est en B2B,
[04:35.12] et puis je vais faire ma comptabilité derrière, parce que je suis un grand garçon et je gère mon argent.
[04:39.50] Puis je vérifie que le client paye, puis s'il ne paye pas, je résilie son abonnement.
[04:42.68] Ça, c'est le job de l'ERP.
[04:44.54] Référentiel client, c'est là qu'on va gérer le client, et les bases de prospection.
[04:48.84] En tout cas, c'est la question qu'on doit se poser, c'est comment on gère la prospection de tout ça.
[04:55.26] Et puis, bien entendu, il me faut un data truc pour bourrer toutes les données qu'on a,
[04:59.94] parce qu'on pense que ça peut être utile pour le commerce.
[05:03.34] C'est à peu près clair ?
[05:04.60] Ça, c'est le bazar fonctionnel qu'on doit avoir en tête pour traiter ce domaine-là [?].
[05:13.10] Ensuite, c'est quoi les objectifs du métier ?
[05:16.90] Vous allez voir que l'existence du SI est un peu merdique,
[05:18.94] mais en gros, on parle de N sociétés indépendantes avec des équipes commerciales dédiées,
[05:23.82] et on veut des équipes commerciales qui puissent être mutualisées au moins en partie,
[05:28.00] quitte à ce qu'il reste des expertises verticales sur certains des produits,
[05:31.26] mais on veut pouvoir mutualiser, avoir un effet de masse, plateforme, et donc à mutualiser tout ça.
[05:36.72] Donc, une vision par grande ligne de produits,
[05:39.96] donc on a trois grands domaines,
[05:41.90] un pays déployé et une offre refondue pour être cohérente et pouvoir être unifiée.
[05:48.02] Même si c'est des trucs qui sont les uns à côté des autres, techniquement,
[05:52.16] d'un point de vue de l'offre aux clients, j'ai des marques,
[05:55.28] un peu, vous voyez, Kering, LVMH, il y a plein de marques.
[06:00.16] Et pour autant, le commerce, potentiellement, sur certains aspects,
[06:02.78] notamment le digital, il est mutualisé.
[06:04.78] Donc il y a une cohabitation entre les marques,
[06:06.48] qui est une identité de qualité des produits qu'on vend.
[06:09.92] Donc, je ne sais pas, vous voyez, dans la santé, il y a des livres qui font un peu référence.
[06:14.63] Le Vidal, c'est un peu la référence.
[06:17.05] En droit, c'est Dalloz.
[06:18.59] Bah, c'est des grandes marques, et donc la marque, elle existe.
[06:21.29] On ne peut pas la détruire.
[06:22.75] Elle sert.
[06:23.79] Mais elle sert, pas forcément, à structurer la manière dont on délivre le service
[06:29.99] et la manière dont on le commercialise complètement.
[06:32.79] Donc, l'objectif, c'est d'avoir plus qu'un seul CRM [= un seul CRM],
[06:35.01] qui unifie toutes les forces de vente,
[06:36.81] et qui permet de mutualiser le customer care.
[06:39.35] Pour éviter, j'ai acheté deux produits dans deux maisons,
[06:42.91] et je parle à deux mecs différents, qui ne se parlent jamais.
[06:46.29] Et puis aussi, qui peut être utilisé par des partenaires externes
[06:48.83] pour faire des campagnes d'appels sortants, par exemple, pour renouveler les abonnements.
[06:53.91] Un seul CPQ de référence,
[06:55.59] pouvoir maîtriser les marges sur tous les produits,
[06:58.69] et pouvoir pousser les produits de manière centrale,
[07:01.93] et pas être obligé de se dire, ah oui, mais dans ce produit-là,
[07:04.39] il faut modifier les produits comme ça, les tarifs comme ça.
[07:06.87] But, c'est avoir une tarification, une mécanique commune.
[07:11.01] Un nouveau socle de vente digital.
[07:14.09] Donc, en gros, l'idée, c'est de dire, bah, quand je vends des abonnements,
[07:16.89] regardez Amazon, c'est pas parce que je vends une VM ou que je vends un service d'IDP.
[07:21.79] Bah, c'est la même expérience, en fait.
[07:23.79] Mais pensez pas qu'il y a un monolithe derrière.
[07:25.95] C'est un peu plus compliqué que ça, la vie.
[07:29.59] Une seule expérience digitale, mais déclinée par marque et offre de produits.
[07:32.59] Donc, on veut pouvoir être capable d'exposer les marques indépendamment,
[07:35.83] mais sachant qu'on veut qu'un client, qui est client de trois marques,
[07:39.49] il a un seul espace client, il n'en a pas douze.
[07:41.71] Donc, il voit ses factures, il peut les mutualiser, il peut payer qu'une fois.
[07:44.73] Enfin, c'est ses choix, lui.
[07:45.85] Soit il veut cloisonner en N marques,
[07:47.99] soit il veut travailler de manière unifiée avec toutes les marques.
[07:50.71] Voir combien il dépense avec les X marques qu'il consomme.
[07:56.59] Et puis, dans tout ça, une vision datacentrique,
[08:00.29] avec un partage complet de la donnée client,
[08:02.25] en particulier dans tous les acteurs internes et externes.
[08:04.47] C'est-à-dire qu'il n'y a qu'une seule vérité pour tout le monde.
[08:07.39] Ah oui, vous venez de m'appeler.
[08:08.73] Mais oui, j'ai vu, vous avez fait une demande en digital.
[08:10.79] Elle est en train d'être traitée.
[08:12.97] Votre compte est actif.
[08:13.91] Vous pouvez le tester. Je vous envoie une URL.
[08:16.05] C'est typiquement ce qu'on veut être capable de faire comme expérience.
[08:20.25] Et ça, adossé à une vision commune de la data,
[08:22.85] qu'elle soit le canal par lequel on est entré.
[08:25.75] Ça, c'est la vision un peu métier du programme.
[08:29.20] Architecture existante.
[08:30.08] Sachant que je vais le faire sur un schéma,
[08:31.46] mais vous aurez le texte pour regarder après.
[08:33.36] Mais c'est un peu le foutoir.
[08:35.58] C'est-à-dire, on a un vieux référentiel client,
[08:38.44] qui en réalité, en fait, j'en ai mis un,
[08:40.42] mais il est décliné. Il n'y en a qu'un.
[08:42.82] Mais à l'intérieur, il y a quand même encore les clients
[08:46.14] de chacune des entités avec des données
[08:47.86] pas très bien alignées entre les différents périmètres.
[08:52.66] C'est-à-dire, on a fusionné un peu brutalement des clients,
[08:55.10] mais on a gardé la cohabitation des données spécifiques à chaque client.
[08:59.52] Donc, c'est un peu du copier-coller.
[09:01.56] Pas génial.
[09:04.86] On a trois ERP.
[09:07.49] On a trois CPQ, dont deux qui se ressemblent,
[09:10.85] qui sont liés directement avec les bases de données de deux ERP
[09:13.85] pour les deux qui sont à droite.
[09:15.31] Et on a un petit CPQ Lite dans le CRM qu'on a,
[09:19.33] mais qui, en gros, est super basique.
[09:21.59] Avec 10 000 lignes, il faut choisir la ligne qu'il faut
[09:25.85] pour arriver au bon prix.
[09:27.19] Donc, il y a 18 critères pour choisir la ligne.
[09:28.99] C'est un peu un enfer.
[09:30.77] C'est-à-dire que le CPQ n'est pas de la configuration.
[09:34.63] C'est X combinatoires qui sont [inaudible],
[09:37.41] de tout l'espace possible.
[09:39.47] Ce n'est pas tout à fait l'expérience qu'on veut pour les clients.
[09:43.17] En gros, c'est un bottin de 500 pages.
[09:45.37] A toi de connaître que c'est à la 321e page, ligne 5,
[09:49.25] qu'il y a la configuration qui correspond à ce que demande ton client.
[09:58.16] Vous pouvez aller regarder les produits sous-jacent.
[10:00.00] Je n'ai pas donné les noms des produits
[10:01.76] parce que je ne veux pas non plus que vous puissiez retomber sur le vrai client.
[10:07.08] Mais typiquement, c'est un CRM Legacy français
[10:11.88] qui est en voie de disparition.
[10:16.39] On a Adobe Campaign pour la partie marketing digitale
[10:20.42] qui est très orientée batch pour aller regarder le produit.
[10:23.36] Ça fait surtout des campagnes mail avec une base de données qu'il faut se faire à la main.
[10:29.09] Qu'est-ce qu'on a d'autre ?
[10:30.13] Et on a une Data Platform qui est en l'état,
[10:32.71] on a réussi à y bourrer les données en vrac qu'on avait dans les ERP.
[10:36.97] C'est à peu près tout ce qu'on a fait.
[10:39.66] OK ?
[10:40.10] Puis on a quelques données qui viennent du CRM.
[10:42.68] Et tout ça, tout ce qu'on voit là, ça marche en batch avec des ETL.
[10:47.43] OK ?
[10:52.46] Alors, qu'est-ce qu'on veut faire ?
[10:57.48] En gros, on veut un seul outil d'e-commerce décliné par marque.
[11:01.46] C'est-à-dire, un seul outil, un seul core-système décliné par marque.
[11:05.86] C'est-à-dire, je vais l'instancier quand même N fois
[11:07.48] pour avoir la référence et le produit de chaque marque.
[11:12.50] Un self care digital unifié
[11:14.84] avec quelques spécificités propres aux produits de chacune des entités.
[11:19.07] Une app mobile.
[11:20.79] Un seul IDP.
[11:21.85] Vous savez ce que c'est qu'un IDP ?
[11:24.89] Oui, c'est bon.
[11:26.39] Donc un seul IDP qui a la capacité de faire la fédération d'identité
[11:29.95] parce qu'on est dans un contexte B2B.
[11:33.68] En l'occurrence, si j'ai choisi, c'est Okta.
[11:37.89] Un seul IDP pour les collaborateurs, qui ont X outils eux aussi.
[11:42.51] Et ça, c'est Microsoft Azure.
[11:45.51] Un seul CRM, il est choisi.
[11:46.81] C'est l'objet du programme que de déployer.
[11:49.39] Un des objectifs du programme.
[11:50.69] Il est choisi, c'est Salesforce.
[11:52.95] On veut un seul CPQ.
[11:54.17] Par contre, on ne sait pas si on va prendre celui de Salesforce
[11:56.07] et ou celui de l'ERP qu'on a prévu de choisir.
[12:00.41] [inaudible]
[12:02.62] On ne sait pas trop quoi faire pour le référentiel produit cible.
[12:06.20] C'est-à-dire, on aimerait bien qu'il y ait un référentiel produit.
[12:08.06] Il n'y en a pas historiquement.
[12:08.92] Il était bourré dans les ERP.
[12:14.59] Il faut un nouvel outil de référentiel client
[12:17.77] parce que le machin en développement spécifique qu'on a fait il y a 10 ans,
[12:20.77] il a bout de souffle.
[12:21.87] Ce n'est pas un vrai référentiel.
[12:23.01] Il y a des doublons partout.
[12:24.21] Il n'y a pas de qualité de données.
[12:25.33] Et c'est segmenté.
[12:26.43] Le modèle est à chier.
[12:27.93] Donc, il faut revoir ça.
[12:30.25] Et on veut qu'il soit RGPD compliant by design.
[12:33.39] C'est-à-dire, en gros, qu'on puisse maîtriser le circuit de la donnée client personnel
[12:39.26] dans tous les systèmes et qu'on puisse faire un exercice de droit
[12:43.48] et qu'on puisse donner ses consentements explicitement aux finalités qui sont exposées.
[12:47.56] Les finalités, c'est principalement marketing.
[12:51.66] Est-ce que j'accepte d'être démarché ?
[12:54.00] Dans le cadre, quand je suis client, j'ai quelque chose sur lequel je peux faire des opt-in,
[12:58.48] c'est-à-dire d'être notifié de contenus nouveaux.
[13:01.14] Donc, j'ai un certain nombre de services qui vont avec ça,
[13:03.30] mais qui vont de pair avec des cross-sells déguisés et des upsells déguisés.
[13:09.36] Donc, c'est les principales finalités.
[13:11.02] Et puis, il y a une finalité, quand je suis client, il y a une finalité de base.
[13:13.56] En tant que client, il faut qu'on vous connaisse.
[13:17.06] Mon client, c'est qu'à voir ici, je suis obligé de connaître le client.
[13:20.08] On ne peut pas avoir un client de ne pas le connaître.
[13:24.81] Et un outil de marketing digital cible.
[13:27.53] Donc, on sait qu'on va garder Adobe Campaign,
[13:29.27] mais on aimerait bien mettre une CDP à côté.
[13:31.87] Je vous invite à aller regarder ce que c'est qu'une CDP.
[13:34.71] Un ERP unique, c'est Zuora.
[13:37.43] Mais on sait que les trois, ils vont durer pendant encore trois ou cinq ans.
[13:41.29] C'est-à-dire que les abonnements qui existent sur les produits tels qu'ils ont été décrits historiquement,
[13:45.37] on ne va pas résilier les clients pour leur dire
[13:47.81] « Tiens, tu vas changer d'offre et puis, du coup, tu vas te barrer. »
[13:50.49] Non.
[13:50.99] On va te garder au chaud et on se changera quand on te fait de l'upsell
[13:55.87] ou quand on réussit à te vendre quelque chose de sympa.
[13:58.95] Mais en gros, on ne va pas tuer les anciens ERP.
[14:02.59] Pas tout de suite.
[14:03.55] À terme, oui.
[14:04.13] Mais on va d'abord basculer sur de nouvelles offres.
[14:09.88] Un seul socle datalake, mais on construit sur l'existant, c'est de l'AWS. [reconstruit, cf. note]
[14:15.22] Et en termes de technologie d'intégration, on aura trois outils.
[14:18.86] Talend, comme ETL.
[14:21.47] Kafka, pour tout ce qui est asynchrone et événementiel.
[14:24.87] Et Apigee, pour tout ce qui est API management, interne ou externe.
[14:29.21] C'est clair ?
[14:31.06] Ça, c'est les données pour la cible.
[14:36.11] En termes de développement spécifique, on a droit à tout ce qu'on veut.
[14:40.43] Vous pouvez faire l'hypothèse d'une stack homogène si ça vous va.
[14:43.73] Vous prenez ce que vous avez pris pour le TP si ça vous va.
[14:46.09] En gros, base de données classique.
[14:48.81] Serveur d'application classique et front classique.
[14:57.43] en SPA, PWA [?], enfin bref tout ce qui est moderne que vous avez fait.
[15:01.45] Donc, développement spécifique, pouvez vous dire, c'est une stack qui ressemble à ce que vous avez.
[15:14.43] Le programme, c'est pas une transformation, c'est plein de projets, ce que je viens de vous dire.
[15:18.15] Donc, c'est organisé comme un programme qui est la coordination de grands streams qui eux-mêmes ont des projets.
[15:24.06] Donc, le programme refond du commerce, c'est un programme sur 3-4 ans qui a plusieurs streams.
[15:30.68] Un stream marketing digital.
[15:32.00] L'objectif du marketing digital, c'est qu'on veut plus vendre en digital et augmenter l'expérience client digitale.
[15:39.34] On a un stream CRM et CPQ, c'est vendre et servir les clients.
[15:45.38] On a un stream référentiel client qui est, je veux à la fois prospecter, bien gérer ma base client, avoir de la donnée qualité,
[15:52.28] être capable de démarcher, contacter mes clients [inaudible].
[15:55.44] C'est la base de ce qu'on veut être capable de faire dans un référentiel client.
[15:59.92] Donc, il y a le remplacement du référentiel client.
[16:04.16] Aider à mettre en place la CDP parce qu'il y aura des liens à faire avec.
[16:09.44] Et définir quelle sera la cible pour faire la prospection.
[16:14.87] Il y a un stream ERP pour mettre en place le nouvel ERP.
[16:20.97] Et qui gère aussi la connaissance du legacy, des offres et des produits historiques.
[16:26.30] Et un stream Data Platform qui, lui, n'est pas propriétaire.
[16:29.20] Il est commun avec d'autres et il n'est pas porté par le programme commerce.
[16:33.86] Mais le programme commerce a le droit de consommer dedans.
[16:35.54] Donc, de faire ingérer des données ou de faire des data products spécifiques pour les besoins de ce programme commerce.
[16:45.96] A peu près clair ?
[16:46.82] Je vous envoie ces slides.
[16:47.82] Ce n'est pas la peine de les prendre en photo.
[16:48.98] Je vous les envoie après.
[16:52.97] On y est presque ?
[16:54.80] Donc là, en fait, on est mis sur une consommation avec l'existant qui a été donné.
[16:58.08] Oui.
[16:58.38] Avec la cible aussi...
[16:59.86] Dans les grandes lignes.
[17:00.66] L'écrit.
[17:01.06] Oui.
[17:01.92] Et là, c'est tous les projets et les chantiers qui mènent à ça.
[17:05.74] Oui.
[17:05.86] Et du coup, nous, notre but, ça va être...
[17:08.08] On va voir.
[17:15.92] Donc, votre mission, il y a un RFP qui a été envoyé par le client.
[17:21.32] Vous êtes Accenture.
[17:22.56] Vous êtes Capgemini.
[17:23.52] Vous êtes un grand intégrateur.
[17:25.06] Et vos teams, que sais-je.
[17:27.70] Bref.
[17:28.40] La boîte de votre grande ESN de référence, un grand intégrateur talentueux.
[17:33.80] Et on attend de vous de donner la vision de la cible et de comment on y va.
[17:39.38] C'est-à-dire comment on fait pour le construire.
[17:42.55] Je vous fais la partie mise en œuvre des briques progicielles.
[17:46.73] ERP, comment dirais-je, Salesforce.
[17:50.55] Je ne vous demande pas de l'étudier.
[17:52.21] C'est-à-dire considérer que oui, il y a un bloc, mettre en place un Salesforce
[17:57.43] sur trois entités, à compter que c'est 12 à 18 mois.
[18:00.39] Mais qui est simplement le setup de la boîte CRM.
[18:04.75] Ce n'est pas son intégration.
[18:06.63] De la même manière, pour le ERP, faire le socle du core-système, machin,
[18:11.71] on peut considérer que c'est 18 mois.
[18:13.27] Et son déploiement sur trois entreprises, minimum quatre ans.
[18:17.46] D'accord ?
[18:19.69] Donc, vous, ce que vous devez faire en tant qu'intégrateur,
[18:22.57] vous êtes maintenant l'appel d'offres.
[18:24.35] Donc, ce qu'on vous demande, je vous ferai grâce du chiffrage.
[18:30.56] C'est pas accessible.
[18:33.18] Ça m'intéresse que vous me disiez, pour vous, un programme comme ça,
[18:36.00] ça coûte à peu près combien ?
[18:38.15] C'est marrant de faire l'exercice, de se dire combien ça coûte.
[18:41.65] Et je vous dirai, si vous êtes dans les ordres de grandeur,
[18:43.77] ou si vous ne l'êtes pas.
[18:44.53] Sachant que ce programme-là n'a fait qu'un tiers de ce que j'écris là.
[18:48.95] Et c'était déjà pas mal.
[18:54.00] Sachant que l'entreprise, elle fait 2 milliards d'euros de chiffre d'affaires.
[19:00.38] Juste pour donner un ordre de grandeur.
[19:04.39] C'est une grosse ETI [?].
[19:06.73] Non, c'est 1 milliard, pas 2 milliards.
[19:10.72] Et au niveau global européen, pas sur le périmètre.
[19:14.14] Il fait 500 millions.
[19:18.43] Donc, 1, vous devez donner une vision de l'architecture cible.
[19:22.35] Et alors, quand je dis «architecture cible »,
[19:24.03] on vous donne à peu près toutes les briques.
[19:25.43] Il en manque.
[19:26.27] Il y en a qui ne sont pas matérialisées.
[19:29.48] Et il faut que vous disiez ce que font chacune de ces briques
[19:32.06] et les flux qui relient ces briques.
[19:36.02] En gros, l'aspect, comme pour votre TP,
[19:38.32] de « c'est quoi les principaux flux qu'il y a entre ces briques ? »
[19:43.54] Pas hyper précis, mais du même type de travail
[19:46.94] que ce que vous avez fait quand vous avez fait votre cartographie initiale de flux.
[19:49.82] Comme peut faire un intégrateur en avant-vente, en fait.
[19:52.96] Donc, il faut que ça ne soit pas simplement un trait.
[19:55.18] C'est un trait avec les données qu'on va véhiculer sur les traits
[19:57.48] et le type de techno qu'on va utiliser pour les mettre en œuvre.
[20:00.58] Donc là, moi, je vous demande la solution d'intégration
[20:02.78] que vous allez mettre en œuvre.
[20:04.24] Donc, la partie de « comment je fais le flux ? »
[20:06.98] C'est à vous de le dire.
[20:08.18] Avec quelle technologie et quels outils ?
[20:13.26] Éventuellement, en réutilisant quoi de l'existant ?
[20:16.76] Donc, ça, c'est la partie « vision d'architecture cible ».
[20:18.98] Deuxième point, c'est comment on fait pour être capable de bouger les projets
[20:25.76] sans qu'ils soient tous dans une dépendance linéaire les uns derrière les autres.
[20:30.36] Donc, c'est quoi les moyens qu'il y a de dire « j'ai plusieurs streams qui vont délivrer. »
[20:36.08] Et s'il y en a un qui est un peu en avance, un peu en retard, ce n'est pas très grave parce que j'ai des zones tampons
[20:40.22] pour pouvoir être capable de fonctionner dans des modes hybrides intermédiaires.
[20:44.26] Du coup, on part du fait qu'il y a déjà une entreprise qui est en fonctionnement avec son ancien SI.
[20:49.54] Absolument.
[20:49.86] Et on doit faire des étapes.
[20:52.22] Et ce dernier point, on va faire le dessin animé qui va entre l'existant dont je vous ai fait un schéma simplifié,
[20:58.20] mais que vous allez préciser, parce que vous avez été obligé de le préciser,
[21:02.04] et le schéma cible avec les étapes intermédiaires.
[21:05.06] Avec probablement du « dual run » du coup.
[21:07.53] Alors, ce n'est pas « dual run », c'est « run ».
[21:12.00] Pour le switch, au moment, il va y avoir des briques de l'ancienne…
[21:15.16] Oui, mais ce n'est pas « dual run » au sens…
[21:17.74] Parce que c'est une expression qui est quelquefois utilisée quand on construit un système cible,
[21:22.76] on le fait marcher à côté du système en source, en doublon pur, à côté.
[21:28.72] Ça, c'est du « double run » ou « dual run ».
[21:30.98] Ce n'est pas ça.
[21:32.06] Là, on fait bien effectivement un nouveau système qui marche à côté de l'ancien,
[21:35.60] mais l'ancien marche toujours, et le nouveau marche sur un périmètre que l'ancien ne traite pas,
[21:39.62] ou ne traite plus.
[21:41.18] Donc c'est des vases communiquants.
[21:43.32] Ce n'est pas « on fait la même chose en parallèle ».
[21:46.38] Ça peut être dans des phases de recettes,
[21:47.90] et à certaines phases projet, on peut faire du « double run »,
[21:50.10] mais ce n'est pas durablement « on fait la même chose en double et à la fin on tourne la clé ».
[21:53.40] Ce n'est pas ça.
[21:54.68] C'est plutôt des étapes où on remplace une roue, on remplace un moteur,
[22:00.74] on remplace ces différentes briques pour passer de l'état source à l'état cible.
[22:04.64] Et vous devez expliquer comment on fait.
[22:08.01] Est-ce qu'on explique aussi vraiment comment on fait ce switch-là ?
[22:11.05] Parce qu'à mon avis, par exemple, pour éviter du downtime ?
[22:14.23] Non, ce n'est pas le switch technique.
[22:16.11] C'est le switch par état stable du SI.
[22:19.41] C'est-à-dire que ça ne couvre pas le temps de migration d'une étape à une autre.
[22:25.48] On suppose que c'est des trucs à temps zéro.
[22:28.32] C'est-à-dire qu'on met les nouvelles pièces et tchoup !
[22:31.36] Généralement, c'est fait sur des week-ends ou des choses comme ça.
[22:33.72] C'est souvent trop compliqué pour faire un switch très smooth sur downtime, etc.
[22:40.62] Ça range souvent pour prendre des fenêtres en B2B, c'est assez facile.
[22:44.26] Enfin, on travaille rarement le samedi et le dimanche.
[22:48.85] C'est des choses où on peut faire, on fait les switches le week-end.
[22:51.87] Mais ça ne vous est pas demandé de travailler là-dessus.
[22:55.47] Vous faites juste des photos intermédiaires,
[22:57.45] pour dire que j'aurais trois, quatre états stables entre ma source et ma destination
[23:03.33] et éventuellement avec des trajectoires différentes.
[23:05.09] Mais tu as dit qu'on ne se travaille pas souvent le week-end,
[23:07.13] mais sur des formes du e-commerce où il y a en permanence du flux ?
[23:12.09] Pas le samedi, oui.
[23:15.55] La BNP ne va pas acheter des services.
[23:17.85] Non, mais les datas sont souvent utilisées le week-end, je suppose.
[23:20.99] Oui, on accepte des downtime, c'est pas grave.
[23:26.27] 95% des ventes en B2B, c'est hors week-end.
[23:29.91] Donc à un moment donné, il y a une maintenance annoncée.
[23:32.27] Désolé messieurs les clients, vous ne pourrez pas acheter ce week-end,
[23:35.29] acheter avant ou acheter après.
[23:36.91] C'est bon.
[23:40.50] C'est pas comme du B2C où le week-end, oui, mais en B2B, non,
[23:45.50] les entreprises ne travaillent pas.
[23:47.10] On a, mais c'est rare qu'elles fassent des achats.
[23:50.70] En B2C, ce serait beaucoup plus compliqué, [inaudible] ?
[23:53.00] C'est plus compliqué.
[23:54.08] En B2C, c'est plus compliqué.
[23:56.49] Mais de la même manière, on s'arrange.
[23:58.55] Il y a des méthodes, on éteint pas tout, on peut éteindre des ERP, pas le front.
[24:02.51] C'est pour ça que c'est intéressant d'avoir un système découplé, en fait.
[24:05.27] Parce qu'on peut remplacer les roues pendant que l'avion plane.
[24:08.17] Vous voyez ?
[24:10.62] Est-ce que c'est à peu près clair ?
[24:12.30] A peu près.
[24:13.14] Le sujet.
[24:14.20] Je vous envoie les slides pour que vous puissiez les travailler en groupe.
[24:18.16] Je pense que des groupes de 5-6 personnes, c'est la bonne taille, pas 12.
[24:25.31] Et donc, vous constituez les groupes, vous essayez de les garder stables entre les deux cours.
[24:29.53] Et l'objectif, c'est de faire, encore une fois, l'existant affiné, la cible, et idéalement, un ou deux états intermédiaires.
[24:41.85] Claire ?
[24:43.80] Et du coup, vous avez dit qu'on doit rendre aussi un planning ou un truc comme ça ?
[24:47.98] Non.
[24:48.70] Enfin, ça n'est qu'à travers les étapes intermédiaires que vous matérialisez.
[24:52.50] L'architecture.
[24:53.20] Oui.
[24:53.68] D'accord.
[24:54.04] On ne fait que l'architecture.
[24:55.96] On ne fait pas un plan projet, machin...
[24:59.83] Est-ce que ça peut être bien de faire un mini-plan projet pour se rendre compte de problèmes ?
[25:05.07] Non mais, pour vous, oui.
[25:06.45] Mais ce n'est pas un livrable de monde.
[25:07.71] Vous réfléchissez à l'ordre dans lequel on fait les choses.
[25:10.87] Les projets qu'il faut faire pour le faire, oui.
[25:12.89] Mais on n'a pas le temps, dans le cadre de ce petit exercice,
[25:15.59] de faire plus que trois photos instantanées intermédiaires entre le début et la fin, quoi.
[25:21.41] Plus.
[25:21.67] Dont la fin.
[25:23.73] Est-ce que c'est bon ?
[25:25.41] Les livrable, c'est simplement des schémas...
[25:28.39] Quatre slides.
[25:31.11] Oui.
[25:31.97] Oui.
[25:33.57] Et idéalement, en dessin animé, c'est-à-dire que prenez un fond de carte commun.
[25:37.59] Comme ça, quand on fait next, next, next, on voit les trucs qui apparaissent et qui sont
[25:40.75] pareils.
[25:43.31] C'est clair ?
[25:45.21] Et donc, moi, ce qui m'intéresse, c'est les flux.
[25:48.45] Enfin, là où les applis, les flux et comment les flux sont implémentés.
[25:54.37] Donc là, moi, ça m'intéresse de dire, on utilise un API, on utilise un ETL, on fait
[25:59.43] une golden copy.
[26:00.87] Enfin, là, vous mettez la...
[26:02.51] Comment on fait l'implémentation ?
[26:04.21] On n'est pas vision fonctionnelle comme on a fait dans le TP.
[26:08.97] Parce que nous, on ne fait que des points à points directs.
[26:11.87] Sans techno d'intégration.
[26:13.13] Là, je vous demande d'utiliser ce que je vous ai évoqué.
[26:17.72] ETL, API Manager, Queue Management, Kafka, etc.
[26:21.18] Et vous avez les ingrédients limités pour faire ça.
[26:24.93] Est-ce qu'on doit partir jusqu'au niveau détail ?
[26:26.79] Par exemple, si tu parlais de messages.
[26:29.55] Par exemple, si on utilise entre Kafka et RabbitMQ, de bien faire la différence,
[26:33.93] de juste se dire, c'est des messages, on a compris.
[26:35.93] Il faut peut-être mettre une lambda entre les deux.
[26:39.72] Ça marche.
[26:40.46] Chaque fois qu'il y a une rupture de protocole, vous devez expliquer comment elle fonctionne.
[26:43.10] Vous êtes capable de suivre en fait.
[26:46.44] Il y a la petite chaîne de liaison qui explique chaque lien et pourquoi il est fait comme ça.
[26:54.48] C'est bon ?
[26:55.34] Je vous envoie le sujet pendant la pause.
[27:01.06] Je l'envoie aux urbanistes, ça vous va ?
[27:03.42] Et pour me rediffuser à la classe.
[27:06.03] Je fais l'extrait des présentations.
[27:08.57] Et donc, l'idée, c'est qu'il faut vraiment que les questions soient posées aujourd'hui.
[27:12.83] Pour qu'il y ait un premier travail qui commence aujourd'hui.
[27:17.10] Une première esquisse de cible.
[27:19.28] Dans le prochain cours, on prend les questions complémentaires et vous terminez la cible
[27:24.46] et vous faites les étapes intermédiaires.
[27:26.74] Ça vous va ?
[27:27.32] Oui.
[27:27.88] On laisse une heure et demie.
[27:29.42] Donc pas plus que 5-6 minutes de pause.
[27:33.15] 10 grand max.
[27:34.47] En 10 minutes, on rentre vraiment.
[27:37.03] C'est le présent !
[27:38.75] Ah !
[27:39.37] [inaudible]
[27:40.99] C'est parti !
