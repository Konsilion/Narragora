---
title: Logique système
---

# Comment s'organise Narragora

Narragora s'organise en **quatre zones**, à savoir le cœur du système (Hermes Agent), les services informatiques auto-hébergés, les services externes, et la base de connaissances. Les flux distinguent ce qui est **piloté par l'agent IA** de ce qui est **piloté par l'humain** (human in the loop).

## Vue d'ensemble

<figure markdown>
  ![Configuration logicielle de Narragora](../../assets/gifs/Configuration_logicielle.gif){ loading=lazy }
  <figcaption>Configuration logicielle de Narragora.</figcaption>
</figure>

## Les quatre zones

### 1. Le cœur, le harness Hermes Agent

L'agent (modèle zai-glm-5-3, au niveau de raisonnement high) est l'orchestrateur. Il est configuré par les **profils de Narragora** (le profil Enquête et le profil Narragora), qui l'accompagnent autant sur la conduite de l'enquête (stratégies, requêtes web, analyse de réseau) que sur la compréhension de l'ontologie (peuplement, entités et relations, cohérence). Le profil Narragora gère le dispositif pour les enquêteurs qui créent des enquêtes et pour les mainteneurs qui ont un droit d'écriture sur le dépôt officiel. Ce droit se gère côté GitHub avec ses outils de gestion et de modération, le profil pointe sur ce dépôt comme il pointe sur Zotero. Le profil Narragora déploie la stack racine des services locaux à l'installation, il ajoute au compose racine le bloc profilé de chaque enquête ouverte, le profil Enquête ouvre et conduit les enquêtes. C'est lui qui pilote les autres services, formule les stratégies d'enquête et rédige les narrations.

### 2. Les services informatiques auto-hébergés

| Service | Rôle |
|---|---|
| **Zotero** | Le lieu de travail de la vague d'enquête : une bibliothèque de groupe par enquête, où chaque vague se déroule de bout en bout (inscriptions, corpus, narrations), avec l'humain dedans, le merge de sa branche Git ramenant le tout sur le dépôt à la clôture |
| **Hindsight** | La mémoire long terme de l'agent (zai-glm-5-2 + mistral-embed) : actualisation du contexte entre les sessions |
| **LightRAG** | La gestion de la connaissance documentaire : une instance par profil (une pour le profil Narragora, une par profil Enquête, bloc profilé de la stack racine), corpus mutualisé dans le dossier `RAG/` du dépôt (documents, graphe, index vectoriel local au poste) |
| **Crawl4ai** | Le crawling et le scraping du web (pages, PDF, contenus média) : l'agent le déploie dans un conteneur Docker sur le poste, avec le reste de la stack |
| **individus_population.py** | Le script de peuplement (zai-glm-5-3-Flash, multimodal) : transforme les narrations en entités et relations |
| **Ontologies CIDOC CRM** | Le formalisme : `narragora-ontologie.ttl`, le pont qui importe le CIDOC CRM, ses extensions, le module narratif, le module Git du protocole d'enquête, et garantit la cohérence du graphe |

### 3. Les services informatiques externes

| Service | Rôle |
|---|---|
| **Brave Search** | La recherche web qui alimente les stratégies d'enquête |
| **MinerU** | La conversion PDF → Markdown pour rendre les documents exploitables |
| **Mistral AI** | Le fournisseur LLM (CNRS Emmy) |
| **kumu.io** | La visualisation et la manipulation du graphe Social Network Analysis : l’humain y saisit et corrige à la main les entités et relations |
| **GitHub** | La forge des dépôts Git (officiel et enquêtes), point de convergence de la base de connaissance |

### 4. La base de connaissance

La base de connaissance vit dans les **dépôts Git**. Le dépôt officiel de Narragora en est le point de convergence, il porte seul la documentation du dispositif. Chaque enquête vit dans son propre dépôt, créé depuis le template officiel des enquêtes et cloné dans `~/.narragora/enquetes/<nom-enquete>/`. Chacun porte le pont et ses imports locaux, l'ABox d'introspection `commits.ttl` et un `README.md`. Le graphe peuplé y vit dans `individus.ttl`, avec les récits `Narrative` qui justifient les assertions, source de vérité de Narragora versée après la vérification de l'agent. Le protocole d'enquête suit la grammaire Git, une saisie est un commit, une vague une branche, un territoire-thématique un fork, formalisée par le module Git du pont (voir le [pont ontologique](../../dispositif/ontologies/bridge-ontologic.md)). Chaque enquête correspond à un profil Enquête, dont le dossier de travail est le dépôt Git de l'enquête, et qui n'agit que dans ce périmètre ([SOUL.md du profil Enquête](../../ressources/hermes-agent/profils-enquete/soul.md), la procédure d'ouverture dans [Ouvrir une enquête](../../ressources/hermes-agent/profils-enquete/ouvrir-enquete.md)).

## Le flux d'une vague d'enquête

Une vague d'enquête est un acte de **création**, dont la **narration**[^narrative-model] produit une histoire peuplable. Les trois termes (récits, narration, fabula) sont définis dans le [glossaire](../../ressources/glossaire.md).

Le flux se déroule en deux boucles.

### Boucle pilotée par l'agent IA

1. **Requêtes web corrigées**, le prompt d'enquête amène l'agent à définir une stratégie d'enquête pour identifier les événements sur le territoire (ex. le SCoT grenoblois) qui ont traité les sujets de l'enquête. La stratégie est corrigée par l'enquêteur.
2. **URLs automatiques**, sur la base de la stratégie, l'agent crawl et scrape le web via Crawl4ai à la recherche d'inscriptions (PDF, pages web, comptes rendus, articles, rapports, contenus média).
3. **Fichiers Markdown automatiques**, les PDF sont convertis par MinerU, qu'ils viennent du crawl ou du corpus initial déposé dans Zotero, et les URLs sont converties en Markdown.
4. **Entités & relations automatiques**, à partir des inscriptions identifiées, l'agent constitue une narration. Le peuplement (ce mapping vers la base de connaissance `individus.ttl`) est porté par le script `individus_population.py` (voir [Piloter Kumu](../../ressources/hermes-agent/profils-enquete/skills/enquete-kumu.md) et la [grille de peuplement](../../tutoriel/peupler-ontologie.md)).

### Boucle pilotée par l'humain

1. **Narration de l'enquête**, l'enquêteur relit la narration produite et la corrige.
2. **Déclarations justificatives / Entités & relations corrigées**, chaque affirmation de la narration doit être justifiée par un fragment d'inscription et reliée à son acte de signature E13. La règle complète vit dans la skill [Piloter Kumu](../../ressources/hermes-agent/profils-enquete/skills/enquete-kumu.md). L'enquêteur valide ou corrige les entités et relations proposées.

3. **Merge de la vague vers le dépôt Git**, le `.ttl` peuplé, une fois la cohérence vérifiée par l'agent (voies script et saisie Kumu confondues), la vague est ramenée sur le dépôt Git de l'enquête, créé depuis le template officiel des enquêtes, par le **merge de sa branche**. La vague vit dans Zotero pendant toute sa durée, le merge la consigne sur Git.

!!! note "Rôle de Zotero dans le flux"

    Toute la vague se déroule dans la bibliothèque Zotero de l'enquête, étape par étape, avec l'humain dedans. Les étapes 1 à 3 y déposent leurs résultats dans le dossier de la vague (collections de phase « 1 - Strategie & Corpus initial », « 2 - Enquete & Corpus final », « 3 - Narration & Graphe »). Une distinction majeure, les dossiers racines « en cours » et « terminées », les vagues en construction et de négociation d'un côté, les vagues mergées de l'autre, qui ne peuvent plus être négociées. Seules les inscriptions intermédiaires portent de l'information sur le processus de traduction en cours, il n'est pas suivi dans l'ontologie pendant la vague. Le merge de la branche ramène enfin la vague sur le dépôt.

    Ces informations d'état vivent dans la bibliothèque Zotero de l'enquête, jamais dans le dépôt Git : le dossier `Zotero/` du template officiel des enquêtes porte la logique du lien et le gabarit `vague-template/` seul, aucune racine, aucune note, aucun corpus.

---

## Rôles, qui fait quoi ?

| Étape | Agent IA | Humain |
|---|---|---|
| Stratégie d'enquête | Propose | **Corrige et valide** |
| Crawl / scrape | Fait (Crawl4ai) | — |
| Conversion (MinerU) | Fait | — |
| Narration | Rédige | **Relit et corrige** |
| Entités & relations | Propose | **Valide**, ou saisit directement dans **Kumu** |
| Peuplement (`individus.ttl`) | Fait (`individus_population.py`) | **Valide (entités & relations)**, ou saisit via **Kumu** |
| Cohérence (surveillance de l'ontologie) | **Vérifie seul**, signale les triplets fautifs | **Corrige dans Kumu** (l'agent revalide l'export) |
| Merge de la vague (dépôt Git) | **Fait** (merge de la branche), après sa propre vérification | **Valide le merge** |
| Visualisation (Kumu) | Exporte | **Interprète, anime** |

!!! note "Le raisonneur prend du temps"

    Le contrôle de cohérence complet (raisonneur HermiT) charge le pont, ses imports, le thésaurus et les ABox, puis raisonne sur l'ensemble. La durée croît avec la taille de l'ABox, de quelques minutes à la première vague à davantage au fil de l'enquête. En cours de vague, l'agent itère en mode rapide (contrôles d'additivité et d'informations minimales, quasi immédiats), le passage complet du raisonneur se fait **une fois, à la clôture de la vague**, en tâche de fond.

Votre poste de travail à installer est présenté dans [les prérequis](../../installation/prerequis.md).

[^narrative-model]: Modèle narratif inspiré de Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. CMN 2016. Narragora adapte la triade fabula/narration/plot aux besoins de l'enquête SNA (voir la présentation du [module narratif](https://cidoc-crm.org/Resources/steps-towards-a-formal-ontology-of-narratives)).
