# Ontologies informatiques : vue d'ensemble

Le dispositif construit une **base de connaissance commune** : un graphe où chaque affirmation est sourcée, située dans un récit et critiquable. Pour qu'un tel graphe s'écrive et se lise de la même façon par tous (participants, agents IA, outils tiers), ni le vocabulaire ni les règles du jeu ne peuvent être laissés à l'appréciation de chacun. C'est ce que fixent les **ontologies formelles**.

Cette série de pages décrit le socle du dispositif : ce qu'est une ontologie formelle, le CIDOC CRM et ses extensions ([CRMsci, CRMinf, CRMgeo, CRMdig](cidoc-crm.md)), le [module narratif](nont-narrative.md) NOnt, les [standards externes](autres-ontologies.md) (OWL-Time, GeoSPARQL, WGS84), et le [pont](bridge-ontologic.md) qui les assemble. Le dispositif n'invente pas son format : il importe des modèles publiés, dans leurs versions officielles épinglées, et les relie sans ajouter d'axiome d'intégration maison.

!!! abstract "L'essentiel"

    1. Le **CIDOC CRM** (ISO 21127:2023, implémentation RDFS 7.1.3) fournit le socle : l'événement **E5** comme pivot, et l'attribution **E13**, neutre quant à la validité de ce qu'elle enregistre. Les positions contradictoires des acteurs s'y saisissent sans que le modèle arbitre.
    2. Quatre extensions officielles ancrent leurs vocabulaires sur ce socle : **CRMsci** (observation scientifique), **CRMinf** (argumentation et croyances), **CRMgeo** (spatiotemporalité), **CRMdig** (objets et processus numériques). Elles importent elles-mêmes les standards externes qu'elles mobilisent (GeoSPARQL, WGS84 pour CRMgeo) ; OWL-Time est importé par le pont, le module narratif s'y référant sans l'importer.
    3. Le **module narratif** (NOnt, dlnarratives.eu) formalise le récit sur le CRM : `Event ≡ E5_Event` et `Entity ≡ E1_CRM_Entity`, chaîne causale et ordre du discours, propositions réifiées ancrées dans des fragments.
    4. Le **pont** (`ontologie.ttl`) importe l'ensemble, épingle chaque version, et récapitule les liens d'ancrage déjà déclarés par les spécifications. Cohérence vérifiée par raisonneur, interrogation en SPARQL, et l'humain reste dans la boucle : les agents IA proposent, l'enquêteur relit, corrige et valide, ou manipule directement le graphe dans Kumu.

## Une ontologie, c'est quoi ?

Une **ontologie formelle** est un modèle conceptuel **partagé** d'un domaine de connaissance. Elle tient en trois ingrédients :

- des **classes**, qui nomment les types de choses du domaine (un récit, un événement, un acteur, un lieu) ;
- des **propriétés**, qui typent les relations entre ces choses (tel événement fait partie de tel récit) ;
- des **axiomes**, c'est-à-dire les contraintes que la machine peut vérifier ou dériver (tout `nar:Event` est un `E5_Event`).

La formalisation tient dans les **IRI** (*Internationalized Resource Identifier*) : des adresses uniques identifiant chaque élément, comme une URL identifie une page web. C'est ce qui rend le modèle **interopérable** : deux personnes, deux bases, deux outils qui citent le même IRI parlent rigoureusement de la même chose, aujourd'hui comme dans dix ans. Décrit dans un langage normalisé, le modèle devient requêtable en SPARQL et vérifiable par un raisonneur.

!!! info "Deux symboles suffisent pour lire ces pages"

    - `A ⊑ B` : tout A est un B (A est une sous-classe de B). L'inférence ne remonte jamais la chaîne : affirmer un A donne un B, jamais l'inverse.
    - `A ≡ B` : A et B couvrent exactement les mêmes individus ; c'est une seule et même chose sous deux noms.

Le dispositif mobilise neuf modèles, tous publiés et entretenus (le CIDOC CRM, ses quatre extensions, le module narratif, et trois standards externes importés par eux) :

| Modèle | Version chargée | Rôle dans le dispositif |
|---|---|---|
| [CIDOC CRM](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html){ target=_blank } | 7.1.3 (RDFS, février 2024) | socle : événement, attribution neutre, vocabulaire patrimonial |
| [CRMsci](https://cidoc-crm.org/extensions/crmsci/html/CRMsci_v3.2.html){ target=_blank } | 3.2 (mai 2026) | observation scientifique, mesure, inférence |
| [CRMinf](https://cidoc-crm.org/extensions/crminf/html/CRMinf_v1.2.1.html){ target=_blank } | 1.2.1 (avril 2026) | argumentation, croyances, preuves |
| [CRMgeo](https://cidoc-crm.org/extensions/crmgeo/html/CRMgeo_v2.0.1.html){ target=_blank } | 2.0.1 (mai 2026) | volumes spatiotemporels, lieux déclaratifs, projections |
| [CRMdig](https://cidoc-crm.org/extensions/crmdig/html/CRMdig_v5.0.html){ target=_blank } | 5.0 (octobre 2025) | objets numériques, dérivation formelle, transfert de données |
| [Module narratif NOnt](https://konsilion.github.io/narrative-ontology/narrative-ontology.ttl){ target=_blank } | module local (CRM 7.1.x) | récits, fabula, propositions, fragments |
| [OWL-Time](https://www.w3.org/TR/owl-time/){ target=_blank } | W3C, copie locale 2026 | instants temporels, relations d'Allen |
| [GeoSPARQL](https://ogc.org/standard/geosparql/){ target=_blank } | 1.1 (OGC) | géométries, entités spatiales |
| [WGS84 pos](https://www.w3.org/2003/01/geo/wgs84_pos){ target=_blank } | 1.22 (W3C) | points géolocalisés |

Les pages qui suivent détaillent chaque modèle, chacune dans son rôle.
