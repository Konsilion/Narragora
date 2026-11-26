# NOnt - Narrative : raconter, de façon formelle

La *Narrative Ontology* (NOnt) du projet DL Narratives (dlnarratives.eu)[^onto-nont] formalise les concepts de la narratologie sur le socle du CIDOC CRM. Elle vit sur le socle assemblé par le [bridge ontologique](bridge-ontologic.md). Narragora en maintient un **module local** (`narrative-ontology.ttl` dans les imports locaux), qui reprend les classes et propriétés de la NOnt publiée, les ré-ancre sur CRM 7.1.x et documente chaque décision dans les commentaires du fichier.

## Une copie locale ancrée sur le CRM

**Deux équivalences structurent le module** :

- `Event ≡ E5_Event`. L'atome du récit est l'événement du CRM, exactement comme dans la NOnt publiée.
- `Entity ≡ E1_CRM_Entity`. La racine du module est un alias pur de l'entité CRM, elle aussi comme dans la NOnt publiée. Ces deux équivalences rendent le module et le CRM mutuellement traversables. Ce qui est saisi côté récit est un événement côté patrimoine, sans duplication.

## Classes narratives et ordres du récit

**Les classes narratives** : `Narrative` (⊑ E73, la mise en récit, avec `hasText`, `isAboutCountry` → E53, `isAboutLAU`), `Fabula` (⊑ E4_Period, la suite des événements dans leur ordre chronologique), `Narration` (⊑ E89, l'œuvre qui raconte, distincte du récit et de l'histoire), `Event` (déjà vu), `Entity`, et deux classes de réification : `ActorWithRole` (le couple acteur-rôle, un événement relie par `hadParticipant` un ActorWithRole, qui pointe l'acteur E39 par `hasSubject` et son rôle par `hasRole` vers la classe `Role`), et `Proposition` (le triplet réifié sujet-prédicat-objet).

**Les ordres du récit.** Deux propriétés sur `Event` portent la structure temporelle du récit :

- `causallyDependsOn` (Event → Event) : la chaîne causale, c'est-à-dire l'ordre de l'histoire (la *fabula*) ;
- `isPresentedBefore` (Event → Event) : l'ordre de la présentation, celui du discours[^onto-genette].

Un récit peut raconter la fin avant le début (analepse), un entretien peut rapporter les faits dans le désordre du souvenir. Les deux ordres coexistent sur les mêmes événements, et l'écart entre eux est lui-même une information narrative (rubrique Fabula de l'analyse).

## Propositions, sources et croyances

**Sourcer chaque affirmation par la proposition.** Chaque affirmation du récit devient un nœud du graphe, articulé en trois propriétés :

- `propSubject` (range Event) : l'événement dont il est question. C'est un choix délibéré des auteurs de la NOnt, qui ancre chaque proposition dans la trame événementielle, même une relation entre deux personnes se disant à travers l'événement qui la manifeste ;
- `propPredicate` (range `owl:ObjectProperty`) : la propriété du modèle qui est affirmée, la propriété elle-même citée comme valeur ;
- `propObject` (range Entity) : ce qui est affirmé, une personne, un lieu, un objet.

« La réunion publique du 12 mars a eu pour participant l'association R » s'enregistre ainsi comme une proposition, non comme un fait. Le graphe note qu'un énoncé est fait à propos d'un événement, et où le vérifier, il ne l'affirme pas comme vrai.

!!! info "L'ancrage matériel : le fragment, quel que soit le média"

    Toute proposition s'ancre dans une source : `hasSource` (E73 → Entity), `hasReference` (E90 → E90, la référence de citation) et surtout le **fragment** (`hasFragment`, E73 → MediaFragment, localisé par `hasLocator` en syntaxe W3C Media Fragments : `#char=` selon la RFC 5147 pour le texte, `#xywh=` pour une zone d'image, `#t=` pour une plage audio ou vidéo)[^onto-mediafrag]. Le module étend ainsi l'ancrage textuel de la NOnt publiée (`hasTextFragment`, retiré du module) à **quatre classes symétriques** : `TextFragment` (⊑ E33), `ImageFragment` (⊑ E36), `AudioFragment` et `VideoFragment` (sans ancrage CRM dédié), toutes sous `MediaFragment` ⊑ E73. Le type de média vit dans la classe du fragment, pas dans des propriétés propres à chaque média.

**Les croyances.** `holdsBelief` (E39 → E2) relie un acteur à ce qu'il tient pour vrai. Le champ « qui croit quoi » est approfondi par CRMinf (I2 Belief, J4), que le module et le pont relaient (J5 *holds to be* étant inutilisable faute d'IRI pour I6, le contournement par P2/E55 est documenté dans [CIDOC CRM et extensions](cidoc-crm.md)).

## Publication, chargement, temps du récit

**Publication et chargement.** Le fichier NOnt est publié en accès libre sur [`konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl`](https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/narrative-ontology.ttl) et importé par le pont via son IRI. Dans Protégé, le catalog local résout ses imports (dont le CRM 7.1.1 du GitLab FORTH historique) sur les copies locales des versions épinglées, si bien qu'une seule copie physique du CRM (7.1.3) se charge.

**OWL-Time.** Le module déclare `after` ≡ `time:after` et `before` ≡ `time:before`, alignées sur la documentation courante de la NOnt. Ces propriétés, de signature Instant → Instant, fondent le raisonnement temporel (relations d'Allen) sur les instants du récit. Leur versionInfo dit l'état connu. Aucune inférence ne traverse ce volet tant qu'aucune donnée ne l'utilise, ce qui se traduit visuellement par un cluster isolé dans les visualisateurs (WebVOWL). C'est un état officiel assumé, non corrigé localement.

[^onto-nont]: Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. OASIcs, 7th Workshop on Computational Models of Narrative (CMN 2016). [DOI: 10.4230/OASIcs.CMN.2016.4](https://doi.org/10.4230/OASIcs.CMN.2016.4). Documentation du modèle : [dlnarratives.eu/ontology.html](https://dlnarratives.eu/ontology.html).

[^onto-genette]: Genette, G. (1972). *Figures III*. Seuil.

[^onto-mediafrag]: *Media Fragments URI 1.0*. W3C. [w3.org/TR/media-frags](https://www.w3.org/TR/media-frags/) ; *RFC 5147, URI Fragment Identifiers for the text/plain Media Type*. IETF. [rfc-editor.org/rfc/rfc5147](https://www.rfc-editor.org/rfc/rfc5147)
