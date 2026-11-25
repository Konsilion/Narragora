---
title: Rapport d'intégration du narratif
---

# Rapport — Intégration du module narratif dans la pile CRM

Date : 15/11/2026 (fusion du 15/11 au soir). Dossier de travail : `Base_Sci_Inf_Geo_Dig_Nar - Ontology/` (créé par `cp -a` depuis `Base_Sci_Inf_Geo_Dig - Ontology/`).

## Fichier unique

Conforme à la logique des autres dossiers (un seul fichier d'ontologie par dossier), l'intégration narratif est fusionnée dans le pont lui-même :

- **`crm_sci_inf_geo_dig_nont_bridge.ttl`** — l'unique fichier d'ontologie du dossier. C'est le pont d'origine (`crm_sci_inf_geo_dig_bridge.ttl`, IRI `<http://example.org/ontology/sna-onto-bridge>` inchangée) dont le bloc `owl:imports` a reçu deux imports supplémentaires :
  - `<https://dlnarratives.eu/ontology>` (le module NOnt, chargé en référence via le catalog) — réalisant l'« ajout futur » anticipé ligne 39 du pont ;
  - `<http://www.w3.org/2006/time>` (OWL-Time officiel W3C, qui donne un référent aux équivalences `nar:after ≡ time:after` et `nar:before ≡ time:before`).
  - Label/comment mis à jour (« … - CRMdig - NOnt »). **Aucun autre changement** : diff canonique (isomorphisme de graphes) contre le pont d'origine = exactement 2 triples d'import + label + comment ajoutés, 2 (anciens label/comment) retirés, tous les axiomes d'alignement intacts.
- `pont-narratif.ttl` et `crm_sci_inf_geo_dig_bridge.ttl` supprimés du dossier (plus de doublon).

L'IRI d'ontologie reste `http://example.org/ontology/sna-onto-bridge` : cohérent avec la lignée des ponts (`Base_Sci_Inf_Geo`, `Base_Sci_Inf_Geo_Dig`), aucun IRI supplémentaire dans la pile.

## Autres éléments

- **OWL-Time officiel** : sérialisation RDF du dépôt officiel W3C `w3c/sdw-time` (`rdf/time.ttl`, version 2026, IRI d'ontologie `http://www.w3.org/2006/time` — conforme). Copiée dans `Imports locaux/OWL-Time_v2026.ttl`. Parse rdflib : 1340 triples, zéro erreur.
- **Catalog** (`catalog-v001.xml`) :
  - `http://example.org/ontology/sna-onto-bridge` → `crm_sci_inf_geo_dig_nont_bridge.ttl` ;
  - `https://dlnarratives.eu/ontology` → `../Narrative%20ontology/narrative-ontology.owl` (référence en lecture, pas de copie : une seule vérité du module gelé) ;
  - URL gitlab CRM 7.1.1 (celle que le module importe) → `Imports%20locaux/CIDOC_CRM_v7.1.3.rdf` (une seule copie physique du CRM) ;
  - `http://www.w3.org/2006/time` et variante `#` → `Imports%20locaux/OWL-Time_v2026.ttl`.

## Validation (rdflib + Pellet 2.3.1, CLI, sur le pont fusionné)

| Vérification | Résultat |
|---|---|
| 1. Parse des 10 fichiers (pont + module + OWL-Time + imports) | **OK** — zéro erreur, union 8641 triples |
| 2. IRIs orphelines | **Aucune référence du module narratif non résolue** (seules « orphelines » : des `rdfs:seeAlso` de documentation, préexistantes ou venant d'OWL-Time — pas des entités OWL) |
| 3. `Entity ≡ E1_CRM_Entity`, `Event ≡ E5_Event` | **OK** — Pellet fusionne `E1 = nar:Entity` et `E5 = nar:Event` |
| 4. `nar:after ≡ time:after`, `nar:before ≡ time:before` | **OK** — plus orphelins (OWL-Time local chargé) |
| 5. `nar:Event ⊑ S15_Observable_Entity` | **OK, inféré et voulu** — Pellet place `E5_Event = nar:Event` en sous-classe directe de `S15_Observable_Entity` (via Event ≡ E5 et E5 ⊑ S15 officiel de CRMsci) |
| 6. Pellet sur la pile complète | **Consistent: Yes**, classification complète sans erreur |
| 7. Diff canonique vs pont d'origine | **OK** — seuls les 2 imports + label/comment diffèrent |
| 8. Checksums | **OK** — 121 fichiers hors nouveau dossier : identiques avant/après |

Méthode Pellet : owlready2 ne parse pas la Turtle nativement ; la pile a été dumpée en N-Triples (union rdflib) puis validée par le CLI Pellet livré avec owlready2 (`pellet.Pellet consistency` + `realize`). Pas de blocage sur le cycle d'import CRMsci↔CRMinf (l'union est plate).

## Divergences constatées

- **Java 25 requis** (CLI seulement) : les jars Pellet du wheel officiel owlready2 0.51 contiennent des classes compilées en Java 25 — ce ne sont pas des modifications locales (checksums identiques au wheel PyPI). `openjdk-25-jre-headless` installé depuis les dépôts Ubuntu officiels (avec accord utilisateur). Protégé utilise sa propre JVM bundlée, non concerné.
- Avertissements Pellet sans impact : le chargeur Jena ignore les facets `xsd:pattern` de gYear/gMonth/gDay et le `owl:versionIRI` — des annotations, pas des axiomes.

## Ouvrir la pile dans Protégé

1. Ouvrir `Base_Sci_Inf_Geo_Dig_Nar - Ontology/crm_sci_inf_geo_dig_nont_bridge.ttl` (le catalog du dossier résout tous les imports, dont le module NOnt en référence et le CRM 7.1.1 mappé sur le 7.1.3 local).
2. Reasoner → **Pellet** → Start.
3. Résultat attendu dans la hiérarchie inférée : `E5_Event = nar:Event` sous `S15_Observable_Entity` ; `Entity` fusionné avec `E1_CRM_Entity`.

## Historique des correctifs du 15/11

**Erreur d'import à l'ouverture (première session)** — **Cause** (log `~/.Protege/logs/protege.log`) : le parseur XML Catalog de Protégé exige une URI valide dans l'attribut `uri` — l'espace de `Imports locaux/…` déclenchait `URISyntaxException: Illegal character in path at index 7`. Protégé rejetait alors **tout le catalog** (sauvegardé en `catalog-backup-0.xml`, remplacé par un catalog vide) et retombait sur le web pour tous les imports. Ce défaut existait déjà dans le catalog du dossier de base (`Base_Sci_Inf_Geo_Dig - Ontology`), masqué car les IRIs cidoc-crm.org se chargent depuis le web ; ce dossier n'a pas été touché (périmètre lecture seule). **Correctif** : espaces encodés en `%20` dans tous les attributs `uri`. Protégé doit être fermé/rouvert pour relire le catalog.

**Fusion en fichier unique (deuxième session)** — `pont-narratif.ttl` fusionné dans le pont (imports NOnt + OWL-Time ajoutés au bloc `owl:imports` du pont), fichier renommé `crm_sci_inf_geo_dig_nont_bridge.ttl`, doublons supprimés, catalog mis à jour, validations re-exécutées intégralement.
