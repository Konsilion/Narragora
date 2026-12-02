---
title: Le pont et les ontologies
---

# Le pont et les ontologies

Cette page regroupe les **ontologies et standards** mobilisés par Narragora : le CIDOC CRM, ses extensions, et les standards annexes pour le territoire et le temps. Les deux modules locaux, NOnt et CRMgit, relèvent de l'[intégration locale](#integration-locale).

## Pont ontologique

<div class="grid cards" markdown>

-   [:material-graph-outline: **Pont ontologique** <span class="onto-version">v1</span>](../../../../../../TBox/narragora-ontologie.ttl){ .card-link download="" }

    ---

    Le fichier d'assemblage de Narragora (namespace `sna-onto-bridge`) importe le CIDOC CRM 7.1.3 et ses quatre extensions, le module NOnt, le module Git et OWL-Time avec des **versions épinglées**, et ancre explicitement chaque classe et propriété d'extension sur le CRM de base (zéro axiome d'intégration maison).

    :material-download: [Télécharger `narragora-ontologie.ttl`](../../../../../../TBox/narragora-ontologie.ttl){ target=_blank }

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

    Les points géolocalisés : le vocabulaire W3C pour les positions latitude/longitude, importé par CRMgeo aux côtés de GeoSPARQL.

</div>

## Graphe interactif du pont

Le [pont ontologique](#pont-ontologique) se lit aussi en graphe. L'application ci-dessous, générée depuis le fichier d'assemblage, aligne des ontologies au choix de part et d'autre du CIDOC CRM central, le sélecteur « trois ontologies » ajoute ou retire la colonne de droite, la légende masque ou affiche chaque type de liens, et un clic sur une classe ou sur un trait isole un alignement avec son intitulé officiel.

<div class="graph-frame">
<iframe src="../../../assets/apps/ttl_to_graph_html/graphe.html" title="Graphe interactif du pont Narragora, ontologies alignées sur CIDOC CRM" loading="lazy"></iframe>
</div>

L'application embarque les données du pont au moment de sa génération, elle ne relit pas le fichier `.ttl` : si le pont évolue (version d'un import, ancrage ajouté, alignement retiré), le graphe se régénère par le profil Narragora, depuis la racine du dépôt, par la commande `python3 "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/tools/ttl_to_graph_multi.py" TBox/narragora-ontologie.ttl -o "Bases de connaissance/Documentation/docs/assets/apps/ttl_to_graph_html/graphe.html"` (le catalog `TBox/catalog-v001.xml`, à côté du pont, résout les imports).

!!! note "Pour aller plus loin"

    [Ontologies informatiques](../../dispositif/ontologies/bridge-ontologic.md#une-ontologie-cest-quoi) : rôle de chaque ontologie dans Narragora et les requêtes qui les traversent.

## Intégration locale

Deux modules du socle ont été travaillés localement. Chacun a sa fiche dédiée.

- **[NOnt](integration-locale/nont.md).** La Narrative Ontology reprise par Narragora, son ancrage sur le CIDOC CRM et le rapport de sa fusion dans le pont.
- **[CRMgit](integration-locale/crmgit.md).** Le vocabulaire du protocole d'enquête, aligné sur le CIDOC CRM de base.
