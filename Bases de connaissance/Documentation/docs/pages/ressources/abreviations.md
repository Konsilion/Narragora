<!-- Glossaire des abréviations — auto-appelé sur chaque page via pymdownx.snippets (auto_append).
     Chaque *[CODE] : devient une infobulle au survol dans toutes les pages du site. -->

<!-- Classes et propriétés CIDOC CRM (ISO 21127) -->

*[E1]: CRM Entity (l'entité racine du CIDOC CRM, toute chose que le modèle peut décrire)
*[E2]: Temporal Entity (l'entité temporelle, tout phénomène qui se déroule dans le temps (I2 Belief s'y ancre, d'où le holdsBelief E39 → E2 du module))
*[E5]: Event (l'événement, nœud daté et situé auquel le reste du graphe s'accroche (pivot du CIDOC CRM))
*[E7]: Activity (l'activité, tout acte produit ou mené par un acteur)
*[E11]: Modification (la modification d'une chose matérielle existante)
*[E13]: Attribute Assignment (l'attribution d'attribut, porter qu'une chose a telle propriété devient un acte, avec son auteur (P14) et son moment (P4). Pivot de la convention « toute assertion est signée »)
*[E16]: Measurement (la mesure d'une chose matérielle)
*[E29]: Design or Procedure (le plan ou la procédure, les règles suivies pour produire une chose)
*[E33]: Linguistic Object (l'objet linguistique, un contenu en langage naturel (texte))
*[E36]: Visual Item (l'item visuel, un contenu visuel (image, figure))
*[E39]: Actor (l'acteur, personne ou groupe, humain, qui participe aux événements)
*[E53]: Place (le lieu, l'étendue spatiale des choses et des événements)
*[E55]: Type (le type, vocabulaire ouvert pour classifier les entités (le thésaurus de l'enquête s'y branche par P2 has type))
*[E65]: Creation (la création, événement par lequel une œuvre ou un objet naît)
*[E73]: Information Object (l'objet informationnel, contenu identifiable indépendamment de son support)
*[E89]: Propositional Object (l'objet propositionnel, ce qui porte un contenu de proposition (le concept du NOnt s'y ancre))
*[E90]: Symbolic Object (l'objet symbolique, représentation symbolique (texte, image, code))
*[E92]: Spacetime Volume (le volume spatiotemporel, étendue à la fois spatiale et temporelle)

<!-- Propriétés CIDOC CRM -->

*[P2]: has type (a pour type, classe l'entité dans le thésaurus (via E55))
*[P4]: has time-span (quand, la période couverte par l'événement (la vague d'enquête pour un E13))
*[P9]: consists of (comprend, l'emboîtement d'une période dans une autre, une vague fait partie de l'enquête (le module Git emploie l'inverse P9i, transitif et asymétrique))
*[P12]: occurred in the presence of (a eu lieu en présence de, ce qui était présent quand l'événement est advenu)
*[P14]: carried out by (qui, l'acteur qui a réalisé l'activité (la « signature » de l'assertion E13))
*[P16]: used specific object (a mobilisé, la chose concrète employée dans l'activité)
*[P17]: was motivated by (a été motivé par, ce qui a déclenché l'activité)
*[P94]: has created (a créé, ce que l'événement de création a produit)
*[P128]: carries (porte, ce qu'un support (fichier, papier) porte comme contenu symbolique)
*[P129]: is about (porte sur, le sujet d'un objet propositionnel)
*[P134]: continued (a continué, la suite intentionnelle d'une activité E7 par une autre, du merge vers ses commits parents)
*[P140]: assigned attribute to (a attribué un attribut à, ce que l'acte E13 qualifie)
*[P141]: assigned (a assigné, la valeur assignée par l'acte E13)
*[P175]: starts before or with the start of (commence avant ou avec, la relation temporelle entre deux time-spans)
*[P177]: assigned property of type (a assigné une propriété de type, le type de propriété visé par l'attribution E13)
*[P185]: ends before the end of (finit avant la fin de, la relation temporelle entre deux time-spans)

<!-- CRMinf — le modèle de l'argumentation -->

*[I1]: Argumentation (l'acte d'argumenter. Toute attribution E13 en est un cas par généralisation inverse officielle)
*[I2]: Belief (la croyance d'un acteur, ce qu'il tient pour vrai)
*[I4]: Proposition Set (l'ensemble de propositions, le contenu propositionnel)
*[I5]: Inference Making (l'inférence, tirer une conclusion à partir de prémisses (équivalente à S5 de CRMsci))
*[I6]: Belief Value (la valeur de confiance portée sur une croyance (sans IRI officielle en 1.2.1, contournement local documenté))
*[I7]: Belief Adoption (l'adoption de croyance, un acteur adopte comme vraies des propositions tirées d'un objet informationnel)
*[I17]: One-Proposition Set (l'ensemble-monoproposition, le cas particulier de I4 à une seule proposition)

*[J1]: used as premise (a utilisé comme prémisse)
*[J2]: concluded that (a conclu que)
*[J4]: that (la proposition tenue pour vraie, dans une croyance I2)
*[J5]: holds to be (tient pour, la valeur (vrai/faux) accordée à la proposition)
*[J7]: is based on evidence from (repose sur la preuve de)
*[J18]: assumed provenance (provenance supposée)
*[J20]: is about the provenance of (porte sur la provenance de)

<!-- CRMsci — l'observation scientifique -->

*[S4]: Single Observation (l'observation ponctuelle, observer, c'est déjà attribuer (⊑ E13))
*[S5]: Inference Making (l'inférence scientifique (équivalente à I5 de CRMinf))
*[S15]: Observable Entity (l'entité observable, tout ce qui peut être observé. Tout E5 Event en est par généralisation inverse officielle)
*[S21]: Measurement (la mesure, l'acte de mesurer (⊑ E7))

*[O8]: observed (a observé, l'entité observée (⊑ P140))
*[O9]: observed property type (le type de propriété observée (⊑ P177))
*[O16]: observed value (la valeur observée (⊑ P141))
*[O19]: encountered object (l'objet rencontré (⊑ P12))
*[O31]: has validity time-span (la période de validité de l'observation (⊑ P4))

<!-- CRMgeo — le géoréférencement -->

*[SP1]: Phenomenal Spacetime Volume (le volume spatiotemporel phénoménal, l'étendue réelle qu'une chose a occupée (⊑ E92))
*[SP2]: Phenomenal Place (le lieu phénoménal, l'étendue spatiale réelle qu'une chose a occupée, sur terre et dans le temps (⊑ E53))
*[SP3]: Reference Space (l'espace de référence, le cadre de coordonnées (⊑ E1))
*[SP4]: Spatial Coordinate Reference System (le système de référence spatial (ex. WGS84) (⊑ E29))
*[SP6]: Declarative Place (le lieu déclaratif, la géométrie saisie chiffrément, ex. un polygone dans un SIG (⊑ E53 et geosparql:Geometry))
*[SP7]: Declarative Spacetime Volume (le volume spatiotemporel déclaratif, la version chiffrée de SP1)

*[Q4]: has spatial projection (la projection spatiale du volume spatiotemporel)
*[Q11]: approximates place (approxime le lieu, combien la géométrie déclarative s'approche du lieu réel)

<!-- CRMdig — la chaîne numérique -->

*[D1]: Digital Object (l'objet numérique, fichier ou donnée (⊑ E73))
*[D3]: Formal Derivation (la dérivation formelle, un calcul reproductible qui produit un objet numérique (⊑ E7))
*[D7]: Digital Machine Event (tout événement advenu sur machine (⊑ E11 et E65))
*[D8]: Digital Device (l'appareil numérique, ordinateur, serveur, capteur)
*[D10]: Software Execution (l'exécution d'un logiciel)
*[D11]: Digital Measurement Event (l'événement de mesure numérique (⊑ S21))
*[D12]: Data Transfer Event (l'événement de transfert de données)
*[D13]: Digital Information Carrier (le support d'information numérique)
*[D14]: Software (le logiciel)
*[D29]: Annotation Object (l'objet d'annotation humaine)
*[D30]: Annotation Event (l'événement d'annotation humaine)
*[D35]: Area (la zone délimitée dans une image)

*[L10]: had input (avait pour entrée, ce que le processus consomme (⊑ P16))
*[L11]: had output (avait pour sortie, ce que le processus a créé (⊑ P94))
*[L19]: stores (stocke, ce qu'un support numérique porte (⊑ P128))
*[L23]: used software or firmware (a utilisé le logiciel ou micrologiciel (⊑ P16))
*[L43]: annotates (annote (⊑ P129))

<!-- Standards et organismes -->

*[ANT]: Actor-Network Theory (théorie de l'acteur-réseau (Latour, Callon, Akrich))
*[CIDOC]: Comité international pour la documentation du patrimoine culturel (ICOM)
*[CRM]: CIDOC Conceptual Reference Model (le modèle conceptuel de référence, norme ISO 21127:2023)
*[CRMinf]: l'extension argumentation du CIDOC CRM (le modèle de l'argumentation (version 1.2.1))
*[CRMsci]: l'extension observation scientifique du CIDOC CRM (version 3.2)
*[CRMgeo]: l'extension géoréférencement du CIDOC CRM qui fait le pont vers GeoSPARQL (version 2.0.1)
*[CRMdig]: l'extension traçabilité numérique du CIDOC CRM (version 5.0)
*[SNA]: Social Network Analysis (analyse de réseaux sociaux)
*[IRI]: Internationalized Resource Identifier (l'adresse unique identifiant chaque élément du modèle, qui le rend interopérable)
*[URI]: Uniform Resource Identifier (l'adresse d'une ressource. Un IRI est un URI étendu aux alphabets internationaux)
*[URL]: Uniform Resource Locator (l'adresse d'une ressource sur le web)
*[RDF]: Resource Description Framework (le langage normalisé du W3C en lequel tout triplet s'écrit)
*[SPARQL]: le langage de requête du W3C pour interroger un graphe RDF
*[OWL]: Web Ontology Language (le langage du W3C pour écrire des ontologies formelles)
*[GeoSPARQL]: le standard de l'OGC pour représenter et interroger des données géographiques en RDF
*[OWL-Time]: l'ontologie du W3C pour les instants temporels et les relations d'Allen
*[W3C]: World Wide Web Consortium (l'organisme de normalisation du web)
*[ISO]: International Organization for Standardization
*[ICOM]: International Council of Museums (Conseil international des musées)
*[OGC]: Open Geospatial Consortium (le consortium des standards géomatiques)
*[WGS84]: World Geodetic System 1984 (le système géodésique des coordonnées GPS)
*[NOnt]: Narrative Ontology (le module narratif dlnarratives.eu (la Narrative Ontology de Narragora))
*[IA]: Intelligence artificielle
*[LLM]: Large Language Model (grand modèle de langage)
*[API]: Application Programming Interface (l'interface par laquelle un programme accède au service d'un autre)
*[API REST]: interface REST (l'interface web standard par requêtes HTTP)

<!-- Passerelles sémantiques — interdisciplinarité : chaque champ garde son terme,
     les termes-sœurs apparaissent en survol -->
<!-- (matériau ← → inscription ← → énoncé : trois registres d'une même matière) -->

*[Matériel de recherche]: collecte (le matériau, ce que les démarches d'enquête produisent. Dans Narragora, sa trace se conserve en inscriptions, lues au peuplement comme énoncés)
*[matériau]: ce que les démarches de collecte produisent, indissociable de son contexte d'obtention (dit inscription dans le graphe de Narragora, dit énoncé au peuplement)
*[Inscription]: dispositif (la trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule, ancrée dans le graphe par ses chunks. Dit matériau au niveau de la collecte, lu comme énoncé au peuplement)
*[inscription]: la trace écrite ou matérielle qui fixe et fait circuler une position, un cadrage ou un compromis. Le matériau formalisé de la collecte, cité par chunks au peuplement
*[Énoncé]: peuplement (une phrase, un paragraphe, un compte rendu, une note de terrain, l'unité de saisie de la grille de peuplement, décomposée en propositions portées par des assertions ancrées dans des inscriptions. Le matériau de la collecte, au moment d'être peuplé)
*[énoncé]: l'unité de saisie du peuplement, décomposée en propositions, chacune portée par une assertion, item de la bibliothèque Zotero lié à ses chunks d'inscription (le matériau de la collecte, au moment de son traitement)

<!-- Plateformes de Narragora -->
