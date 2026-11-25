---
title: Maintenance du pont
---

# Guide de maintenance du pont `crm_sci_inf_geo_dig_nont_bridge.ttl`

**Destinataires** : tout modèle LLM ou humain chargé de développer ou maintenir cette ontologie.
**Objet** : documenter chaque spécificité du pont et sa justification, pour que toute intervention future soit cohérente avec les décisions déjà prises — sans les re-litiger ni les contredire.

---

## 1. Objet et périmètre

Le fichier `crm_sci_inf_geo_dig_nont_bridge.ttl` (IRI d'ontologie : `http://example.org/ontology/sna-onto-bridge`) est un **pont d'intégration** entre :

- CIDOC CRM base **7.1.3** (classes E, propriétés P)
- CRMsci **3.2** (S, O)
- CRMinf **1.2.1** (I, J)
- CRMgeo **2.0.1** (SP, Q)
- CRMdig **5.0** (D, L)
- le module narratif **NOnt** local (namespace `https://dlnarratives.eu/ontology#`, préfixe `nar:`)
- **OWL-Time** du W3C (`http://www.w3.org/2006/time`)

**Ce que le pont fait** : importer les ontologies officielles (via catalog) et asserter explicitement tous les liens de subsomption qu'elles déclarent entre elles — ancres extension→base, liens inter-extensions, généralisations inverses base→extension — pour que le raisonneur dispose de toute la puissance de la famille CRM dans un seul espace de noms fusionné.

**Ce que le pont ne fait pas** : il ne définit aucune classe métier, aucune propriété métier, aucun axiome d'intégration maison. Ce n'est pas une ontologie de domaine ; c'est une colle officielle.

---

## 2. Doctrine centrale : IRI-only, 100 % officiel

**Règle absolue** : chaque axiome asserté dans le pont doit être **entailed par les fichiers officiels seuls** (fermeture transitive des `rdfs:subClassOf`/`rdfs:subPropertyOf` calculée sur les imports, sans le pont).

- Un axiome présent dans un fichier officiel → il peut (et doit, cf. §7) être asserté dans le pont.
- Un axiome absent des fichiers officiels, même plausible, même documenté dans une spec HTML → **il ne s'asserte pas** (au mieux, il se commente).

Justification : le pont doit rester vérifiable mécaniquement (le contrôle d'entailment est scriptable et donne un verdict binaire), et toute correction future des standards arrive gratuitement avec le bump de l'import épinglé. Un pont 100 % officiel a une maintenance quasi nulle.

**Conséquence pratique** : après toute modification, le contrôle d'entailment doit donner **N/N, zéro non-entailed**. Un seul non-entailed = une invention = échec.

---

## 3. Anatomie du fichier (667 lignes, 947 triples)

| Section | Contenu | Convention |
|---|---|---|
| **En-tête** (l.1-54) | bannière ASCII, statuts, bloc `owl:Ontology` avec les 7 `owl:imports`, `bridge:alignmentStatus` | voir §4 et §5 |
| **0. Declarations** (l.57-…) | stubs de visibilité : 26 classes `crm:`, 65 classes d'extension, 33 Q, 43 L, 77 O, 52 J, stubs GeoSPARQL/WGS84 | voir §6 |
| **A. Ancrages** | chaque classe ET propriété d'extension ancrée sur le CRM base (`subClassOf`/`subPropertyOf`) | statut en commentaire `# official` ou `# derived (via X)` |
| **B. Liens inter-extensions** | CRMsci→CRMinf, CRMdig→CRMsci (classes et propriétés) | statut en commentaire |
| **C. Généralisations inverses** | base→extension, **réifiées** en `owl:Axiom` avec `bridge:alignmentStatus "official-reverse"` | 31 axiomes réifiés |
| **D. Équivalence S5≡I5** | **non assertée** — commentaire only | voir §8.1 |
| **E. Pistes** | équivalences envisagées, non assertées, aide à la réflexion | ne jamais asserter sans preuve officielle |

**Conventions de sérialisation** (à respecter dans toute édition) :
- **ASCII sans accents** dans tout le fichier (convention d'origine ; les accents vivent dans les labels `@fr` des ontologies métier, pas ici).
- **Libellés préfixés du code** : `"E7 Activity"`, `"O8 observed"` — l'officiel dit `"Activity"` sans numéro ; le pont préfixe uniformément pour la lisibilité. Divergence cosmétique assumée (les IRIs sont exacts, c'est ce qui compte).
- Une déclaration par ligne : `crmsci:O8_observed a rdf:Property ; rdfs:label "O8 observed"@en .`
- Typage OWL-compatible : classes `a owl:Class` (l'officiel déclare `rdfs:Class`), propriétés `a rdf:Property` (comme l'officiel). Choix délibéré, pas un défaut.

---

## 4. Le système de statuts `bridge:alignmentStatus`

Annotation d'axiome, portée par une réification `owl:Axiom` (source/property/target) :

| Statut | Signification | Où |
|---|---|---|
| `official` | le lien est **directement asserté** dans le fichier officiel de l'extension | sections A, B (en commentaire `# official`) |
| `derived` | le lien se **déduit par transitivité** des officiels (le chemin est cité : `# derived (via S20)`) | sections A, B (en commentaire) |
| `official-reverse` | généralisation **base→extension** déclarée par l'extension elle-même (ex. CRMsci 3.2 déclare `E5 ⊑ S15`) | section C, **réifiée** |
| `proposed` | choix de modélisation à valider — **aucun n'existe actuellement dans le pont** | — |

Règles :
- Les axiomes des sections A et B portent leur statut **en commentaire** (pas de réification) ; seuls ceux de la section C sont réifiés. C'est le plan d'origine, ne pas « harmoniser ».
- Un statut `derived` doit toujours citer un chemin vérifiable dans les officiels ; un `official` doit être un lien direct.
- La réification section C suit exactement ce pattern (une ligne triplet + une ligne axiome) :
```turtle
crm:E5_Event rdfs:subClassOf crmsci:S15_Observable_Entity .
[] a owl:Axiom ; owl:annotatedSource crm:E5_Event ; owl:annotatedProperty rdfs:subClassOf ; owl:annotatedTarget crmsci:S15_Observable_Entity ; bridge:alignmentStatus "official-reverse" .
```
- **Bijection obligatoire** : chaque triplet C a son axiome réifié, chaque axiome a son triplet. Un comptage des deux sens doit être égal.

---

## 5. Stratégie d'imports

### 5.1 URLs versionnées épinglées — JAMAIS d'URL non versionnée

```turtle
owl:imports <http://www.cidoc-crm.org/cidoc-crm/7.1.3/> ,
            <http://www.cidoc-crm.org/extensions/crmsci/3.2/> ,
            <http://www.cidoc-crm.org/extensions/crminf/1.2.1/> ,
            <http://www.cidoc-crm.org/extensions/crmgeo/2.0.1/> ,
            <http://www.cidoc-crm.org/extensions/crmdig/5.0/> ,
            <https://dlnarratives.eu/ontology> ,
            <http://www.w3.org/2006/time> .
```

Justification : les URLs non versionnées servent « la dernière version officielle » et **dérivent silencieusement** à la prochaine publication. Un bump de version est une décision explicite (changer l'URL + re-vérifier l'entailment), jamais un effet de bord du serveur.

### 5.2 Résolution par catalog — une seule copie physique du CRM

`catalog-v001.xml` (même dossier) résout **tous** les imports vers `Imports locaux/` :
- les 5 extensions + CRM 7.1.3 → copies locales officielles ;
- `https://dlnarratives.eu/ontology` → `../Narrative ontology/narrative-ontology.owl` (**référence en lecture**, pas de copie : une seule vérité du module) ;
- l'URL gitlab du CRM **7.1.1** que le module NOnt importe lui-même → **la copie locale CRM 7.1.3** (les IRIs de classes coexistent ; une seule copie physique du CRM se charge) ;
- `http://www.w3.org/2006/time` (+ variante `#`) → `Imports locaux/OWL-Time_v2026.ttl` ;
- les imports imbriqués : CRMgeo → GeoSPARQL 1.1 + WGS84 1.22 ; CRMdig → CRM 7.1.3 + CRMsci 3.2 (déjà locaux).

**Pièges catalog** :
- les espaces des chemins sont encodés `%20` dans l' attribut `uri` (le parseur XML Catalog de Protégé rejette TOUT le catalog sur un espace brut — incident du 15/11, corrigé ; `catalog-backup-0.xml` est la trace du catalog cassé, à ne pas restaurer) ;
- décoder les `%20` avant tout `os.path.exists` programmatique ;
- après tout déplacement/renommage de fichier, vérifier **tous** les catalogs de l'arborescence (une entrée stale fait retomber Protégé sur le web — pour NOnt, ça téléchargerait l'.owl publié avec son CRM Erlangen embarqué : interdit, cf. §10).

### 5.3 Intégration narratif : coexistence d'IRIs, zéro axiome

Le module NOnt local partage ses 12 IRIs CRM avec le CRM 7.1.3 officiel (E1, E2, E4, E5, E33, E36, E39, E53, E73, E89, E90, P129) et porte lui-même `Entity ≡ E1`, `Event ≡ E5`, `after ≡ time:after`, `before ≡ time:before`. Le pont n'asserte **rien** de narratif : l'intégration opère par la fusion automatique des IRIs identiques au chargement. OWL-Time est importé pour donner un référent aux équivalences after/before du module.

---

## 6. Le bloc 0 (stubs de visibilité) — règle de complétude

Promesse du bloc 0 (commentaire l.58) : **toutes les entités utilisées par les axiomes du pont restent visibles même si un import échoue**.

Règle systématique (option b, 15/11/2026) : le pont stubble **tout ce qu'il référence** —
- 26 classes `crm:` cibles d'ancres (dont E4, E22, E29, E31, E52, E65, E73, E92 ajoutées le 15/11) ;
- toutes les classes d'extension sujettes d'axiomes (65) ;
- **toutes** les propriétés des extensions : 33 Q (CRMgeo), 43 L (CRMdig), **77 O (CRMsci), 52 J (CRMinf)** ;
- les 3 stubs externes cibles de CRMgeo (GeoSPARQL `Feature`/`Geometry`, WGS84 `Point`).

Un stub = `a owl:Class`/`a rdf:Property` + `rdfs:label` préfixé du code. Rien d'autre (pas de domain/range : ils arrivent avec l'import).

---

## 7. L'option b (15/11/2026) — couverture symétrique complète

**Décision** : le pont asserte **tout ce que les officiels déclarent**, classes ET propriétés, dans les deux sens. Historique : le pont d'origine n'ancrait que les classes et les propriétés Q/L — les O/J manquaient parce que le milestone 1 n'avait pas de propriétés dans son périmètre (accident d'historique, pas une décision). L'utilisateur a tranché pour la couverture complète (« carré et robuste »).

Chiffres exacts de l'option b :
- **129 stubs** au bloc 0 : 77 O + 52 J (libellés officiels, préfixés du code) ;
- **34 ancres** O/J→P en section A (`# official`) — dont J2/J2i qui ont chacune **3** super-propriétés officielles (P175, P175i, P185) : c'est l'officiel, ne pas « simplifier » ;
- **6 liens** O→J en section B (O37/O38/O40 → J33/J30/J28 et inverses) ;
- **18 généralisations inverses** P→O en section C, réifiées `official-reverse` (P31→O18, P39→O24+O8, P40→O16+O39, P46→O25, P108→O17, P112→O1, P156→O15 + inverses) — dont P39 et P40 qui pointent vers **deux** O différents chacune : officiel, asserter les deux.

Arithmétique de référence (pour vérifier une future édition) : 947 triples au total ; 90 `subClassOf` + 91 `subPropertyOf` = **181 axiomes d'alignement** ; 31 réifications section C (13 classes + 18 propriétés).

---

## 8. Anomalies officielles — décisions documentées, NE PAS « corriger »

### 8.1 S5 ≡ I5 non asserté (section D)
CRMsci 3.2 est **incohérent en interne** : sa note d'éditeur dit « S5 same as I5 », sa formule FOL écrit `S5(x) ⇔ I1(x)`. Les RDFS officiels ne déclarent **aucun** `owl:equivalentClass` : en l'état chargeable, `S5 ⊑ I1` et `I5 ⊑ I1`, rien de plus. Décision : ne rien asserter ; si le SIG CIDOC tranche un jour, l'axiome arrivera avec le bump de l'import.

### 8.2 I6 Belief Value sans URI (CRMinf 1.2.1)
La spec affiche « URI: - », le RDFS ne la déclare pas. Conséquences : J5 inutilisable (range I6). **Contournement documenté** (commentaire l.238-262 du pont) : typer la valeur de croyance par `P2_has_type → E55` sur le nœud I2 — pattern de repli que la spec CRMinf utilise elle-même (« Pers.Comm »). Le vocabulaire de confiance vit dans les thésaurus (`Thesaurus/thesaurus-narrative.ttl`, `thesaurus-sna-ant.ttl`), **pas dans le pont**. **Interdit** : inventer une URI locale pour I6 dans le namespace officiel. Migration triviale prévue le jour où I6 obtient une URI officielle.

### 8.3 E59 Primitive Value sans URI (CRM 7.1.3)
Décision CRM-SIG : les valeurs primitives sont interprétées comme `rdfs:Literal`. Même logique qu'I6 : pas d'URI maison, pas de stub.

### 8.4 Numérotations sautées — l'état du standard, pas des trous
- **S16 n'existe pas** dans CRMsci 3.2 (numéro sauté) ;
- **SP5, SP8, SP9, SP12** n'existent pas en CRMgeo 2.0.1 ;
- **D4-D6, D15-D28, D31-D34** n'existent pas en CRMdig 5.0 (D21/D23 supprimés dès la refonte 4.0).

Ne jamais « compléter » ces numéros.

### 8.5 `time:January ≡ owl:Nothing` (OWL-Time officiel)
Le fichier OWL-Time officiel (vérifié byte-identique au dépôt W3C, `w3c/sdw-time` gh-pages `rdf/time.ttl`) rend `time:January` insatisfais : `hasValue "--01"` (chaîne nue) contre `allValuesFrom xsd:gMonth` sur `:month`. La classe est **dépréciée par le W3C lui-même**. Aucune instance dans la pile → cohérence globale intacte. **Ne pas toucher** : c'est un défaut de l'officiel, pas du pont.

### 8.6 Dates de version : source unique = `versionInfo` du fichier importé
CRMgeo 2.0.1 : `versionInfo` « May, 2026 », publication Stable « September 2026 » (fm_releases). CRMdig 5.0 : `versionInfo` « October, 2025 », publication Stable « March 2026 ». Les deux dates coexistent officiellement ; le pont cite **le `versionInfo`** pour les deux (convention unifiée le 15/11). Ne pas mélanger les sources.

---

## 9. Conventions de dossiers (doctrine milestone)

- `Base_Sci_Inf - Ontology/` → `Base_Sci_Inf_Geo - Ontology/` → `Base_Sci_Inf_Geo_Dig - Ontology/` → **`Base_Sci_Inf_Geo_Dig_Nar - Ontology/`** : un dossier par milestone, chacun créé par `cp -a` du précédent.
- **Un dossier audité et gelé ne se retouche plus** : le travail continue dans une COPIE. Le dossier `_Dig` (sans `_Nar`) est gelé, lecture seule.
- **Un seul fichier d'ontologie par dossier** (le pont) ; les versions antérieures ne vivent pas ici.
- Le module NOnt vit dans `Narrative ontology/` (une seule vérité, référencé en lecture par le catalog) ; ses archives Erlangen et anciens fichiers de ce dossier sont **consultation only, jamais co-chargés** (cf. §10).
- `Imports locaux/` ne contient QUE des copies officielles (fidélité vérifiée par checksums/parse lors de l'audit du 15/11).

---

## 10. Interdits absolus

1. **Jamais d'axiome non entailed par les officiels** (le contrôle §11 doit rester N/N).
2. **Jamais d'URL d'import non versionnée** (dérive silencieuse).
3. **Jamais d'URI locale dans un namespace officiel** (I6, E59 — cf. §8.2/§8.3).
4. **Jamais co-charger** le module NOnt local avec l'.owl NOnt publié (`dlnarratives.eu/narrativeOntology.owl`) ou les archives Erlangen du dossier `Narrative ontology/` : l'.owl publié embarque une copie du CRM Erlangen (`erlangen-crm.org`), namespace qui **ne fusionne jamais** avec `cidoc-crm.org` — deux CRM parallèles non-merging dans un même reasoner.
5. **Jamais modifier le dossier gelé** `Base_Sci_Inf_Geo_Dig - Ontology/` ni le module `narrative-ontology.owl` depuis le pont.
6. **Jamais éditer sans vérifier que Protégé est fermé** (une sauvegarde GUI écraserait l'édition ; inversement, toujours re-lire le fichier sur disque — l'utilisateur édite dans Protégé entre les sessions).
7. **Jamais de `owl:disjointWith`, cardinalité ou restriction maison sur les termes officiels** (ontology hijacking : le pont ne porte QUE des subsomptions officielles).
8. **Jamais supprimer un stub du bloc 0 sans vérifier** qu'aucun axiome ne référence plus l'entité.

---

## 11. Procédures de vérification (à exécuter après CHAQUE modification)

Environnement : Python avec rdflib = `/home/bremonni/venvs/enquete-eau/bin/python` (le python système n'a pas rdflib). Reasoner de référence : **Pellet** (accepte les datatypes GeoSPARQL ; HermiT CLI les refuse). Java 25 requis pour les jars Pellet du wheel owlready2.

### 11.1 Parse + entailment (le contrôle central)
```python
# 1. parser le pont (zéro erreur)
# 2. charger les 7 officiels locaux (CRM, CRMsci, CRMinf, CRMgeo, CRMdig, GeoSPARQL, WGS84)
# 3. fermeture transitive de subClassOf et subPropertyOf (itération jusqu'au point fixe)
# 4. chaque axiome du pont doit être dans la fermeture → N/N, zéro non-entailed
```
Verdict attendu aujourd'hui : **181/181**.

### 11.2 Bijection des réifications
Compter les `owl:Axiom` de la section C et les triplets assertés : **31 = 31** ; chaque (source, property, target) doit exister dans les deux sens.

### 11.3 Banc Pellet sur la pile complète
```bash
# merge rdflib des 10 fichiers (pont + 8 imports locaux + module NOnt),
# STRIP de TOUS les owl:imports (sinon résolution online → HTML → crash),
# sérialisation RDF/XML, puis :
java -Xmx6g -cp "$P/pellet-2.3.1.jar:$P/owlapi-distribution-3.4.3-bin.jar:…" \
  pellet.Pellet consistency pile-merge.rdf
# $P = /home/bremonni/miniconda3/lib/python3.13/site-packages/owlready2/pellet (21 jars)
```
Verdict attendu : **`Consistent: Yes`**. Ne pas confondre : CONSISTENT prouve qu'aucune classe n'est insatisfiable par contradiction d'axiomes ; ça ne prouve rien sur l'ABox (monde ouvert).

### 11.4 Intégrité du périmètre
Checksums/mtimes : rien hors du dossier de travail ne doit bouger (dossier gelé, `Imports locaux/`, module NOnt, thésaurus).

### 11.5 Après un bump de version d'import
Re-télécharger la nouvelle version officielle dans `Imports locaux/`, mettre à jour l'URL épinglée + le catalog, re-exécuter 11.1→11.4. Les nouveaux liens officiels doivent être ajoutés (complétude), les liens disparus retirés — l'entailment check attrape les deux sens.

---

## 12. Inférences attendues — correctes, à NE PAS « corriger »

Une fois la pile chargée et le reasoner lancé (Pellet dans Protégé) :

1. `E1_CRM_Entity = nar:Entity` et `E5_Event = nar:Event` **fusionnés** (équivalences du module NOnt) ;
2. tout `nar:Event` est inféré `S15_Observable_Entity` (via `Event ≡ E5` + la généralisation inverse officielle `E5 ⊑ S15` de CRMsci) — **voulu** ;
3. `E13 ⊑ I1`, `E16 ⊑ S4` et `⊑ S21`, `D11 ⊑ S21`, `wgs84:Point ⊑ SP6` — généralisations inverses officielles ;
4. `time:January ≡ owl:Nothing` (défaut officiel OWL-Time, cf. §8.5) ;
5. le CRM 7.1.3 ne déclare **zéro disjointness** (choix éditorial du standard) : aucune contradiction de subsomption ne peut jamais y apparaître — c'est une propriété du standard, pas une limite du contrôle.

---

## 13. Historique des décisions (journal)

| Date | Décision | Réf. |
|---|---|---|
| 15/11/2026 | Fusion du pont narratif dans le fichier unique ; imports NOnt + OWL-Time ; IRI d'ontologie inchangée | Rapport d'intégration |
| 15/11/2026 | Audit complet (3 sous-agents + contrôles parent) : zéro invention, zéro IRI fantôme, Pellet Consistent | §11 |
| 15/11/2026 | Points 1-6 : bannière NOnt, l.16 coexistence d'IRIs, sections A et B, dates versionInfo unifiées, ancre `D30 ⊑ E65`, 8 stubs classes CRM | — |
| 15/11/2026 | **Option b** : couverture symétrique complète des propriétés O/J (129 stubs, 34 ancres, 6 liens, 18 inverses réifiés) | §7 |
| 15/11/2026 | Entailment final 181/181 ; Pellet pile (8 876 triples) : Consistent: Yes | §11 |

*Document écrit le 15/11/2026 après l'audit complet et l'application de l'option b. Toute future décision structurante doit être ajoutée au journal (§13) avec sa justification.*
