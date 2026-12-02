# Matériel de recherche

Dans la cartographie des controverses, il est nécessaire de raconter le territoire autour d'inscriptions et d'événements permettant d'ancrer les propos dans le réel, et selon une perspective donnée.

## Le but est de raconter le territoire

L'objectif premier du terrain est de comprendre comment le territoire est décrit, raconté, justifié et débattu autour de la thématique choisie. Chaque démarche mobilisée produit un ensemble d'éléments descriptifs indissociables de leur contexte d'obtention (subjectivité), constituant le **matériau** de l'enquête. 

Narragora conserve les traces du territoire sous forme d'**inscriptions** et de leurs fragments, enregistrés au moment dit du "peuplement" de l'ontologie. Ces enregistrements de récits, reposant sur des objets d'information, sont les **énoncés** portés par des narrations. ([peupler l'ontologie](../../tutoriel/peupler-ontologie.md)).

### Comment faire parler le territoire ?

Le champ de la cartographie des controverses offre plusieurs portes d'entrée pour saisir le territoire :

- **L'approche statistique et socio-démographique** : démarche descendante (top-down) fondée sur l'agrégation de données institutionnelles (recensements, indicateurs économiques) pour établir un diagnostic "objectivé". Le territoire se raconte par les données quantitatives ("objectives") et s'explique par l'approche épistémique du structuralisme.  
- **La cartographie critique et radicale (contre-cartographie)** : démarche critique de la neutralité annoncée des cartes traditionnelles pour en faire des outils d'analyse politique, d'émancipation sociale et de lutte contre les injustices spatiales. Les cartes sont ce que l'on appelle alors des objets intermédiaires permettant l'expression des récits et leur négociation.
- **L'ethnographie spatiale (parcours commentés)** : observation immersive et entretiens en marchant (*go-along*) pour saisir l'expérience sensible et les récits. Le protocole associe la marche, la perception en contexte et la verbalisation directe pour raconter la thématique dans le contexte de son territoire, de son environnement.

D'autres méthodes font appel aux cartes et au sensible pour décrire le territoire et il serait nécessaire de voir à les caractériser les unes par rapport aux autres. Nous pouvons citer la cartographie participative, ou encore la cartographie sensible. Les démarches peuvent être cumulatives, non séquentielles. Elles peuvent être menées en parallèle ou dans n'importe quel ordre, se répéter.

## Démarche retenue pour Narragora

**La cartographie des controverses** : méthode d'enquête socio-technique explorant les arènes publiques pour saisir les tensions, les désaccords, les régimes de justification et les jeux d'alliances qui traversent une thématique dans un territoire[^controverses]. L'ontologie CIDOC CRM et ses extensions orientent l'expression de la connaissance autour des événements. 

Ainsi, en considérant les arènes publiques comme des événements, l'ensemble des connaissances qui y sont exprimées au travers des récits sont classifiables selon l'ontologie mise en place dans le cadre de Narragora (voir le [pont ontologique](../../ressources/ontologies/pont-ontologies.md)).

- **L'enquête** se décompose en [vague d'enquête](../socle-epistemologique/theorie-acteur-reseau.md) et formalise la narration de l'enquête — rédigée par l'agent, relue par l'enquêteur — autour d'une inscription. Au départ il est défini une stratégie d'enquête dans le but d'identifier des événements, et leurs inscriptions, afin de peupler l'ontologie avec des individus mobilisés dans les récits ([logique système](../logique-systeme/logique-systeme.md)). Cette démarche s'inscrit dans la filiation des *digital methods* de la cartographie des controverses[^venturini12]. 
> Dans le cadre de Narragora, à titre de cas d'illustration parmi d'autres (Narragora valant pour tout triptyque territoire/thématique/temps confié à une enquête), la preuve de concept mobilise la thématique des enjeux de l'eau sur le territoire du SCoT grenoblois ([Mener la vague d'enquête](../../tutoriel/mener-vague-enquete.md)).
- **Les espaces de co-production** portent le dialogue et la négociation des savoirs. Narragora permet l'identification des concernements afin de dimensionner des événements participatifs, selon les quatre principes de co-production[^norstrom] et dans le but opérationnel de déclencher des effets sur le réel ("network weaving" [^bixler]).
> Dans les espaces de co-production, le réseau porté par les individus de l'ontologie tient lieu d'**objet-frontière**[^vinck], un artefact assez plastique pour que des mondes qui ne se parlent pas y déposent leurs récits sans y perdre leur identité, assez structuré pour supporter leur confrontation.

### L'intégration du sensible

Dans Narragora, la cartographie sensible n'est pas un moyen de collecte distinct, elle n'occupe pas une case à côté de l'enquête web ou des espaces de dialogue, mais est complémentaire. Il est nécessaire que le vécu subjectif, les attachements, les perceptions des lieux soient racontés de manière transversale et égale à tous les moyens de collecte. Un entretien en marchant, un atelier participatif ou une vague d'enquête web portent cette exigence d'inclure le sensible en des niveaux différents et doivent donc être menés de concert pour une cartographie de controverse aussi inclusive que possible.

??? info "Distinction entre concernements et sensible"

    Deux mots proches, mais deux choses différentes, qui ne se repèrent pas au même endroit. 

    - Le **concernement** (*matters of concern*) est un état de l'énoncé dans le réseau ([théorie de l'acteur-réseau](../socle-epistemologique/theorie-acteur-reseau.md)). Un énoncé comme « la ressource en eau est suffisante » circule sans contestation comme un fait établi, et devient une chose négociée dès qu'un actant le conteste. 
    - Le **sensible** est une exigence sur le contenu des récits, qui demande de saisir le vécu, les attachements, les perceptions des lieux. 

    L'un se repère dans le réseau, l'autre se juge dans le récit. Les vagues d'enquête se mènent autour des concernements des acteurs, et c'est autour de ces énoncés contestés que le vécu est recueilli.

### Les matériaux de recherche produits par la collecte

Ce que la collecte produit, ce sont des **registres d'inscriptions** associées à des événements. Ces inscriptions sont porteuses d'objets informationnels (E73 du CIDOC CRM), par lesquels une position, un cadrage ou un compromis se fixent par écrit puis circulent. Une **inscription se compose de fragments**, portions de l'inscription elles-mêmes citables, qui ancrent chaque déclaration dans son support. 

Un fragment est lui-même un objet informationnel. Dans le module narratif, la classe MediaFragment est déclarée sous-classe de E73. **Tout ce qui vaut pour une inscription vaut donc pour son fragment**. Les sous-classes (TextFragment, ImageFragment, AudioFragment, VideoFragment) ne précisent que le type de média, qui vit dans la classe du fragment.

En face de cette matière riche mais hétérogène que sont les récits, nous proposons différents [moyens d'analyse](moyen-danalyse.md).

[^controverses]: Seurat, C. et Tari, T. (dir.), préface de Latour, B. (2021). *Controverses mode d'emploi*. Paris : Presses de Sciences Po.

[^venturini12]: Venturini, T. (2012). « Building on faults: How to represent controversies with digital methods ». *Public Understanding of Science*, 21(7), p. 796-812.

[^norstrom]: Norström, A. V., Cvitanovic, C., Löf, M. F., West, S. et al. (2020). « Principles for knowledge co-production in sustainability research ». *Nature Sustainability*, 3(3), p. 182-190. [DOI : 10.1038/s41893-019-0448-2](https://doi.org/10.1038/s41893-019-0448-2).

[^bixler]: Bixler, R. P., Atshan, S., Banner, J. L., Tremaine, D. et Mace, R. E. (2019). « Assessing integrated sustainability research: use of social network analysis to evaluate scientific integration and transdisciplinarity in research networks ». Current Opinion in Environmental Sustainability, 39, p. 103-113.

[^vinck]: Vinck, D. (2009). « De l'objet intermédiaire à l'objet-frontière : vers la prise en compte du travail d'équipement ». *Revue d'anthropologie des connaissances*, 3(1), p. 51-72 ; voir aussi Trompette, P. et Vinck, D. (2009). « Retour sur la notion d'objet-frontière ». *Revue d'anthropologie des connaissances*, 3(1), p. 5-27.
