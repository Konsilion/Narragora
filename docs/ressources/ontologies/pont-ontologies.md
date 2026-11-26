---
title: Ontologies mobilisées
---

# Ontologies mobilisées

Cette page regroupe les **ontologies et standards** mobilisés par Narragora : le CIDOC CRM, ses extensions, la Narrative Ontology, le module Git du protocole d'enquête, et les standards annexes pour le territoire et le temps.

## Pont ontologique

<div class="grid cards" markdown>

-   [:material-graph-outline: **Pont ontologique** <span class="onto-version">v1</span>](../../assets/narragora-ontologie/narragora-ontologie.ttl){ .card-link download="" }

    ---

    Le fichier d'assemblage de Narragora (namespace `sna-onto-bridge`) importe le CIDOC CRM 7.1.3 et ses quatre extensions, le module NOnt, le module Git et OWL-Time avec des **versions épinglées**, et ancre explicitement chaque classe et propriété d'extension sur le CRM de base (zéro axiome d'intégration maison).

    :material-download: [Télécharger `narragora-ontologie.ttl`](../../assets/narragora-ontologie/narragora-ontologie.ttl){ target=_blank }

    *Dernière version publiée : **v1** · compatible CIDOC CRM 7.1.3.*

</div>

## CIDOC CRM & Extensions

### CIDOC CRM - ISO 21127

<div class="grid cards" markdown>

-   [:material-graph-outline: **CIDOC CRM** <span class="onto-version">7.1.3</span>](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html){ .card-link target=_blank }

    ---

    Le modèle conceptuel de référence du patrimoine culturel, norme ISO 21127. L'événement (E5) y est le pivot du graphe, l'attribution (E13) l'acte neutre qui enregistre chaque affirmation. Toutes les extensions ci-dessous s'ancrent sur lui, de même que le module Git.

</div>

### Extensions

<div class="grid cards" markdown>

-   [:material-graph-outline: **CRMsci** <span class="onto-version">3.2</span>](https://cidoc-crm.org/extensions/crmsci/html/CRMsci_v3.2.html){ .card-link target=_blank }

    ---

    L'observation scientifique : mesures, inférences et tout ce qui s'observe du monde, saisi comme des actes datés portant sur des entités identifiables. Les mesures du territoire (crues, températures, débits).

-   [:material-graph-outline: **CRMinf** <span class="onto-version">1.2.1</span>](https://cidoc-crm.org/extensions/crminf/html/CRMinf_v1.2.1.html){ .card-link target=_blank }

    ---

    L'argumentation : qui croit quoi, à partir de quelle preuve, sur quel énoncé. Croyances (I2), adoption de croyance (I7) et chaîne de l'argumentation.

-   [:material-graph-outline: **CRMgeo** <span class="onto-version">2.0.1</span>](https://cidoc-crm.org/extensions/crmgeo/html/CRMgeo_v2.0.1.html){ .card-link target=_blank }

    ---

    La spatiotemporalité : volumes temporels, lieux déclaratifs et projections. Importe lui-même GeoSPARQL et WGS84 pour les géométries.

-   [:material-graph-outline: **CRMdig** <span class="onto-version">5.0</span>](https://cidoc-crm.org/extensions/crmdig/html/CRMdig_v5.0.html){ .card-link target=_blank }

    ---

    Les objets et processus numériques : fichiers importés, exécutions logicielles, dérivations formelles et annotations. La traçabilité numérique de Narragora.

</div>

#### La narratologie

<div class="grid cards" markdown>

-   [:material-graph-outline: **Narrative Ontology** <span class="onto-version">2016</span>](https://konsilion.github.io/narrative-ontology/narrative-ontology.ttl){ .card-link target=_blank }

    ---

    Les récits sur le socle du CIDOC CRM : comparaison entre fabula et ordre du discours par des propositions ancrées dans des fragments de source. Formalisation publiée par Narragora (fichier `.ttl`).

</div>

!!! abstract "Le travail local sur la Narrative Ontology"

    La Narrative Ontology vient d'un papier académique, Bartalesi, Meghini & Metilli (2016), *Steps Towards a Formal Ontology of Narratives Based on Narratology*, CMN 2016[^ref-nont]. La formalisation publiée a vieilli, avec des ancres sur un miroir CRM non officiel (Erlangen) et un ancrage textuel unique. Narragora l'a reprise au minimum, sans rien inventer : ancrage sur le CIDOC CRM 7.1.3 officiel importé, généralisation des fragments à tous les médias, et publication du fichier `.ttl` remis au format des autres ontologies.

    Ontologie initiale : [dlnarratives.eu/ontology.html](https://dlnarratives.eu/ontology.html)[^ref-nont-doc]

#### Le protocole d'enquête

<div class="grid cards" markdown>

-   [:material-graph-outline: **Module Git** <span class="onto-version">v2</span>](../../assets/narragora-ontologie/1%20-%20Imports%20locaux/git-crm.ttl){ .card-link download="" }

    ---

    Le protocole d'enquête de Narragora vit dans des dépôts Git : une saisie est un commit, une vague une branche, un territoire-thématique un fork. Le module en donne le vocabulaire, aligné sur le CRM de base. Le dépôt lui-même relève de CRMdig (D1), aucune classe dédiée.

</div>

!!! abstract "Le travail local sur le module Git"

    Le module est une construction propre de Narragora, pas une reprise d'un modèle publié. Il fournit quatre classes d'actes du protocole, commit, branch, merge et fork, ancrées sur le CRM de base par des propriétés officielles (P14, P4, P9, P134). Le parallèle avec les vagues d'enquête vit dans les commentaires de déclaration des classes. L'alignement ne mobilise aucun vocabulaire maison autre que les classes elles-mêmes.

## Les standards annexes

<div class="grid cards" markdown>

-   [:material-graph-outline: **GeoSPARQL** <span class="onto-version">1.1</span>](https://ogc.org/standard/geosparql/){ .card-link target=_blank }

    ---

    L'ancrage territorial du graphe : la norme de l'Open Geospatial Consortium pour les données géospatiales liées. Périmètres et géométries explicites pour les questions territoriales.

-   [:material-graph-outline: **OWL-Time** <span class="onto-version">2026</span>](https://www.w3.org/TR/owl-time/){ .card-link target=_blank }

    ---

    La temporalité du graphe : la recommandation du W3C pour décrire instants et intervalles temporels, et raisonner sur le temps (relations d'Allen).

-   [:material-graph-outline: **WGS84 pos** <span class="onto-version">1.22</span>](https://www.w3.org/2003/01/geo/wgs84_pos){ .card-link target=_blank }

    ---

    Les points géolocalisés : le vocabulaire W3C pour les positions latitude/longitude, importé par CRMgeo au côté de GeoSPARQL.

</div>

## Graphe interactif du pont

Le [pont ontologique](#pont-ontologique) se lit aussi en graphe. L'application ci-dessous, générée depuis le fichier d'assemblage, aligne des ontologies au choix de part et d'autre du CIDOC CRM central, le sélecteur « trois ontologies » ajoute ou retire la colonne de droite, la légende masque ou affiche chaque type de liens, et un clic sur une classe ou sur un trait isole un alignement avec son intitulé officiel.

<div class="graph-frame">
<iframe src="../../assets/apps/ttl_to_graph_html/graphe.html" title="Graphe interactif du pont Narragora, ontologies alignées sur CIDOC CRM" loading="lazy"></iframe>
</div>

!!! note "Pour aller plus loin"

    [Ontologies informatiques](../../dispositif/ontologies/bridge-ontologic.md#une-ontologie-cest-quoi) : rôle de chaque ontologie dans Narragora et les requêtes qui les traversent.

[^ref-nont]: Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. OASIcs, 7th Workshop on Computational Models of Narrative (CMN 2016). [DOI: 10.4230/OASIcs.CMN.2016.4](https://doi.org/10.4230/OASIcs.CMN.2016.4)

[^ref-nont-doc]: Documentation du modèle NOnt par ses auteurs : [dlnarratives.eu/ontology.html](https://dlnarratives.eu/ontology.html)
