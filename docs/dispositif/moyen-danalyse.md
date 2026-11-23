# Moyen d'analyse

## Structurer et objectiver les récits

Les démarches de collecte ([matériel de recherche](materiel-de-recherche.md)) génèrent un matériau riche mais hétérogène : récits situés, traces graphiques, corpus discursifs, observations. Pour dépasser la simple juxtaposition de témoignages et analyser la structure profonde de ces récits de territoire, le recours à des instruments de traitement et de formalisation est nécessaire.

## Le panorama des outils d'analyse

Selon la nature des données recueillies, trois grandes familles d'outils dominent le champ :

- **Les Systèmes d'Information Géographique (SIG) et l'analyse spatiale.** Outils géomatiques (ex. QGIS, ArcGIS) permettant de superposer des couches de données géolocalisées et de calculer des distances, des densités ou des corrélations spatiales.
- **L'analyse textuelle et lexicométrique.** Traitement quantitatif de grands corpus de discours (presse, réseaux sociaux, entretiens, via des outils comme IRaMuTeQ ou Gargantext) pour cartographier les champs sémantiques et les cadrages argumentatifs.

## L'outil retenu : la Social Network Analysis

La recherche privilégie la **Social Network Analysis** comme instrument central d'objectivation :

- **Modélisation relationnelle.** La [SNA] permet de traduire les données qualitatives issues des enquêtes (participatives, sensibles et de controverses) en réseaux d'acteurs formalisés.
- **Analyse structurelle.** Grâce à ses métriques — centralité, densité, fragmentation en clusters, identification des acteurs « ponts » — elle révèle la topologie réelle des interactions, montrant qui porte quel récit et comment se structurent les coalitions autour de la thématique[^bixler].

## Une SNA élargie aux non-humains

Ce n'est pas une SNA classique « entre personnes ». Suivant la [symétrie généralisée](theorie-acteur-reseau.md), le réseau du territoire compte des documents, des instruments et des lieux parmi ses nœuds : un rapport, une carte, un dispositif de mesure y ont une centralité au même titre qu'un acteur humain. C'est ce qui distingue l'analyse produite d'une simple analyse de réseaux sociaux entre personnes, et ce qui justifie le choix de la SNA face au panorama : l'outil est retenu pour sa capacité à suivre les associations, pas seulement les personnes.

Deux usages découlent directement de ce choix :

- **Diagnostiquer la structure du réseau** : la forme du réseau est un diagnostic en soi — un réseau très centralisé autour d'un acteur unique est fragile ; un réseau fragmenté en clusters étanches signale des communautés qui ne se parlent pas ([présentation](presentation.md)).
- **Situer les acteurs** : centralité de degré, d'intermédiarité (*brokerage*), position périphérique ou charnière — chaque position raconte un rôle possible dans la controverse ([présentation](presentation.md)).

## Le substrat formel : le graphe de connaissances

L'instrument a un substrat : le graphe de connaissances, où le formalisme est porté par les [ontologies informatiques](ontologies/vue-densemble.md) — le CIDOC CRM et le module narratif, assemblés par le [pont ontologique](ontologies/bridge-ontologic.md), visualisés et manipulés dans Kumu. La règle « aucune arête du graphe n'est tacitement vraie » (toute assertion est un acte signé) fait de l'objetivation elle-même un acte traçable et critiquable ([théorie de l'acteur-réseau](theorie-acteur-reseau.md)).

## L'ancrage territorial : un fond, pas un moteur

Le SIG n'est pas rejeté ; il est réduit au rang d'ancrage. Les périmètres, lieux et géométries du territoire sont portés dans le graphe par [CRMgeo] et [GeoSPARQL] — périmètres du territoire d'étude (ex. un SCoT), volumes spatiotemporels des événements — mais l'outil d'analyse central reste la SNA. C'est un choix de positionnement argumenté : l'analyse porte sur les associations entre actants, l'ancrage spatial en garde la situabilité.

## Du diagnostic à l'action

La posture n'autorise pas une analyse contemplative : le diagnostic structurel débouche sur le *network weaving* — connecter des acteurs ou des clusters qui gagneraient à collaborer, faire circuler des inscriptions entre des mondes qui s'ignorent ([présentation](presentation.md)). L'analyse relie ainsi la collecte (elle en structure la matière) au socle théorique, qui en fonde la légitimité : le [socle épistémologique](socle-epistemologique.md).

[^bixler]: Bixler, R. P., Atshan, S., Banner, J. L., Tremaine, D. et Mace, R. E. (2019). « Assessing integrated sustainability research: use of social network analysis to evaluate scientific integration and transdisciplinarity in research networks ». *Current Opinion in Environmental Sustainability*, 39, p. 103-113.
