# Glossaire

Le glossaire rassemble le vocabulaire de Narragora, les notions de l'enquête (théorie de l'acteur-réseau), celles du graphe de connaissances (CIDOC CRM, module narratif) et celles de la méthode (grille de peuplement, vagues). Les entrées sont classées par ordre alphabétique. Chaque terme est employé et défini par les pages de Narragora, auxquelles l'entrée renvoie.

## A

- **Actant.** Toute entité du graphe (tout individu de l'ontologie) qui a un effet dans le social, humaine ou non-humaine, analysée dans les mêmes termes selon la symétrie généralisée[^ant-traduction]. Les personnes et organisations (les acteurs) sont les actants humains. Voir **Acteur**, **Actants non-humains** et **Symétrie généralisée** ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Actants non-humains.** Rapports, cartes, dispositifs sont des nœuds à part entière, selon le principe de symétrie exposé dans la [théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md). Saisir un rapport comme nœud, et non comme simple source, revient à lui donner une position dans la controverse. Un rapport peut être un point de passage obligé, l'objet d'une dispute ou le support d'un ralliement.

- **Acteur.** Dans Narragora, toute personne ou organisation engagée dans l'enquête. Les acteurs sont les actants humains, que le concept d'actant englobe ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Acteur-réseau (théorie de l'–, ANT).** Voir [théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md).

- **Assertion (acte d').** Toute affirmation portée par le graphe (toute proposition sur une relation entre deux entités) est un nœud **E13 Attribute Assignment** *signé*, avec *P14 carried out by* (qui dit ça ?) et *P4 has time-span* (quand ?). Il n'existe pas de triplet sémantique « nu ». Toute arête est portée par un acte. Le graphe ne stocke jamais du vrai ou du faux, mais des actes d'assertion, un même énoncé devient davantage un fait ou davantage une fiction selon le rapport des forces entre ceux qui le reprennent[^ant-latour2004] ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Assertion (item).** L'affirmation atomique de la narration, matérialisée dans la bibliothèque Zotero par un item « document » de la sous-collection « Assertions » (titre « Assertion N »), qui porte la phrase atomique dans son champ `extra` et sa localisation dans sa note enfant, avec les chips qui renvoient à ses chunks. Une assertion sans chunk n'est pas citable, et c'est elle, jamais le chunk, que la narration cite ([Mener la vague d'enquête](../tutoriel/mener-vague-enquete.md), [Peupler l'ontologie](../tutoriel/peupler-ontologie.md)).

- **Assistant IA de cartographie des controverses.** L'identité de Narragora : il cartographie les controverses d'un territoire traversé par une thématique, et gère pour cela de la connaissance (ontologie, RAG, graphe peuplé). Voir **Cartographie des controverses** ([la démarche](../dispositif/cartographie-des-controverses/cartographie-des-controverses.md)).

## B

- **Base de connaissance (catégorie).** La doctrine de Narragora et de ses enquêtes, en trois couches. La catégorie « Bases de connaissance/ », que tout dépôt Narragora ou enquête porte, rassemble les éléments qui constituent la connaissance, les inscriptions et les processus de traduction associés au processus de co-production autour du dépôt. La base commune « Bibliotheque/ », présente dans tout dépôt, embarque la logique du lien, le gabarit `vague-template/` et le gestuel API, son outillage actuel est Zotero, seul outil testé dans le PoC. La base git-native « Documentation/ », présente dans tout dépôt, traite la connaissance en documentation directe, la documentation du dispositif dans le dépôt officiel, la documentation propre à l'enquête dans son dépôt, née d'un scaffold Zensical minimal embarqué par le template. Le dossier `Hermes Agent/profil-narragora/` du dépôt, vide à la création et livré par le template, porte les précisions propres à chaque enquête sur les skills du profil, un add-on par skill officielle, même nom de fichier. Le dossier `Hermes Agent/enquete/` du dépôt porte les documents libres de l'équipe, hors standard Narragora. Les bases ne sont pas équivalentes, une asymétrie fonctionnelle sans hiérarchie. Un futur outil s'ajoute au pluriel sans toucher à la doctrine ([logique logicielle](../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance), [Zotero](../ressources/services-en-ligne/zotero.md), [Forge Git](../ressources/services-en-ligne/forge-git.md)).

## C

- **Centralité.** Position de chaque nœud dans le réseau et son pouvoir d'influence sur les résultats (centralité de degré, d'intermédiarité (*brokerage*), position périphérique ou charnière). Chaque position raconte un rôle possible dans la controverse ([présentation de Narragora](../dispositif/presentation.md)).

- **Chose négociée (*matter of concern*).** Un énoncé contesté. Dès qu'un autre actant pointe vers lui en le contestant, il devient une chose négociée. La distinction avec le fait établi n'est pas un jugement que porte l'enquêteur, c'est une propriété du réseau, observable en suivant les associations[^ant-latour2004] (voir **Fait établi**) ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Corpus final.** Le corpus réuni de la vague, les inscriptions collectées et le corpus initial ensemble, dans la collection « 2 - Enquete & Corpus final » du dossier de la vague, dans Zotero. Une fois ce corpus réuni, l'agent peut proposer d'[amorcer le RAG](../ressources/services-locaux/lightrag.md) de l'enquête ([conduire la vague](hermes-agent/profil-narragora/skills/enquete-vague.md)).

- **Controverse.** Une controverse territoriale (la gestion de l'eau, un document d'urbanisme, un projet d'aménagement) se lit comme le **déploiement d'un réseau**, une succession de mesures, d'inscriptions et d'alliances qu'il s'agit de retracer sans présupposer lesquelles tiendront. Le graphe conserve la controverse. Une contradiction entre deux assertions n'est pas une erreur de saisie, c'est l'observable même de l'enquête ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Cartographie des controverses.** La méthode d'enquête qui constitue l'objet conceptuel de Narragora : explorer les arènes publiques pour saisir les tensions, les désaccords, les régimes de justification et les jeux d'alliances qui traversent une thématique dans un territoire. Née de la théorie de l'acteur-réseau, elle procède par un va-et-vient entre description, analyse et collecte. Narragora en est l'assistant IA ([la démarche](../dispositif/cartographie-des-controverses/cartographie-des-controverses.md), [matériel de recherche](../dispositif/cartographie-des-controverses/materiel-de-recherche.md)).

- **Croyance.** Ce qu'un acteur tient pour vrai. `holdsBelief` relie un acteur (E39) à ce qu'il tient pour vrai. Le champ « qui croit quoi » est approfondi par CRMinf (classe **I2 Belief**, reliée par J4 *that* à sa proposition ; la valeur de croyance est typée par P2 has type, J5 *holds to be* étant inutilisable en l'état, faute d'IRI officielle pour I6 Belief Value — le contournement vit dans [CIDOC CRM et extensions](../dispositif/ontologies/cidoc-crm.md)) ([module narratif](../dispositif/ontologies/nont-narrative.md), [CIDOC CRM et extensions](../dispositif/ontologies/cidoc-crm.md)).

## D

- **Diagnostic de structure.** La forme du réseau est un diagnostic en soi. Un réseau très centralisé autour d'un acteur unique est fragile (départ de l'acteur = effondrement du réseau). Un réseau fragmenté en clusters étanches signale des communautés qui ne se parlent pas ([présentation de Narragora](../dispositif/presentation.md)).

## É

- **Enquête.** Le projet de recherche au triptyque propre territoire/thématique/temps, posé au cadrage et consigné dans le `README.md` du dépôt. Elle se déroule en vagues, qui reprennent son triptyque sans le changer : changer un axe appelle la création d'une nouvelle enquête ([Établir la stratégie d'enquête](hermes-agent/profil-narragora/skills/enquete-strategie.md)).

- **Énoncé.** Le matériau de l'enquête (une phrase, un paragraphe, un compte rendu, un texte libre, une note de terrain). « Un énoncé n'est jamais une information flottante : c'est un ensemble de propositions que quelqu'un porte sur des événements, inscrites dans un récit. Peupler l'ontologie, c'est rendre explicites ces quatre dimensions » ([peupler l'ontologie](../tutoriel/peupler-ontologie.md), [Mener la vague d'enquête](../tutoriel/mener-vague-enquete.md)).

- **Événement.** Ce que l'enquête saisit de la controverse, les événements où les actants renégocient leurs associations au fil du processus de traduction (réunions, débats, décisions, signatures de conventions). Pivot **E5** du CIDOC CRM (nœud daté et situé auquel le reste du graphe s'accroche). Par l'axiome d'ancrage **Event ≡ E5_Event**, tout événement saisi par l'enquête est, par inférence, un **atome de récit**, auquel s'appliquent les propriétés narratives du module NOnt ([CIDOC CRM et extensions](../dispositif/ontologies/cidoc-crm.md), [module narratif](../dispositif/ontologies/nont-narrative.md)).

## F

- **Fabula.** La suite des événements dans leur ordre chronologique (l'ordre de l'histoire), portée par `causallyDependsOn`, distincte de l'ordre du discours (`isPresentedBefore`). Un récit peut raconter la fin avant le début (analepse), et l'écart entre les deux ordres est lui-même une information narrative ([module narratif](../dispositif/ontologies/nont-narrative.md)).

- **Fait établi (*matter of fact*).** Un énoncé qui circule dans le réseau sans rencontrer de résistance et se comporte, en pratique, comme un fait établi, stabilisé faute de débat, jamais « vrai ». Dès qu'un autre actant le conteste, il devient **chose négociée**[^ant-latour2004] ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **Fait local.** Un chemin propre au poste, un réglage propre à une machine, un secret — tout ce qu'une autre installation du dispositif ne retrouve pas. Une skill versionnée n'en porte jamais : le fait local vit dans la config du profil unique, son `.env` ou la mémoire de session, la skill le lit, elle ne l'embarque pas. Une correction portée sur la copie installée seule est perdue au prochain `hermes profile update`, l'endroit à éditer est la source versionnée du dépôt ([Mettre à jour](hermes-agent/profil-narragora/skills/enquete-mise-a-jour.md)).

- **Chunk.** La portion exacte citée d'une inscription, localisée précisément dans le média qui la porte (passage de texte, plage d'un enregistrement, zone d'une image), matérialisée dans la bibliothèque Zotero par un item « document » de la collection « Chunks ». Règle : **toute proposition doit pouvoir être citée ; une assertion sans chunk n'est pas citable**. Le principe est indépendant du média, avec quatre classes symétriques (`TextChunk`, `ImageChunk`, `AudioChunk`, `VideoChunk`) sous `MediaChunk` (⊑ E73), localisées par `hasLocator` ([peupler l'ontologie](../tutoriel/peupler-ontologie.md), [module narratif](../dispositif/ontologies/nont-narrative.md)).

## G

- **Graine.** Un nœud de départ de la vague, un événement du territoire à identifier ou une inscription du premier corpus, vérifié contre les trois axes de cadrage. Les résultats de l'enquête peuvent sortir des trois axes, les graines jamais ([établir la stratégie d'enquête](hermes-agent/profil-narragora/skills/enquete-strategie.md)).

- **Grille de peuplement.** La grille de lecture commune (**dépouiller, ancrer, proposer, situer**) qui transforme un énoncé en connaissances peuplées, détaillée dans [Peupler l'ontologie](../tutoriel/peupler-ontologie.md) et qui s'applique aussi bien à la version IA que manuelle de l'enquête, à savoir **dépouiller** (de quoi parle ton énoncé ?), **ancrer** (remonte à l'événement), **proposer** (décompose en propositions, ancre-les dans les inscriptions), **situer** (rattache au récit, jamais optionnel).

## H

- **Humain dans la boucle (*human in the loop*).** Les agents IA proposent. L'enquêteur relit, corrige et valide. Cette validation est elle-même un acte signé, donc, à son tour, critiquable ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md), [logique système](../dispositif/logique-systeme/logique-systeme.md)).

## I

- **Inscription.** Une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule (article, rapport, loi, courriel, carte, enregistrement). Elle matérialise un moment de la controverse et sert de preuve aux assertions (principe « tout est sourcé », chaque proposition du graphe renvoyant à un chunk d'inscription, c'est-à-dire à un passage précisément localisé du média qui la porte). Dans le graphe, une inscription est une entité à part entière du monde modélisé, selon la symétrie généralisée. C'est le chunk qui relie chaque proposition à sa source matérielle, et le genre de l'inscription (article, carte, entretien...) relève du thésaurus de l'enquête ([peupler l'ontologie](../tutoriel/peupler-ontologie.md)).

- **IRI (*Internationalized Resource Identifier*).** L'adresse unique identifiant chaque élément du modèle, comme une URL identifie une page web. C'est ce qui rend le modèle **interopérable**. Deux personnes, deux bases, deux outils qui citent le même IRI parlent rigoureusement de la même chose, aujourd'hui comme dans dix ans ([vue d'ensemble](../dispositif/ontologies/bridge-ontologic.md#une-ontologie-cest-quoi)).

## N

- **Narragora.** Le nom du dispositif documenté ici, composé de **Narratives** (les récits par lesquels un territoire se raconte et se dispute) et de l'**Agora** (l'espace où ces récits s'affrontent, se traduisent et se négocient). Narragora est un **assistant IA de cartographie des controverses** : il cartographie les controverses d'un territoire traversé par une thématique, et gère pour cela de la connaissance (voir **Base de connaissance**, RAG). Dans toute la documentation, « le dispositif » désigne Narragora ([accueil](../../index.md), [présentation](../dispositif/presentation.md)).

- **Narration.** Le fait de raconter en mobilisant des récits (*Narrative*), une activité de création qui repose sur des objets informationnels. Portée par un support physique, la narration s'inscrit à son tour dans l'ontologie et devient ainsi un récit pour les narrations ultérieures. Une vague d'enquête est un acte de création d'une narration. L'agent cherche à raconter l'enquête dans une histoire, en mobilisant des récits autour d'événements. La narration fonde le peuplement du graphe ([logique système](../dispositif/logique-systeme/logique-systeme.md)).

- **Narrative.** Un chapitre de la narration de la vague : une note attachée à l'item Zotero « Narration vague N - v1 » (« Narrative n°1 », « Narrative n°2 », etc.), qui traite une histoire et mobilise des sources du corpus final, chaque affirmation renvoyant à une assertion, item de la bibliothèque, qui renvoie à ses chunks, eux-mêmes liés aux inscriptions du corpus final. Le nombre de narratives se juge à l'ampleur de la connaissance à mobiliser, aucun compte imposé (voir **Narration** ; [Mener la vague d'enquête](../tutoriel/mener-vague-enquete.md)).

- **Network weaving.** Le diagnostic aide à **concevoir des interventions science-société** pour agir sur le réseau identifié (connecter délibérément des acteurs ou des clusters qui gagneraient à collaborer, identifier les intermédiaires à renforcer, faire circuler des inscriptions entre des mondes qui s'ignorent). On tisse avec des non-humains autant qu'avec des humains. L'intervention entre à son tour dans le graphe, et Narragora s'analyse et se critique comme n'importe quel autre actant du réseau ([présentation du dispositif](../dispositif/presentation.md), [théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

- **NarragoRAG (tag).** Le tag Zotero qui INDEXE un document dans l'instance LightRAG : posé sur la pièce jointe `.md` de l'item (jamais sur l'item parent), il fait servir le document dans les requêtes ; retiré, le document reste importé mais n'est plus servi. La PRÉSENCE de l'item dans le dossier « RAG » importe le document, le tag l'indexe ([LightRAG](../ressources/services-locaux/lightrag.md), [skill synchronisation-rag](hermes-agent/profil-narragora/skills/synchronisation-rag.md)).

## O

- **Ontologie formelle.** Un modèle conceptuel **partagé** d'un domaine de connaissance, qui tient en trois ingrédients, des **classes** nommant les types de choses du domaine, des **propriétés** typant les relations entre ces choses, et des **axiomes**, c'est-à-dire les contraintes que la machine peut vérifier ou dériver. Décrit dans un langage normalisé, le modèle devient requêtable en SPARQL et vérifiable par un raisonneur ([vue d'ensemble](../dispositif/ontologies/bridge-ontologic.md#une-ontologie-cest-quoi)).

## P

- **Peuplement.** Le mapping que les scripts `assertion.py`, `chunk.py` et `individu.py` traduisent en équivalence entre la narration et la base de connaissance (`individus.ttl`), ou que l'enquêteur saisit à la main dans Kumu. `assertion.py` vit dans le dossier `tools/` du profil (`Hermes Agent/profil-narragora/tools/`) et enregistre chaque affirmation de la narration comme un **item Assertion** de la bibliothèque Zotero (phrase atomique, inscription, localisation), dont la note enfant porte les chips vers ses chunks ; `chunk.py` crée les chunks depuis le JSON de la vague, `individu.py` en tire les entités et relations. À partir des inscriptions identifiées, la narration ou l'enquêteur mobilise des entités qui ont des relations entre elles ([logique système](../dispositif/logique-systeme/logique-systeme.md), [Kumu](../ressources/services-en-ligne/graphe-sna.md)).

- **Point de passage obligé.** Actant par lequel le réseau doit passer pour que la controverse se poursuive (étude d'impact, document d'urbanisme, réunion publique, personne ressource, instrument). La notion vient de la sociologie de la traduction[^ant-traduction]. Un point de passage est un avantage (qui le contrôle oriente la suite du débat) et une vulnérabilité. Un réseau trop centralisé sur lui s'effondre s'il se dérobe (voir le [diagnostic de structure](../dispositif/presentation.md)). La centralité d'intermédiarité (*brokerage*) de l'analyse de réseaux en repère les candidats.

- **Pont (ontologique).** Le fichier `narragora-ontologie.ttl`, qui importe l'ensemble des modèles (CIDOC CRM, ses extensions, le module narratif), épingle chaque version et récapitule les liens d'ancrage déjà déclarés par les spécifications, sans ajouter d'axiome d'intégration maison. Les enquêtes, les analyses et les espaces de dialogue coexistent par son biais ([vue d'ensemble](../dispositif/ontologies/bridge-ontologic.md#une-ontologie-cest-quoi), [pont ontologique](../dispositif/ontologies/bridge-ontologic.md)).

- **Proposition.** Chaque affirmation du récit devient un nœud du graphe, articulé en trois propriétés : `propSubject` (range Event : l'événement dont il est question, un choix délibéré des auteurs de la NOnt), `propPredicate` (la propriété du modèle qui est affirmée) et `propObject` (ce qui est affirmé). « La réunion publique du 12 mars a eu pour participant l'association R » s'enregistre ainsi comme une proposition, non comme un fait. Le graphe note qu'un énoncé est fait à propos d'un événement, et où le vérifier, il ne l'affirme pas comme vrai ([module narratif](../dispositif/ontologies/nont-narrative.md)).

## R

- **RAG (dossier).** Le dossier « RAG » de la bibliothèque Zotero de groupe, un par instance LightRAG : la télécommande du corpus. La PRÉSENCE d'un item portant une pièce jointe `.md` importe le document dans l'instance, le tag **NarragoRAG** sur la pièce jointe l'indexe, le retrait du dossier le désactive. La synchronisation est un acte à la demande ([LightRAG](../ressources/services-locaux/lightrag.md), [skill synchronisation-rag](hermes-agent/profil-narragora/skills/synchronisation-rag.md)).

- **Récit (*Narrative*).** La mise en récit, « ce qui est raconté », qui se compose d'événements. Distinct de la fabula (la suite chronologique des événements) et de la narration (l'acte de raconter). Un même ensemble d'événements admet des récits concurrents. Le compte rendu de la mairie propose un récit parmi d'autres, les opposants en produisent un autre, sur les mêmes événements ([module narratif](../dispositif/ontologies/nont-narrative.md), [Mener la vague d'enquête](../tutoriel/mener-vague-enquete.md)).

- **Rôle.** Toute participation porte un rôle (organisateur, scribe, expert...). Un événement relie par `hadParticipant` un couple actant-rôle (*ActorWithRole*, qui pointe l'actant E39 par *hasSubject* et son rôle par *hasRole* vers la classe `Role`) ([module narratif](../dispositif/ontologies/nont-narrative.md), [peupler l'ontologie](../tutoriel/peupler-ontologie.md)).

## S

- **Stratégie d'enquête.** La liste des requêtes web à mener pour identifier les événements du territoire liés au sujet de l'enquête. Dans la version IA, l'agent la propose. Dans la version manuelle, l'enquêteur l'établit lui-même. Dans les deux cas, l'humain corrige et arbitre. C'est la première intervention du *human in the loop* ([Mener la vague d'enquête](../tutoriel/mener-vague-enquete.md)).

- **Symétrie généralisée.** Suivre le réseau suppose de mettre sur un même plan analytique tous ses éléments, analysés dans les mêmes termes[^ant-traduction]. Cette symétrie se traduit jusque dans la structure du graphe. Un rapport n'y est pas une « source » rangée en annexe d'une affirmation, c'est un **nœud à part entière**, relié par des assertions signées, doté d'une position (centralité, intermédiarité) au même titre qu'un acteur humain. C'est aussi ce qui distingue l'analyse produite d'une simple analyse de réseaux sociaux entre personnes ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

## T

- **Thésaurus.** Le vocabulaire des types de Narragora, `thesaurus-narragora.ttl`, qui se charge à côté du pont dans Protégé (jamais importé). Le genre d'une inscription (article, carte, entretien...) en relève, comme les rôles narratifs et les valeurs de confiance ([peupler l'ontologie](../tutoriel/peupler-ontologie.md)).

- **Traduction.** Jamais un transport neutre. Représenter d'autres actants, c'est les déplacer et les transformer au passage[^ant-traduction]. Elle opère une **perpétuelle révision de l'existant pour créer du nouveau** (c'est le même mot que la traduction linguistique, où reprendre une inscription dans une autre langue ou un autre format, la résumer pour un autre public, produisent de la nouveauté). Une traduction réussie fait tenir un lien. Une traduction qui échoue bloque la controverse. Dans le graphe, les événements qui portent ces déplacements sont, comme tout événement, des atomes de récit. Ils peuplent les récits par les mêmes propriétés narratives ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md)).

## V

- **Vague d'enquête.** Une nouvelle branche Git de l'enquête, qui se déroule de bout en bout dans la bibliothèque Zotero (une stratégie d'enquête, des inscriptions remontées, une narration, un peuplement du graphe), avec l'humain dedans. À la clôture, le merge de la branche ramène le tout sur Git, la vague n'est plus négociable en retour, discutable uniquement par les vagues suivantes ([théorie de l'acteur-réseau](../dispositif/socle-epistemologique/theorie-acteur-reseau.md), [logique système](../dispositif/logique-systeme/logique-systeme.md)).

[^ant-traduction]: Akrich, M., Callon, M. et Latour, B. (dir.) (2006). *Sociologie de la traduction. Textes fondateurs*. Paris : Presses des Mines.

[^ant-latour2004]: Latour, B. (2025). *Pourquoi la critique est-elle à court de carburant ?* Traduction de D. Brosteaux et R.-S. Sanli, préface de D. Debaise. Bruxelles : Éditions Météores.


