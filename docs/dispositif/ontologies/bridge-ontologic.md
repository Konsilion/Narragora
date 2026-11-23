# Bridge ontologique : assembler les modèles

Le fichier `ontologie.ttl` est l'acte d'assemblage du dispositif : il importe tous les modèles décrits dans cette série de pages et les relie en un seul graphe cohérent. Cette page expose le **pont** (comment tout est assemblé) et ce que le socle rend possible ; le [module narratif NOnt](nont-narrative.md), qui vit sur ce socle, a sa page propre.

## Le pont : comment tout est assemblé

Le fichier `ontologie.ttl` (namespace `sna-onto-bridge`) est le sommet de la pile : il importe CIDOC CRM 7.1.3, CRMsci 3.2, CRMinf 1.2.1, CRMgeo 2.0.1, CRMdig 5.0, le module NOnt et OWL-Time, et reprend tous les liens d'ancrage dans quatre sections :

```text
ontologie.ttl (pont)
├── owl:imports, versions ÉPINGLÉES
│   ├── CIDOC CRM 7.1.3  (implémentation RDFS, février 2024)
│   ├── CRMsci 3.2  (mai 2026)
│   ├── CRMinf 1.2.1  (avril 2026)
│   ├── CRMgeo 2.0.1  (mai 2026)  →  importe GeoSPARQL 1.1 + WGS84 1.22
│   ├── CRMdig 5.0  (octobre 2025)
│   ├── Module NOnt  (konsilion.github.io)  →  résolu catalog → copie locale
│   └── OWL-Time  (W3C 2006)  → résolu catalog → copie locale
├── A. Ancrages extension → CRM de base   (subClassOf / subPropertyOf)
├── B. Liens inter-extensions            (CRMsci → CRMinf, CRMdig → CRMsci)
├── C. Généralisations inverses CRM → extensions  (E13 ⊑ I1, E5 ⊑ S15, E16 ⊑ S4…)
└── D/E. Équivalences NON assertées     (S5 ≡ I5 : retirée, incohérence source)
```

Trois principes gouvernent ce pont :

1. **Versions épinglées.** Chaque `owl:imports` cible une URL versionnée, identique à celles que les fichiers officiels s'importent entre eux (par exemple la version 3.2 de CRMsci, pas l'URL non versionnée qui servirait « la dernière version » et changerait silencieusement à la prochaine publication).
2. **Zéro axiome d'intégration maison.** Les sections A, B et C ne récapitulent que des liens **déjà déclarés** par les spécifications, chacun annoté de son statut (`official`, `derived`, `official-reverse`). La moindre équivalence non officielle a été retirée : l'équivalence S5 ≡ I5, que la note d'éditeur de CRMsci suggère mais que sa formule logique contredit, a été explicitement écartée (le pont documente ce retrait en commentaire).
3. **Intégration narrative par coexistence d'IRIs.** Le module NOnt et le CRM partagent les IRIs `nar:Entity` et `nar:Event` : les axiomes `Entity ≡ E1` et `Event ≡ E5` du module, appliqués aux IRI identiques du CRM, suffisent à l'intégration. Le pont n'ajoute rien au-dessus.

Le pont comporte enfin une section de **stubs de déclaration** (les classes E, S, I, SP, D utilisées par les ancrages, redéclarées nues) : elle garantit que les classes et propriétés restent visibles et utilisables dans Protégé même si un import réseau échoue, les copies locales prenant le relais via le catalog.

## Ce que ce socle rend possible

**Des requêtes qui traversent les ontologies (SPARQL).** Tout convergeant vers l'événement, une même requête peut demander : quelles propositions portent sur tel événement, sur quels fragments reposent-elles, dans quels récits sont-elles présentées, quels acteurs les tiennent pour vraies (CRMinf), quelles mesures du territoire les concernent (CRMsci), dans quel périmètre géométrique elles s'inscrivent (CRMgeo, GeoSPARQL), quels fichiers et dérivations numériques les portent (CRMdig). Une seule interrogation traverse les neuf modèles, sans duplication de saisie.

**Une cohérence vérifiée mécaniquement (raisonneur).** Le raisonneur charge la pile complète (CRM, extensions, module narratif, standards externes) et vérifie sa cohérence formelle ; les vérifications déjà réalisées par le dispositif (Pellet sur la pile complète, HermiT sur le module avant intégration) ont confirmé la consistance de l'ensemble. La cohérence du socle n'est pas affirmée, elle est vérifiée.

**Des affirmations sourcées, situées, critiquables.** « Tout est sourcé » est outillé : chaque proposition porte son fragment, localisé au fragment de média près (RFC 5147, W3C Media Fragments). « Tout est situé dans un récit » l'est aussi : chaque événement tient sa place dans un récit (partOfNarrative), avec son ordre causal et son ordre de présentation. Et tout reste critiquable : deux propositions contradictoires coexistent sur le même événement, chacune traçable jusqu'à son fragment et à son énonciateur. Le graphe n'arbitre pas, il rend le désaccord documenté.

**Des vocabulaires contrôlés (thesaurus).** Deux thesaurus de données, chargés à côté des ontologies dans Protégé et jamais importés par elles, fournissent les individus E55_Type : le thésaurus narratif (rôles des acteurs d'un récit) et le thésaurus de l'enquête (types d'inscriptions, valeurs de confiance pour le contournement I6, artefacts territoriaux...). Ils complètent les ontologies sans les modifier.

Ces capacités outillent les principes de la [présentation du dispositif](../presentation.md) : « tout est sourcé » et « tout est situé dans un récit » ne reposent pas sur la seule discipline des enquêteurs, mais sur le socle lui-même.

??? question "Autres ontologies : les standards externes"
    Trois standards externes complètent la pile : ils ne sont pas importés pour eux-mêmes, mais parce que le CIDOC CRM et ses extensions s'en servent. Chacun est importé par un modèle de la pile (CRMgeo pour les deux premiers, le module narratif pour le troisième), jamais directement par le dispositif.
    
    | Standard | Importé par | Rôle dans le dispositif |
    |---|---|---|
    | [OWL-Time](https://www.w3.org/TR/owl-time/){ target=_blank } | Module narratif NOnt | instants et intervalles temporels, fondement des relations d'Allen |
    | [GeoSPARQL](https://ogc.org/standard/geosparql/){ target=_blank } | CRMgeo (2.0.1, avec WGS84) | géométries, entités spatiales, sérialisation des périmètres |
    | [WGS84 pos](https://www.w3.org/2003/01/geo/wgs84_pos){ target=_blank } | CRMgeo | points géolocalisés (lat/long) |
