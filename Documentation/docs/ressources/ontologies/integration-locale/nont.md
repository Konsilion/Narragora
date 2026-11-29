---
title: NOnt, la Narrative Ontology dans Narragora
---

# NOnt, la Narrative Ontology dans Narragora

La Narrative Ontology, ou NOnt, formalise les récits sur le socle du CIDOC CRM. Elle vient d'un papier académique de 2016, Bartalesi, Meghini & Metilli, *Steps Towards a Formal Ontology of Narratives Based on Narratology*[^ref-nont]. La formalisation publiée a vieilli, avec des ancrages sur un miroir CRM non officiel, Erlangen, et un ancrage textuel unique. Narragora l'a reprise au minimum, sans rien inventer. Les ancrages passent sur le CIDOC CRM 7.1.3 officiel importé par le pont, les fragments se généralisent à tous les médias, et le fichier `.ttl` est remis au format des autres ontologies puis publié, à l'adresse [konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl](https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl). Cette page documente le travail local, puis conserve le rapport de l'intégration du 15/11/2026 dans le pont, un historique assumé.

## Le travail local

Narragora maintient un module local, `narrative-ontology.ttl`, logé dans les imports locaux du paquet d'ontologies. Le module reprend les classes et les propriétés de la NOnt publiée et les ré-ancre sur le CIDOC CRM 7.1.3 officiel, celui qu'importe le pont. Chaque décision de reprise est documentée dans les commentaires du fichier.

Trois gestes définissent la reprise.

1. **Le ré-ancrage.** La NOnt publiée pointe sur un miroir CRM non officiel, Erlangen. Chaque classe et chaque propriété sont ré-ancrées sur le CIDOC CRM 7.1.3 officiel importé.
2. **La généralisation des fragments.** L'ancrage textuel unique de la NOnt publiée devient un principe indépendant du média, avec des fragments symétriques pour tous les médias. Toute proposition reste citable, quel que soit le média qui la porte.
3. **La publication.** Le fichier `.ttl` est remis au format des autres ontologies de Narragora, puis publié à l'adresse [konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl](https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl).

Ontologie initiale : [dlnarratives.eu/ontology.html](https://dlnarratives.eu/ontology.html)[^ref-nont-doc]

## Le rapport d'intégration du 15/11/2026

Le rapport qui suit reprend la matière du rapport d'origine, date pour date, version pour version, chiffre pour chiffre.

Ce rapport trace l'intégration du module narratif NOnt dans la pile CRM de Narragora, opérée le 15/11/2026 au soir dans le dossier de travail (créé par copie du dossier du milestone précédent, selon la doctrine d'un dossier par milestone). La fusion a été suivie d'un audit complet, dont le [guide de maintenance](../maintenance.md) conserve les décisions.

### Un fichier unique

L'intégration respecte la logique des autres dossiers, un seul fichier d'ontologie par dossier. Le module narratif a donc été fusionné dans le pont lui-même.

Le pont, rebaptisé pour l'occasion `crm_sci_inf_geo_dig_nont_bridge.ttl` (le fichier porte aujourd'hui le nom court `narragora-ontologie.ttl`) est le pont d'origine, IRI `<http://example.org/ontology/sna-onto-bridge>` inchangée. Son bloc `owl:imports` a reçu deux imports supplémentaires. D'une part le module NOnt, chargé en référence via le catalog et réalisant l'« ajout futur » anticipé dès la ligne 39 du pont d'origine. D'autre part OWL-Time, la recommandation officielle du W3C, qui donne un référent aux équivalences `nar:after ≡ time:after` et `nar:before ≡ time:before` du module. Le label et le commentaire ont été mis à jour (« … - CRMdig - NOnt »).

**Aucun autre changement.** Le diff canonique (isomorphisme de graphes) contre le pont d'origine donne exactement 2 triples d'import, le label et le comment ajoutés, les 2 anciens label et comment retirés, tous les axiomes d'alignement intacts. Les fichiers `pont-narratif.ttl` et le pont d'origine ont été supprimés du dossier, plus de doublon. L'IRI d'ontologie reste `http://example.org/ontology/sna-onto-bridge`, cohérent avec la lignée des ponts, aucun IRI supplémentaire dans la pile.

### Les autres éléments

**OWL-Time officiel.** La sérialisation RDF du dépôt officiel W3C `w3c/sdw-time` (`rdf/time.ttl`, version 2026, IRI d'ontologie `http://www.w3.org/2006/time`) a été copiée dans les imports locaux (`OWL-Time_v2026.ttl`). Le parse rdflib donne 1340 triples, zéro erreur.

**Le catalog.** `catalog-v001.xml` résout chaque import vers une copie locale, avec une seule vérité par module. Le module NOnt est référencé en lecture, pas copié. L'URL gitlab du CRM 7.1.1 que le module importe lui-même est résolue sur la copie locale CRM 7.1.3 (une seule copie physique du CRM). OWL-Time et sa variante `#` pointent sur la copie locale.

### Validation (rdflib et Pellet 2.3.1, sur le pont fusionné)

| Vérification | Résultat |
|---|---|
| 1. Parse des fichiers (pont, module, OWL-Time, imports) | **OK**, zéro erreur, union 8641 triples |
| 2. IRIs orphelines | **Aucune référence du module narratif non résolue**. Seules « orphelines », des `rdfs:seeAlso` de documentation préexistantes ou venant d'OWL-Time, pas des entités OWL |
| 3. `Entity ≡ E1_CRM_Entity`, `Event ≡ E5_Event` | **OK**, Pellet fusionne `E1 = nar:Entity` et `E5 = nar:Event` |
| 4. `nar:after ≡ time:after`, `nar:before ≡ time:before` | **OK**, plus orphelins, OWL-Time local chargé |
| 5. `nar:Event ⊑ S15_Observable_Entity` | **OK, inféré et voulu**. Pellet place `E5_Event = nar:Event` en sous-classe directe de `S15_Observable_Entity`, via `Event ≡ E5` et l'ancrage officiel `E5 ⊑ S15` de CRMsci |
| 6. Pellet sur la pile complète | **Consistent: Yes**, classification complète sans erreur |
| 7. Diff canonique contre le pont d'origine | **OK**, seuls les 2 imports, le label et le comment diffèrent |
| 8. Checksums | **OK**, les fichiers hors du nouveau dossier sont identiques avant et après |

Un point de méthode. owlready2 ne parse pas la Turtle nativement, la pile a été dumpée en N-Triples (union rdflib) puis validée par le CLI Pellet livré avec owlready2 (`pellet.Pellet consistency` et `realize`). Le cycle d'import CRMsci↔CRMinf n'a pas bloqué, l'union est plate.

### Divergences constatées

**Java 25 requis, en CLI seulement.** Les jars Pellet du wheel officiel owlready2 0.51 contiennent des classes compilées en Java 25 (checksums identiques au wheel PyPI, ce ne sont pas des modifications locales). `openjdk-25-jre-headless` a été installé depuis les dépôts Ubuntu officiels, avec l'accord de l'utilisateur. Protégé utilise sa propre JVM bundlée, non concerné.

**Avertissements Pellet sans impact.** Le chargeur Jena ignore les facets `xsd:pattern` de gYear, gMonth et gDay, et le `owl:versionIRI`. Ce sont des annotations, pas des axiomes.

### Ouvrir la pile dans Protégé

1. Ouvrir le pont du dossier de travail (le catalog du dossier résout tous les imports, dont le module NOnt en référence et le CRM 7.1.1 mappé sur le 7.1.3 local).
2. Reasoner, Pellet, Start.
3. Résultat attendu dans la hiérarchie inférée, `E5_Event = nar:Event` sous `S15_Observable_Entity`, et `Entity` fusionné avec `E1_CRM_Entity`.

### Les correctifs du 15/11

**L'erreur d'import à l'ouverture (première session).** Le parseur XML Catalog de Protégé exige une URI valide dans l'attribut `uri`, et l'espace du chemin des imports locaux déclenchait une `URISyntaxException`. Protégé rejetait alors **tout le catalog** (sauvegardé en `catalog-backup-0.xml`, remplacé par un catalog vide) et retombait sur le web pour tous les imports. Le défaut existait déjà dans le catalog du dossier de base, masqué car les IRIs cidoc-crm.org se chargent depuis le web. Ce dossier n'a pas été touché, périmètre lecture seule. Le correctif a consisté à encoder les espaces en `%20` dans tous les attributs `uri`, Protégé devant être fermé puis rouvert pour relire le catalog.

**La fusion en fichier unique (deuxième session).** `pont-narratif.ttl` est fusionné dans le pont (imports NOnt et OWL-Time ajoutés au bloc `owl:imports`), le fichier est renommé, les doublons supprimés, le catalog mis à jour, et les validations ont été re-exécutées intégralement.

[^ref-nont]: Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. OASIcs, 7th Workshop on Computational Models of Narrative (CMN 2016). [DOI: 10.4230/OASIcs.CMN.2016.4](https://doi.org/10.4230/OASIcs.CMN.2016.4)

[^ref-nont-doc]: Documentation du modèle NOnt par ses auteurs : [dlnarratives.eu/ontology.html](https://dlnarratives.eu/ontology.html)
