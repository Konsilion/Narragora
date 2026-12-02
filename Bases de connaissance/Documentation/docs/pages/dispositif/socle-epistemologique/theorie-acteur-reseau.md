# Théorie de l'acteur-réseau

La théorie de l'acteur-réseau (*Actor-Network-Theory*, ANT) est le cadre d'analyse des enquêtes de Narragora. 

Cette partie expose successivement les concepts d'actants, d'événements de controverses et la posture descriptive nécessaire. Enfin elle présente le principe d'effet de Narragora sur son objet d'étude le *network weaving*.

## Grands principes

### Actants : la symétrie généralisée

Suivre le réseau (cartographie des controverses) suppose de mettre sur un même plan analytique tous ses éléments. Un rapport, une carte, un dispositif de mesure ou un règlement agissent au même titre qu'une collectivité ou qu'un habitant. Ils circonscrivent ce qui peut être dit, obligent à passer par eux pour raconter le territoire, font tenir ou échouer des associations (processus de traduction). L'ANT nomme **actants** ces membres du réseau, humains comme non-humains, et appelle à les analyser dans les mêmes termes[^ant-traduction].

La symétrie est traduite jusque dans la structure du graphe, un rapport n'y est pas une « source » rangée en annexe d'une affirmation, c'est un **nœud à part entière** du réseau. Tout actant est relié par des assertions à son égard et est doté d'une position (centralité, intermédiarité) au même titre qu'un acteur humain. C'est entre autres ce qui distingue une analyse réseau produite autour des personnes, de celle de l'ANT qui en étudiant les processus de traduction du territoire, révèle un réseau complexe d'association d'actants de diverses natures.

Actant et acteur sont liés. Le terme d'**acteur** désigne, dans Narragora, toute personne ou organisation mobilisée par l'enquête. Le terme d'**actant** est plus englobant. Les actants sont tous les éléments du graphe (`individus.ttl`) qui ont un effet dans le social. Donc les personnes et organisations sont les actants humains, alors que les rapports, cartes, instruments et lieux sont les actants non-humains.

> Tout acteur dans Narragora est un actant. La réciproque est fausse.

### L'événement de controverse : atome de récit et de la traduction

La controverse est ce que l'enquête suit, une situation où des actants découvrent qu'ils ne peuvent s'ignorer et renégocient leurs liens[^ant-controverses][^ant-venturini]. Ce que l'enquête saisit de cette situation, ce sont des **événements** où les actants renégocient leurs associations au fil du processus de traduction (réunions, débats, décisions, signatures de conventions, etc.). Le récit se compose autour d'événements de traduction, tout récit peut donc se concevoir comme un réseau sémantique d'événements[^ant-bartalesi].

Le module narratif (NOnt) l'établit par son axiome d'ancrage :

> **Event ≡ E5_Event**

Tout événement saisi par l'enquête est donc, par inférence, un **atome de récit** et les propriétés narratives du module s'appliquent à lui. Cela veut dire que l'ensemble des actes de l'enquête est un ensemble d'événements pouvant se décrire selon l'ontologie de la Narration [^ant-bartalesi]:

- *partOfNarrative* : l'événement fait partie d'un récit (*Narrative*) ;
- *hadParticipant* : l'événement relie un couple actant-rôle (*ActorWithRole*, qui pointe l'actant E39 par *hasSubject* et son rôle par *hasRole*) ;
- *isPresentedBefore* : les événements s'ordonnent entre eux dans l'ordre du discours.

Les actes de l'enquête portent sur ces événements : 

- une *Proposition* (triplet réifié sujet-prédicat-objet) cite des événements par *propSubject* et s'ancre dans un fragment d'inscription par *hasFragment*. La triade fabula/récit/narration [^triade narrative] est détaillée dans la présentation du [module narratif](../ontologies/nont-narrative.md).

Une vague d'enquête (suite d'événements remontés du territoire) réajuste les observations et les descriptions issues de la vague précédente, elle alimente ainsi la narration qu'est l'enquête en soi ([logique système](../logique-systeme/logique-systeme.md)). La cartographie des controverses procède de manière analogue, en un « va-et-vient entre description, analyse et collecte de données » et un ajustement récursif des observations et des descriptions d'une passe à l'autre [^ant-controverses] [^ant-venturini12].

## Cartographie des controverses 

### Décrire plutôt qu'expliquer

La sociologie dispose d'un schème explicatif en rapportant les situations observées à des causes sociales (l'intérêt, le pouvoir, la structure, la culture) qu'elle regroupe sous la notion de « social ». L'ANT rejette cette idée du "social"[^ant-traduction]. Plutôt que d'expliquer une controverse par ce que l'on croit déjà savoir (les positions des « camps », les « intérêts » des acteurs), l'enquêteur suit les actants et consigne son enquête à mesure que se nouent leurs associations[^ant-controverses][^ant-venturini].

Une controverse territoriale (la gestion de l'eau, un document d'urbanisme, un projet d'aménagement) se lit alors comme le **déploiement d'un réseau**, une succession de mesures, d'inscriptions et d'alliances qu'il s'agit de retracer sans présupposer lesquelles tiendront.

### Inscrire les enquêtes

Décrire ne suffit pas, encore faut-il que ce qui est consigné le soit de manière traçable et donc criticable. Le pont entre l'ANT et le CIDOC CRM articule deux nœuds complémentaires : la classe **E13 Attribute Assignment** et la **Proposition** du module narratif. 

- La **Proposition** porte la charge sémantique de l'assertion : ce qui est affirmé, par *propSubject*/*propPredicate*/*propObject*, et son ancrage dans un fragment d'inscription par *hasFragment*.
- L'acte E13 porte la **signature** de la proposition : *P14 carried out by* (qui asserte ?) et *P4 has time-span* (quand ?). Toute arête est portée par un acte signé, l'acte E13 ayant pour sujet la proposition qu'il asserte (E13 ⊑ E7 ⊑ E5 satisfait la range de *propSubject*). L'acte E13 correspond dans Narragora aux actions git commit, merge, fork ou encore branche.

Plusieurs E13 peuvent aboutir à des valeurs contradictoires mais par la **Proposition** (relation réifiée), le graphe stocke des **actes** déclaratifs mais n'assure pas leur cohérence sémantique.

??? info "Neutralité des mainteneurs"

    La *scope note* de E13 précise que l'équipe qui maintient la base « is in general neutral to the validity of the respective assertion, but registers someone else's opinion and how it came about » : neutre quant à la validité de l'assertion, elle enregistre l'opinion et la manière dont elle est advenue. Dans Narragora la maintenance du dispositif se gère par les règles usuelles de coopération autour du logiciel Git. 

Ce régime vaut pour **toutes** les saisies. Les assertions de l'agent IA (requêtes, entités, relations proposées) comme celles de l'équipe de maintenance et d'enquête (corrections, validations, choix de modélisation, saisies et corrections manuelles dans Kumu) sont des nœuds E13 signés. Le CIDOC CRM laisse par défaut les saisies de l'équipe de maintenance non signées car selon eux les réifier une à une ouvrirait une régression à l'infini. Narragora applique le principe inverse, selon lequel toute saisie est un acte signé, et la régression est bornée non par l'axiomatique mais par la pratique car la profondeur du graphe révèle celle de la controverse. Dans Narragora une enquête est un dépôt Git et il est possible d'y associer des sous-enquêtes (branche : la vague d'enquête), des enquêtes dérivées (fork : le territoire-thématique). Le graphe peuplé de l'enquête et de ses vagues vit dans le fichier `individus.ttl`.

- **Toute saisie est critiquable, y compris celle des concepteurs** : une correction apportée par l'enquêteur peut être contestée par une assertion ultérieure. La base permet de critiquer le laboratoire aussi bien que le territoire.
- **Aucun énonciateur n'est privilégié** : le graphe ne garantit aucune connaissance, il assure que chaque étape de la construction de la connaissance reste traçable et discutable.

### Identification des *"matters of concern"*

Ce régime de saisie des assertions donne à la controverse une traduction formelle, les "matters of concern". 

Un énoncé qui circule dans le réseau sans rencontrer de résistance se comporte, en pratique, comme un fait établi (*matter of fact*). C'est un énoncé repris sans qualification, utilisable sans contestation comme prémisse d'un raisonnement. Dès qu'un autre actant pointe vers lui en le contestant, l'énoncé devient une chose négociée (*matter of concern*)[^ant-latour2004]. Le passage est progressif et réversible. Un fait stabilisé peut redevenir un objet de discussion lorsqu'une controverse éclate[^ant-latour2004]. 

Dans le graphe, la transition est observable par le fait qu'une assertion traverse le réseau comme *matter of fact* tant qu'elle ne rencontre pas de résistance, mais elle devient *matter of concern* dès qu'un E13 signé pointe vers elle. La distinction n'est pas un jugement que porte l'enquêteur, c'est une propriété du réseau, observable en suivant les associations.

D'où la règle de saisie, selon laquelle une assertion est réputée débattue dès lors qu'une autre assertion porte sur elle ou son environnement dans le réseau.

!!! danger "Pourquoi le graphe ne doit pas trancher"

    Trancher entre deux assertions contradictoires reviendrait à substituer l'avis de l'équipe au débat territorial. Le graphe conserve donc la controverse. Une contradiction entre deux assertions n'est pas une erreur de saisie, c'est l'observable même de l'enquête.

## Network weaving

La posture descriptive n'autorise pas une enquête contemplative, mais détermine directement l'action au sein de Narragora. Décrire le réseau (ses centralités, ses clusters, ses points de passage obligés) fournit des points d'entrée concrets pour connecter des acteurs, faire circuler des inscriptions entre des mondes qui s'ignorent ou resserrer les liens entre des sous-groupes. 

Cette démarche relève du network weaving qui fournit une méthodologie prescriptive pour catalyser les coopérations. La Théorie de l'Acteur-Réseau (ANT) apporte un cadre de réflexivité sociotechnique en invitant à décentrer le regard des seules interactions humaines pour interroger l'agentivité des médiations non-humaines qui orientent et stabilisent le réseau.

L'intervention entre à son tour dans le graphe et les ateliers, mises en relation et événements de co-production organisés dans le cadre de Narragora sont saisis en assertions signées afin d'analyser et de critiquer le dispositif comme n'importe quel autre actant du réseau. Aucune observation ne pouvant échapper à son origine[^ant-venturini], le principe de symétrie généralisée s'applique ainsi à Narragora lui-même.

| **Tout est sourcé** | **Tout est subjectif** | **Tout est criticable** |
|---|---|---|
| Aucune proposition ne figure dans la base sans renvoyer à un acte d'assertion. | Tout énoncé procède d'un point de vue, il est proféré dans un ordre choisi et mobilise des événements. | Le graphe enregistre des actes d'assertion, jamais du vrai ou du faux. |

[^ant-traduction]: Akrich, M., Callon, M. et Latour, B. (dir.) (2006). *Sociologie de la traduction. Textes fondateurs*. Paris : Presses des Mines.

[^ant-controverses]: Seurat, C. et Tari, T. (dir.), préface de Latour, B. (2021). *Controverses mode d'emploi*. Paris : Presses de Sciences Po.

[^ant-venturini]: Venturini, T. (2010). « Diving in magma: How to explore controversies with actor-network theory ». *Public Understanding of Science*, 19(3), p. 258-273.

[^ant-venturini12]: Venturini, T. (2012). « Building on faults: How to represent controversies with digital methods ». *Public Understanding of Science*, 21(7), p. 796-812.

[^ant-latour2004]: Latour, B. (2025). *Pourquoi la critique est-elle à court de carburant ?* Traduction de D. Brosteaux et R.-S. Sanli, préface de D. Debaise. Bruxelles : Éditions Météores.

[^ant-bartalesi]: Bartalesi, V., Lenzi, E. et De Martino, C. (2024). « Using large language models to create narrative events ». *PeerJ Computer Science*, 10, e2242.

[^triade narrative]: **Fabula**, suite chronologique des événements | **Narrative**, la mise en récit, « ce qui est raconté » | **Narration**, le fait de raconter en mobilisant des récits, une activité de création qui, portée par un support physique, s'inscrit à son tour dans l'ontologie comme récit pour les narrations ultérieures.

[^ant-bixler]: Bixler, R. P., Atshan, S., Banner, J. L., Tremaine, D. et Mace, R. E. (2019). « Assessing integrated sustainability research: use of social network analysis to evaluate scientific integration and transdisciplinarity in research networks ». *Current Opinion in Environmental Sustainability*, 39, p. 103-113.

[^ant-objets]: Vinck, D. (2009). « De l'objet intermédiaire à l'objet-frontière : vers la prise en compte du travail d'équipement ». *Revue d'anthropologie des connaissances*, 3(1), p. 51-72 ; Trompette, P. et Vinck, D. (2009). « Retour sur la notion d'objet-frontière ». *Revue d'anthropologie des connaissances*, 3(1), p. 5-27.
