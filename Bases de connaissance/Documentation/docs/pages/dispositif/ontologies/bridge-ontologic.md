# Narragora : Le Pont ontologique 

Narragora construit une **base de connaissance commune**, un graphe où chaque affirmation est sourcée, située dans un récit et critiquable. Pour qu'un tel graphe s'écrive et se lise de la même façon par tous (participants, agents IA, outils tiers), ni le vocabulaire ni les règles du jeu ne peuvent être laissés à l'appréciation de chacun. C'est ce que fixent les **ontologies formelles**.

Cette série de pages décrit le socle de Narragora : ce qu'est une ontologie formelle, le CIDOC CRM et ses extensions ([CRMsci, CRMinf, CRMgeo, CRMdig](cidoc-crm.md)), le [module narratif](nont-narrative.md) NOnt, le module Git du protocole d'enquête, les [standards externes](#une-ontologie-cest-quoi) (OWL-Time, GeoSPARQL, WGS84), et le pont qui les assemble. Narragora n'invente pas son format. Il importe des modèles publiés, dans leurs versions officielles épinglées, et les relie sans ajouter d'axiome d'intégration maison. Le module Git fait exception assumée, construction propre de Narragora, qui vit dans son propre fichier.

## Une ontologie, c'est quoi ?

!!! abstract "L'essentiel"

    1. Le **CIDOC CRM** (ISO 21127:2023, implémentation RDFS 7.1.3) fournit le socle : l'événement **E5** comme pivot, et l'attribution **E13**, neutre quant à la validité de ce qu'elle enregistre. Les positions contradictoires des acteurs s'y saisissent sans que le modèle arbitre.
    2. Quatre extensions officielles ancrent leurs vocabulaires sur ce socle : **CRMsci** (observation scientifique), **CRMinf** (argumentation et croyances), **CRMgeo** (spatiotemporalité), **CRMdig** (objets et processus numériques). Elles importent elles-mêmes les standards externes qu'elles mobilisent (GeoSPARQL, WGS84 pour CRMgeo). OWL-Time est importé par le pont, le module narratif s'y référant sans l'importer.
    3. Le **module narratif** (NOnt, dlnarratives.eu) formalise le récit sur le CRM : `Event ≡ E5_Event` et `Entity ≡ E1_CRM_Entity`, chaîne causale et ordre du discours, propositions réifiées ancrées dans des fragments.
    4. Le **pont** (`narragora-ontologie.ttl`) importe l'ensemble, épingle chaque version, et récapitule les liens d'ancrage déjà déclarés par les spécifications. Le **module Git** (construction propre de Narragora) fournit le vocabulaire du protocole d'enquête par dépôts Git, aligné sur le même socle. Cohérence vérifiée par raisonneur, interrogation en SPARQL, et l'humain reste dans la boucle. Les agents IA proposent, l'enquêteur relit, corrige et valide, ou manipule directement le graphe dans Kumu.

Une **ontologie formelle** est un modèle conceptuel **partagé** d'un domaine de connaissance. Elle tient en trois ingrédients :

- des **classes**, qui nomment les types de choses du domaine (un récit, un événement, un acteur, un lieu) ;
- des **propriétés**, qui typent les relations entre ces choses (tel événement fait partie de tel récit) ;
- des **axiomes**, c'est-à-dire les contraintes que la machine peut vérifier ou dériver (tout `nar:Event` est un `E5_Event`).

La formalisation tient dans les **IRI** (*Internationalized Resource Identifier*), des adresses uniques identifiant chaque élément, comme une URL identifie une page web. C'est ce qui rend le modèle **interopérable**. Deux personnes, deux bases, deux outils qui citent le même IRI parlent rigoureusement de la même chose, aujourd'hui comme dans dix ans. Décrit dans un langage normalisé, le modèle devient requêtable en SPARQL et vérifiable par un raisonneur.

!!! info "Deux symboles suffisent pour lire ces pages"

    - `A ⊑ B` : tout A est un B (A est une sous-classe de B). L'inférence ne remonte jamais la chaîne. Affirmer un A donne un B, jamais l'inverse.
    - `A ≡ B` : A et B couvrent exactement les mêmes individus. C'est une seule et même chose sous deux noms.

Narragora mobilise dix modèles, dont neuf publiés et entretenus (le CIDOC CRM, ses quatre extensions, le module narratif, et trois standards externes — GeoSPARQL et WGS84 importés par CRMgeo, OWL-Time par le pont), plus le module Git propre à Narragora :

| Modèle | Version chargée | Rôle dans Narragora |
|---|---|---|
| [CIDOC CRM](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html){ target=_blank } | 7.1.3 (RDFS, février 2024) | socle : événement, attribution neutre, vocabulaire patrimonial |
| [CRMsci](https://cidoc-crm.org/extensions/crmsci/html/CRMsci_v3.2.html){ target=_blank } | 3.2 (mai 2026) | observation scientifique, mesure, inférence |
| [CRMinf](https://cidoc-crm.org/extensions/crminf/html/CRMinf_v1.2.1.html){ target=_blank } | 1.2.1 (avril 2026) | argumentation, croyances, preuves |
| [CRMgeo](https://cidoc-crm.org/extensions/crmgeo/html/CRMgeo_v2.0.1.html){ target=_blank } | 2.0.1 (mai 2026) | volumes spatiotemporels, lieux déclaratifs, projections |
| [CRMdig](https://cidoc-crm.org/extensions/crmdig/html/CRMdig_v5.0.html){ target=_blank } | 5.0 (octobre 2025) | objets numériques, dérivation formelle, transfert de données |
| [Module narratif NOnt](https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl){ target=_blank } | module local (CRM 7.1.x) | récits, fabula, propositions, fragments |
| Module Git | v2 (construction Narragora) | protocole d'enquête : commit, branche, merge, fork |
| [OWL-Time](https://www.w3.org/TR/owl-time/){ target=_blank } | W3C, copie locale 2026 | instants temporels, relations d'Allen |
| [GeoSPARQL](https://ogc.org/standard/geosparql/){ target=_blank } | 1.1 (OGC) | géométries, entités spatiales |
| [WGS84 pos](https://www.w3.org/2003/01/geo/wgs84_pos){ target=_blank } | 1.22 (W3C) | points géolocalisés |

Les pages qui suivent détaillent chaque modèle, chacune dans son rôle.

## Pont ontologique

Le fichier `narragora-ontologie.ttl` est l'acte d'assemblage de Narragora. Il importe tous les modèles décrits dans cette série de pages et les relie en un seul graphe cohérent. Cette page expose le **pont** (comment tout est assemblé) et ce que le socle rend possible. Le [module narratif NOnt](nont-narrative.md), qui vit sur ce socle, a sa page propre.

### Le pont : comment tout est assemblé

Le fichier `narragora-ontologie.ttl` (namespace `sna-onto-bridge`) est le sommet de la pile. Il importe CIDOC CRM 7.1.3, CRMsci 3.2, CRMinf 1.2.1, CRMgeo 2.0.1, CRMdig 5.0, le module NOnt, le module Git et OWL-Time, et reprend tous les liens d'ancrage dans quatre sections :

```text
narragora-ontologie.ttl (pont)
├── owl:imports, versions ÉPINGLÉES
│   ├── CIDOC CRM 7.1.3  (implémentation RDFS, février 2024)
│   ├── CRMsci 3.2  (mai 2026)
│   ├── CRMinf 1.2.1  (avril 2026)
│   ├── CRMgeo 2.0.1  (mai 2026)  →  importe GeoSPARQL 1.1 + WGS84 1.22
│   ├── CRMdig 5.0  (octobre 2025)
│   ├── Module NOnt  (konsilion.github.io)  →  résolu catalog → copie locale
│   ├── Module Git  (konsilion.github.io)  →  résolu catalog → copie locale
│   └── OWL-Time  (W3C 2006)  → résolu catalog → copie locale
├── A. Ancrages extension → CRM de base   (subClassOf / subPropertyOf)
├── B. Liens inter-extensions            (CRMsci → CRMinf, CRMdig → CRMsci)
├── C. Généralisations inverses CRM → extensions  (E13 ⊑ I1, E5 ⊑ S15, E16 ⊑ S4…)
└── D/E. Équivalences NON assertées     (S5 ≡ I5 : retirée, incohérence source)
```

Trois principes gouvernent ce pont :

1. **Versions épinglées.** Chaque `owl:imports` cible une URL versionnée, identique à celles que les fichiers officiels s'importent entre eux (par exemple la version 3.2 de CRMsci, pas l'URL non versionnée qui servirait « la dernière version » et changerait silencieusement à la prochaine publication).
2. **Zéro axiome d'intégration maison.** Les sections A, B et C ne récapitulent que des liens **déjà déclarés** par les spécifications, chacun annoté de son statut (`official`, `derived`, `official-reverse`). La moindre équivalence non officielle a été retirée. L'équivalence S5 ≡ I5, que la note d'éditeur de CRMsci suggère mais que sa formule logique contredit, a été explicitement écartée (le pont documente ce retrait en commentaire).
3. **Intégration narrative par coexistence d'IRIs.** Le module NOnt et le CRM partagent les IRIs `nar:Entity` et `nar:Event`. Les axiomes `Entity ≡ E1` et `Event ≡ E5` du module, appliqués aux IRI identiques du CRM, suffisent à l'intégration. Le pont n'ajoute rien au-dessus.

Le pont comporte enfin une section de **stubs de déclaration** (les classes E, S, I, SP, D utilisées par les ancrages, redéclarées nues). Elle garantit que les classes et propriétés restent visibles et utilisables dans Protégé même si un import réseau échoue, les copies locales prenant le relais via le catalog.

### Ce que ce socle rend possible

**Des requêtes qui traversent les ontologies (SPARQL).** Tout convergeant vers l'événement, une même requête peut demander quelles propositions portent sur tel événement, sur quels fragments elles reposent, dans quels récits elles sont présentées, quels acteurs les tiennent pour vraies (CRMinf), quelles mesures du territoire les concernent (CRMsci), dans quel périmètre géométrique elles s'inscrivent (CRMgeo, GeoSPARQL), et quels fichiers et dérivations numériques les portent (CRMdig). Une seule interrogation traverse les neuf modèles, sans duplication de saisie.

**Une cohérence vérifiée mécaniquement (raisonneur).** Le raisonneur charge la pile complète (CRM, extensions, module narratif, standards externes) et vérifie sa cohérence formelle. Les vérifications déjà réalisées par Narragora (Pellet sur la pile complète, HermiT sur le module avant intégration) ont confirmé la consistance de l'ensemble. La cohérence du socle n'est pas affirmée, elle est vérifiée.

**Des affirmations sourcées, situées, critiquables.** « Tout est sourcé » est outillé. Chaque proposition porte son fragment, localisé au fragment de média près (RFC 5147, W3C Media Fragments). « Tout est situé dans un récit » l'est aussi. Chaque événement tient sa place dans un récit (partOfNarrative), avec son ordre causal et son ordre de présentation. Et tout reste critiquable. Deux propositions contradictoires coexistent sur le même événement, chacune traçable jusqu'à son fragment et à son énonciateur. Le graphe n'arbitre pas, il rend le désaccord documenté.

**Des vocabulaires contrôlés (thesaurus).** Le thésaurus de données de Narragora (`thesaurus-narragora.ttl`), chargé à côté des ontologies dans Protégé et jamais importé par elles, fournit les individus E55_Type : les rôles des acteurs d'un récit, les types d'inscriptions et les valeurs de confiance pour le contournement I6. Il complète les ontologies sans les modifier.

Ces capacités outillent les principes de la [présentation de Narragora](../presentation.md), selon lesquels « tout est sourcé » et « tout est situé dans un récit » ne reposent pas sur la seule discipline des enquêteurs, mais sur le socle lui-même.

??? question "Autres ontologies : le module Git du protocole d'enquête"
    Le protocole d'enquête de Narragora vit dans des dépôts Git (une saisie est un commit, une vague une branche, un territoire-thématique un fork). Le module Git en fournit le vocabulaire, quatre classes alignées sur le CRM de base par des propriétés officielles, aucune propriété maison. Il vit dans son propre fichier, importé par le pont comme le module NOnt. Un dépôt Git cité dans une enquête ne relève pas de ce module, il est un objet numérique CRMdig (D1).

??? question "Autres ontologies : les standards externes"
    Trois standards externes complètent la pile. Ils ne sont pas importés pour eux-mêmes, mais parce que le CIDOC CRM et ses extensions s'en servent. Chacun est importé par un modèle de la pile (CRMgeo pour GeoSPARQL et WGS84), à l'exception d'OWL-Time, importé directement par le pont ci-dessus.

    | Standard | Importé par | Rôle dans Narragora |
    |---|---|---|
    | [OWL-Time](https://www.w3.org/TR/owl-time/){ target=_blank } | Pont (`narragora-ontologie.ttl`) | instants et intervalles temporels, fondement des relations d'Allen |
    | [GeoSPARQL](https://ogc.org/standard/geosparql/){ target=_blank } | CRMgeo (2.0.1, avec WGS84) | géométries, entités spatiales, sérialisation des périmètres |
    | [WGS84 pos](https://www.w3.org/2003/01/geo/wgs84_pos){ target=_blank } | CRMgeo | points géolocalisés (lat/long) |
