---
title: Maintenance du pont
---

# Maintenance du pont

Cette page s'adresse à celui qui doit modifier le pont, humain ou agent. Elle documente chaque spécificité du fichier et sa justification, pour que toute intervention future reste cohérente avec les décisions déjà prises, sans les re-litiger ni les contredire.

Le pont `narragora-ontologie.ttl` assemble la pile ontologique de Narragora (le [rôle de chaque modèle](../../dispositif/ontologies/bridge-ontologic.md) fait l'objet d'une autre série de pages). C'est un **pont d'intégration** entre le CIDOC CRM 7.1.3, ses extensions CRMsci 3.2, CRMinf 1.2.1, CRMgeo 2.0.1 et CRMdig 5.0, le module narratif NOnt, le module Git du protocole d'enquête et OWL-Time. Il importe les officiels et reprend explicitement tous les liens de subsomption qu'ils déclarent entre eux (ancres extension vers base, liens inter-extensions, généralisations inverses), pour que le raisonneur dispose de toute la famille CRM dans un seul espace de noms fusionné. Le module Git ne fait pas partie de la famille CRM, il est aligné dessus, et le pont n'asserte rien de Git.

Le pont ne définit aucune classe métier, aucune propriété métier, aucun axiome d'intégration maison. Ce n'est pas une ontologie de domaine, c'est une **colle officielle**.

## Doctrine, 100 % officiel

**Règle absolue**, chaque axiome du pont doit être **entailed par les fichiers officiels seuls** (fermeture transitive des subsomptions calculée sur les imports, sans le pont). Un axiome présent dans un fichier officiel peut et doit être asserté dans le pont. Un axiome absent des officiels, même plausible, même documenté dans une spécification HTML, ne s'asserte pas (au mieux il se commente).

Ce choix garde le pont vérifiable mécaniquement. Le contrôle d'entailment est scriptable et donne un verdict binaire, et toute correction future des standards arrive toute seule avec la mise à jour de l'import épinglé. Un pont 100 % officiel a une maintenance quasi nulle. Après toute modification, le contrôle doit donner **N/N, zéro non-entailed**. Un seul non-entailed, c'est une invention, c'est un échec.

## Anatomie du fichier (672 lignes, 948 triples)

| Section | Contenu | Convention |
|---|---|---|
| **En-tête** | bannière des versions ciblées, bloc `owl:Ontology` avec les 8 `owl:imports` | voir Statuts et Imports |
| **0. Déclarations** | stubs de visibilité (26 classes CRM, 65 classes d'extension, 33 Q, 43 L, 77 O, 52 J, stubs GeoSPARQL et WGS84) | voir Le bloc 0 |
| **A. Ancrages** | chaque classe et propriété d'extension ancrée sur le CRM de base | statut en commentaire, `official` ou `derived` |
| **B. Liens inter-extensions** | CRMsci vers CRMinf, CRMdig vers CRMsci (classes et propriétés) | statut en commentaire |
| **C. Généralisations inverses** | base vers extension, **réifiées** en `owl:Axiom` de statut `official-reverse` | 31 axiomes réifiés |
| **D. Équivalence S5 ≡ I5** | **non assertée**, commentaire uniquement | voir Anomalies officielles |
| **E. Pistes** | équivalences envisagées pour la réflexion, jamais assertées | jamais sans preuve officielle |

Quatre conventions de sérialisation s'imposent à toute édition du fichier. Le fichier est en **ASCII sans accents** (convention d'origine, les accents vivent dans les labels `@fr` des ontologies métier, pas ici). Les **libellés sont préfixés du code** (`"E7 Activity"`, `"O8 observed"`, l'officiel dit `"Activity"` sans numéro, divergence cosmétique assumée, les IRIs restent exactes et ce sont elles qui font foi). **Une déclaration par ligne** (`crmsci:O8_observed a rdf:Property ; rdfs:label "O8 observed"@en .`). Le **typage OWL-compatible** est délibéré (classes `a owl:Class` alors que l'officiel déclare `rdfs:Class`, propriétés `a rdf:Property` comme l'officiel), ce n'est pas un défaut à corriger.

## Les statuts d'alignement

`bridge:alignmentStatus` est une annotation d'axiome portée par une réification `owl:Axiom` (source, propriété, cible).

| Statut | Signification |
|---|---|
| `official` | le lien est directement asserté dans le fichier officiel de l'extension |
| `derived` | le lien se déduit par transitivité des officiels, le chemin est cité (par exemple `derived via S20`) |
| `official-reverse` | généralisation base vers extension déclarée par l'extension elle-même (par exemple CRMsci 3.2 déclare `E5 ⊑ S15`) |
| `proposed` | choix de modélisation à valider, aucun n'existe actuellement dans le pont |

Trois règles. Les axiomes des sections A et B portent leur statut en commentaire (pas de réification), seuls ceux de la section C sont réifiés, c'est le plan d'origine, ne pas l'« harmoniser ». Un statut `derived` doit toujours citer un chemin vérifiable, un `official` doit être un lien direct. La réification de section C suit exactement ce pattern, une ligne triplet suivie d'une ligne axiome, et la **bijection est obligatoire** (chaque triplet a son axiome réifié, chaque axiome a son triplet, le comptage des deux sens doit être égal).

```turtle
crm:E5_Event rdfs:subClassOf crmsci:S15_Observable_Entity .
[] a owl:Axiom ; owl:annotatedSource crm:E5_Event ; owl:annotatedProperty rdfs:subClassOf ; owl:annotatedTarget crmsci:S15_Observable_Entity ; bridge:alignmentStatus "official-reverse" .
```

## Stratégie d'imports

**Des URLs versionnées, jamais d'URL non versionnée.** Chaque `owl:imports` cible une URL épinglée sur une version précise, identique à celles que les fichiers officiels s'importent entre eux. Les URLs non versionnées servent « la dernière version officielle » et **dérivent silencieusement** à la prochaine publication. Un changement de version est une décision explicite (changer l'URL et re-vérifier l'entailment), jamais un effet de bord du serveur.

```turtle
owl:imports <http://www.cidoc-crm.org/cidoc-crm/7.1.3/> ,
            <http://www.cidoc-crm.org/extensions/crmsci/3.2/> ,
            <http://www.cidoc-crm.org/extensions/crminf/1.2.1/> ,
            <http://www.cidoc-crm.org/extensions/crmgeo/2.0.1/> ,
            <http://www.cidoc-crm.org/extensions/crmdig/5.0/> ,
            <https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl> ,
            <https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/git-crm.ttl> ,
            <http://www.w3.org/2006/time> .
```

**La résolution par catalog, une seule copie physique du CRM.** `catalog-v001.xml` résout tous les imports vers les **imports locaux** du dossier, chaque fichier officiel existant en une seule copie. L'import CRM 7.1.1 que le module NOnt déclare lui-même est résolu sur la copie locale CRM 7.1.3 (les IRIs coexistent, une seule copie physique du CRM se charge). CRMgeo importe lui-même GeoSPARQL 1.1 et WGS84 1.22, CRMdig importe CRM 7.1.3 et CRMsci 3.2, déjà locaux.

Deux pièges catalog. Les espaces des chemins sont encodés `%20` dans l'attribut `uri`, un espace brut fait rejeter TOUT le catalog par le parseur XML Catalog de Protégé (incident du 15/11, corrigé, `catalog-backup-0.xml` en est la trace, à ne pas restaurer). Et après tout déplacement ou renommage de fichier, vérifier tous les catalogs de l'arborescence, une entrée périmée fait retomber Protégé sur le web. Pour NOnt, l'.owl publié avec son CRM Erlangen embarqué serait alors téléchargé, ce qui est interdit (voir les Interdits).

**L'intégration du narratif, coexistence d'IRIs et zéro axiome.** Le module NOnt partage ses 12 IRIs CRM avec le CRM 7.1.3 officiel (E1, E2, E4, E5, E33, E36, E39, E53, E73, E89, E90, P129) et porte lui-même `Entity ≡ E1`, `Event ≡ E5`, `after ≡ time:after`, `before ≡ time:before`. Le pont n'asserte rien de narratif, l'intégration opère par la fusion automatique des IRIs identiques au chargement. OWL-Time est importé pour donner un référent aux équivalences after et before du module.

**L'intégration du module Git, même doctrine que le narratif.** Le module Git (construction propre de Narragora, quatre classes du protocole d'enquête) est importé par le pont et vit dans son propre fichier, comme le module NOnt. Tout ce qu'il ancre sur le CRM (P14, P4, P9i, P134) vit chez lui. Le pont n'asserte rien de Git, et le dépôt Git lui-même relève de CRMdig (D1), aucune classe dédiée.

## Le bloc 0, des stubs pour la visibilité

Promesse du bloc 0 (commentaire du fichier), **toutes les entités utilisées par les axiomes du pont restent visibles même si un import échoue**. La règle systématique appliquée depuis le 15/11, le pont stubble tout ce qu'il référence. Les 26 classes CRM cibles d'ancres. Toutes les classes d'extension sujettes d'axiomes (65). Toutes les propriétés des extensions, 33 Q (CRMgeo), 43 L (CRMdig), 77 O (CRMsci), 52 J (CRMinf). Et les trois stubs externes cibles de CRMgeo (GeoSPARQL `Feature` et `Geometry`, WGS84 `Point`).

Un stub porte sa déclaration de type et son libellé préfixé du code, rien d'autre, pas de domain ni de range (ils arrivent avec l'import).

## La couverture symétrique complète (option b, 15/11/2026)

Le pont asserte **tout ce que les officiels déclarent**, classes et propriétés, dans les deux sens. Le pont d'origine n'ancrait que les classes et les propriétés Q et L, les O et J manquaient parce que le premier milestone n'avait pas de propriétés dans son périmètre (un accident d'historique, pas une décision). La couverture complète a été tranchée lors de l'audit du 15/11 (« carré et robuste »).

Ses chiffres exacts, pour vérifier une future édition. **129 stubs** au bloc 0 (77 O et 52 J, libellés officiels préfixés du code). **34 ancres** de propriétés O et J sur les P de la base en section A, dont J2 et J2i qui ont chacune trois super-propriétés officielles (P175, P175i, et P185 pour J2, P185i pour J2i), c'est l'officiel, ne pas « simplifier ». **6 liens** O vers J en section B (O37, O38, O40 vers J33, J30, J28 et inverses). **18 généralisations inverses** P vers O en section C, réifiées `official-reverse` (P31→O18, P39→O24+O8, P40→O16+O39, P46→O25, P108→O17, P112→O1, P156→O15 et inverses), dont P39 et P40 qui pointent chacune vers deux O différents, officiel, asserter les deux.

Arithmétique de référence. 948 triples au total. 90 `subClassOf` et 91 `subPropertyOf`, soit **181 axiomes d'alignement**. 31 réifications en section C (13 classes et 18 propriétés).

## Le rendez-vous d'inspection, l'ABox commits.ttl

L'en-tête du module Git promet l'introspection : « Son ABox est commits.ttl, synchronisé par script avec git log ». Les deux existent. Le dossier **`ABox/`** du repo unique contient `commits.ttl`, régénéré par le script `recenser-commits.py`, outil du profil Narragora (`Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/tools/recenser-commits.py`). Le script lit `git log` du dépôt officiel et fabrique un individu `git:Commit` par commit, avec son message en `P3_has_note`, son auteur (`git:auteur`, sous-propriété de `P14_carried_out_by`) vers un individu `E39_Actor`, sa date de prise (`git:le`, sous-propriété de `P4_has_time-span`) vers un `E52_Time-Span` en `xsd:dateTime`, et son dépôt (`git:dansDepot`, sous-propriété de `P12_occurred_in_the_presence_of`) vers un `crmdig:D1_Digital_Object` (le dépôt n'a pas de classe git, cf. note de conception du module). Les IRIs des individus sont dérivés du hash Git, un re-run ne duplique rien. Les sous-propriétés maison vivent dans l'ABox, pas dans le module ni dans le pont, et ne contraignent aucun terme officiel.

```bash
python3 "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/tools/recenser-commits.py" --depot ~/.narragora/officiel/narragora
```

Le 25/11/2026 : 32 commits, 1 acteur, banc Pellet sur pile + ABox **`Consistent: Yes`** (9 245 triples), le realize place chaque commit dans la co-branche `git#Commit` sous `E7_Activity`.

## Anomalies officielles, ne pas « corriger »

Les anomalies suivantes viennent des fichiers officiels. Ce ne sont pas des trous du pont, les décisions prises les documentent telles quelles.

- **S5 ≡ I5 non asserté (section D).** CRMsci 3.2 est incohérent en interne, sa note d'éditeur dit « S5 same as I5 » alors que sa formule FOL écrit `S5(x) ⇔ I1(x)`. Les RDFS officiels ne déclarent aucun `owl:equivalentClass`, en l'état chargeable `S5 ⊑ I1` et `I5 ⊑ I1`, rien de plus. Décision de ne rien asserter, si le SIG CIDOC tranche un jour l'axiome arrivera avec la mise à jour de l'import épinglé.
- **I6 Belief Value sans URI (CRMinf 1.2.1).** La spec affiche « URI : - », le RDFS ne la déclare pas, J5 est donc inutilisable (range I6). Contournement documenté en commentaire dans le pont, typer la valeur de croyance par `P2_has_type → E55` sur le nœud I2, un pattern de repli que la spec CRMinf utilise elle-même. Le vocabulaire de confiance vit dans le thésaurus (`thesaurus-narragora.ttl`), pas dans le pont. Interdit d'inventer une URI locale pour I6 dans le namespace officiel, la migration sera triviale le jour où I6 obtiendra une URI officielle.
- **E59 Primitive Value sans URI (CRM 7.1.3).** Décision CRM-SIG, les valeurs primitives s'interprètent comme `rdfs:Literal`. Même logique que I6, pas d'URI maison, pas de stub.
- **Numérotations sautées.** S16 n'existe pas dans CRMsci 3.2 (numéro sauté). SP5, SP8, SP9 et SP12 n'existent pas en CRMgeo 2.0.1. D4-D6, D15-D28 et D31-D34 n'existent pas en CRMdig 5.0 (D21 et D23 supprimés dès la refonte 4.0). C'est l'état du standard, jamais « compléter » ces numéros.
- **`time:January ≡ owl:Nothing` (OWL-Time officiel).** Le fichier OWL-Time officiel (vérifié byte-identique au dépôt W3C) rend `time:January` insatisfaisable, `hasValue "--01"` (chaîne nue) contre `allValuesFrom xsd:gMonth`. La classe est dépréciée par le W3C lui-même. Aucune instance dans la pile, la cohérence globale reste intacte. Ne pas toucher, c'est un défaut de l'officiel, pas du pont.
- **Dates de version.** CRMgeo 2.0.1 et CRMdig 5.0 portent chacun deux dates officielles (le `versionInfo` et la publication Stable). Le pont cite le `versionInfo` pour les deux, convention unifiée le 15/11, ne pas mélanger les sources.

## Interdits

1. Jamais d'axiome non entailed par les officiels (le contrôle décrit plus bas doit rester N/N).
2. Jamais d'URL d'import non versionnée (dérive silencieuse).
3. Jamais d'URI locale dans un namespace officiel (I6, E59).
4. Jamais co-charger le module NOnt local avec l'.owl NOnt publié (`dlnarratives.eu/narrativeOntology.owl`) ni avec les archives Erlangen du dossier « Narrative ontology ». L'.owl publié embarque une copie du CRM Erlangen (`erlangen-crm.org`), un namespace qui ne fusionne jamais avec `cidoc-crm.org`, soit deux CRM parallèles non fusionnables dans un même raisonneur.
5. Jamais modifier le dossier gelé ni le module NOnt depuis le pont.
6. Jamais éditer sans vérifier que Protégé est fermé (une sauvegarde GUI écraserait l'édition) et toujours relire le fichier sur disque avant de le patcher (l'utilisateur édite dans Protégé entre les sessions).
7. Jamais de `owl:disjointWith`, de cardinalité ou de restriction maison sur les termes officiels (ontology hijacking, le pont ne porte que des subsomptions officielles).
8. Jamais supprimer un stub du bloc 0 sans vérifier qu'aucun axiome ne référence plus l'entité.

## Vérifications après chaque modification

Environnement de travail, un venv dédié pour rdflib (le Python système n'a pas rdflib), le raisonneur **Pellet** (il accepte les datatypes GeoSPARQL, HermiT CLI les refuse) et Java 25 pour les jars Pellet du wheel owlready2.

```python
# 1. parser le pont (zéro erreur)
# 2. charger les locaux (CRM, CRMsci, CRMinf, CRMgeo, CRMdig, GeoSPARQL, WGS84, NOnt)
# 3. fermeture transitive de subClassOf et subPropertyOf (itération jusqu'au point fixe)
# 4. chaque axiome du pont doit être dans la fermeture → N/N, zéro non-entailed
```

Le contrôle d'entailment est central, verdict attendu aujourd'hui **181/181**. Vient ensuite la bijection des réifications, compter les `owl:Axiom` de la section C et les triplets assertés (31 de chaque côté, chaque source, propriété et cible existant dans les deux sens). Puis le banc Pellet sur la pile complète, union rdflib des fichiers avec retrait de tous les `owl:imports` (sinon résolution en ligne et échec), sérialisation RDF/XML, puis `pellet.Pellet consistency`. Verdict attendu **`Consistent: Yes`**. À ne pas confondre, CONSISTENT prouve qu'aucune classe n'est insatisfiable par contradiction d'axiomes, sans rien prouver sur les données (monde ouvert).

```bash
java -Xmx6g -cp "$P/pellet-2.3.1.jar:$P/owlapi-distribution-3.4.3-bin.jar:…" \
  pellet.Pellet consistency pile-merge.rdf
```

Restent l'intégrité du périmètre (checksums et dates de modification, rien hors du dossier de travail ne doit bouger, dossier gelé, imports locaux, module NOnt, thésaurus) et le cas d'un changement de version d'import (re-télécharger la nouvelle version officielle dans les imports locaux, mettre à jour l'URL épinglée et le catalog, re-exécuter toutes les vérifications, les nouveaux liens officiels s'ajoutent, les liens disparus se retirent, l'entailment attrape les deux sens).

??? note "Les inférences attendues, à ne pas « corriger »"

    Une fois la pile chargée et le raisonneur lancé (Pellet dans Protégé), ces résultats surprennent sans être des défauts. Ils sont voulus.

    1. `E1_CRM_Entity = nar:Entity` et `E5_Event = nar:Event` **fusionnés**, équivalences du module NOnt.
    2. Tout `nar:Event` est inféré `S15_Observable_Entity`, via `Event ≡ E5` et la généralisation inverse officielle `E5 ⊑ S15` de CRMsci.
    3. `E13 ⊑ I1`, `E16 ⊑ S4` et `⊑ S21`, `D11 ⊑ S21`, `wgs84:Point ⊑ SP6`, généralisations inverses officielles.
    4. `time:January ≡ owl:Nothing`, défaut officiel OWL-Time.
    5. Le CRM 7.1.3 ne déclare **aucune disjointness** (choix éditorial du standard), aucune contradiction de subsomption ne peut y apparaître. C'est une propriété du standard, pas une limite du contrôle.

## Journal des décisions

| Date | Décision |
|---|---|
| 15/11/2026 | Fusion du pont narratif dans le fichier unique, imports NOnt et OWL-Time, IRI d'ontologie inchangée ([rapport d'intégration](integration-locale/nont.md)) |
| 15/11/2026 | Audit complet (trois sous-agents et contrôles parent), zéro invention, zéro IRI fantôme, Pellet Consistent |
| 15/11/2026 | Couverture symétrique complète des propriétés O et J (option b), 129 stubs, 34 ancres, 6 liens, 18 inverses réifiés |
| 15/11/2026 | Entailment final 181/181, Pellet sur la pile (8 876 triples), Consistent: Yes |
| 25/11/2026 | Module Git v2 importé dans le pont, audit 181/181 + Pellet Consistent sur pile + ABox commits.ttl (32 commits), script de recensement livré (aujourd'hui renommé recenser-commits.py) |

*Toute future décision structurante doit être ajoutée au journal avec sa justification.*
