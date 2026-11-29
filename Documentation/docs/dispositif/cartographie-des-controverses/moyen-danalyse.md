# Moyen d'analyse


!!! success "Structurer et objectiver les récits par leur "mise en science""
    La posture d'enquête n'autorise pas une analyse contemplative des récits, il est nécessaire de poser un diagnostic structurel pour servir le *network weaving*. C'est par celà qu'il est possible de connecter des acteurs ou des clusters qui gagneraient à collaborer. 

Les démarches de collecte aboutissent à un [matériel de recherche](materiel-de-recherche.md) riche mais hétérogène : récits situés, traces graphiques, corpus de presse régionale, observations, rapports, etc. 

En juxtaposant les récits de territoire, il est possible d'analyser la structure de ces derniers par leur mise en réseau. Le recours à des instruments i) de formalisation et ii) de traitement du [matériel de recherche](materiel-de-recherche.md) est nécessaire. 

Narragora proposes de :

1. structurer les récits en les formalisant autour d'un pont ontologique (`narragora-ontologie.ttl`)
2. déduire de la connaissance par le réseau des récits (`individus.ttl`)
3. enregistrer l'enquête comme objet introspectif d'elle-même (`commits.ttl` ; le pont `narragora-ontologie.ttl` importe le module Git `git-crm.ttl`)
4. stocker le registre des récits et gérer les enquêtes (`repertoire Git & Fork`) 

> Et finalement en **analysant** les récits au travers de l'objet conceptuel qu'est le **graphe de connaissance**, il est possible d'en déduire des types d'arènes et d'en designer de nouvelles.

## Moyen d'analyse retenu pour Narragora : La SNA

??? example "Un *bref* panorama d'autres outils d'analyse"
    - **Les Systèmes d'Information Géographique (SIG) et l'analyse spatiale.** Outils géomatiques (ex. QGIS, ArcGIS) permettant de superposer des couches de données géolocalisées et de calculer des distances, des densités ou des corrélations spatiales.
    - **L'analyse textuelle et lexicométrique.** Traitement quantitatif de grands corpus de discours (presse, réseaux sociaux, entretiens, via des outils comme IRaMuTeQ ou Gargantext) pour cartographier les champs sémantiques et les cadrages argumentatifs.

Narragora à privilégier la **Social Network Analysis** comme méthode d'objectivation des récits selon les critères suivants :

- **Modélisation relationnelle** : la [SNA] permet de traduire les données qualitatives issues d'enquêtes, participatives, sensibles et controversées en réseaux d'acteurs formalisés.
> **Narragora fournit le réseau**.

- **Analyse structurelle** : les métriques de la [SNA] indiquent une topologie d'interactions revelant "Qui porte quel récit ?", ou encore "Comment se négocie les coalitions autour des récits ?" [^bixler] (centralité, densité, fragmentation en clusters, identification d'acteurs « relais », etc.).
> **Narragora utilise [Kumu.io](https://kumu.io) pour étudier le réseau avec la SNA**

??? info "Rôle des Acteurs relais"
    Les acteurs-relais (passeurs de frontières, courtiers en connaissances, epistemediator) font le lien entre les communautés épistémiques et facilitent la résolution de conflits au sein d'organisations frontières (Norström et al., 2020 ; Grainger et al., 2021 ; Bixler et al., 2019 ; Djenontin et Meadow, 2018)

### Une SNA élargie aux non-humains

Suivant le concept de [symétrie généralisée](../socle-epistemologique/theorie-acteur-reseau.md) (portée par l'ANT), le réseau du territoire compte des documents, des instruments et des lieux parmi ses nœuds. Ainsi, un rapport, une carte, un dispositif de mesure y ont une centralité au même titre qu'un acteur humain. On parle d'actants. C'est ce qui distingue l'analyse produite d'une analyse de réseaux sociaux centrée sur les personnes, et qui appui le choix pour utiliser la SNA. 

> La SNA est retenue pour sa capacité à suivre les associations entre les actants, pas "uniquement" les acteurs.

Deux usages de la SNA pour en déduire des `choses` :

- **Situer les actants dans le réseau** : centralité de degré, d'intermédiarité (*brokerage*), position périphérique ou charnière. Chaque position raconte un rôle possible dans la controverse ([présentation](../presentation.md)).
- **Diagnostiquer la structure du réseau** : la forme du réseau est un diagnostic en soi. Par exemple, un réseau très centralisé autour d'un actant unique est fragile, alors qu'un réseau fragmenté en clusters étanches signale des communautés qui ne se parlent pas ([présentation](../presentation.md)).
- **Identifier les arènes participatives** : Quels événements occupent une position centrale (degré d'intermédiarité) et avec une forte diversité d'acteur (degré de participation) ?

### Une SNA ancrée dans le territoire

Les Système d'Information Géographique (SIG) sont utilisés dans Narragora au rang d'ancrage territorial des récits. Les périmètres, lieux et géométries du territoire sont portés dans le graphe par les ontologies [CRMgeo] et [GeoSPARQL]. Le périmètres du territoire d'étude (ex. un SCoT), peut être vu comme le volume spatiotemporel des événements associés à l'enquête. 

Si pour étudier les associations entre actants l'outil d'analyse reste la SNA, l'ancrage spatial peut être utilisé pour faire atterrir les récits dans le territoire, géographiquement et temporelement.

## Moyen de coopération retenu par Narragora : le graphe de connaissances & Git

Narragora a pour substrat le **graphe de connaissances**, où le formalisme des récits est porté par les [ontologies informatiques](../ontologies/bridge-ontologic.md#une-ontologie-cest-quoi) qui sont assemblées par le [pont ontologique](../ontologies/bridge-ontologic.md). Les données sont visualisées et manipulées dans le logiciel Kumu. Le **graphe de connaissance** est additif jamais il ne vient modifier ou supprimer les déclarations passées.

La règle « aucune arête du graphe n'est tacitement vraie » (toute assertion est un acte signé) fait de l'objetivation elle-même un acte traçable et critiquable ([théorie de l'acteur-réseau](../socle-epistemologique/theorie-acteur-reseau.md)).

Dans la suite de la documentation il est présenté plus en détail l'ensembles des informations relatives à la [logique logicielle](../logique-systeme/logique-systeme.md).

??? warning "Détruire de la connaissance"
    Il peut arriver que des enqueteurs soit en désaccord avec l'ontologie même de Narragora ou bien avec l'héritage des enquêtes passées (`individus.ttl`). Ainsi afin de séparer la gestion de la destruction de connaissance, un fork du `repertoire Git` doit être effectué.

---

> L'analyse légitime ainsi le materiaux de recherche par son association à un [socle épistémologique](../socle-epistemologique/socle-epistemologique.md).



[^bixler]: Bixler, R. P., Atshan, S., Banner, J. L., Tremaine, D. et Mace, R. E. (2019). « Assessing integrated sustainability research: use of social network analysis to evaluate scientific integration and transdisciplinarity in research networks ». *Current Opinion in Environmental Sustainability*, 39, p. 103-113.
