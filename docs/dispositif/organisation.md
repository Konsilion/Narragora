---
title: Logique système
---

# Comment s'organise le dispositif

Le dispositif s'organise en **quatre zones** : le cœur du système (Hermes Agent), les services informatiques auto-hébergés, les services externes, et la base de connaissances. Les flux distinguent ce qui est **piloté par l'agent IA** de ce qui est **piloté par l'humain** (human in the loop).

## Vue d'ensemble

<figure markdown>
  ![Configuration logicielle du dispositif kNOW-HOW +4°C](../assets/Configuration_logicielle.gif){ loading=lazy }
  <figcaption>Configuration logicielle — kNOW-HOW +4°C, Social Network Analysis : les quatre zones du dispositif et les flux, pilotés par l'agent IA ou par l'humain (human in the loop).</figcaption>
</figure>

## Les quatre zones

### 1. Le cœur : le harness Hermes Agent

L'agent (modèle zai-glm-5-3) est l'orchestrateur. Il est configuré par le **profil unique du dispositif**, qui l'accompagne autant sur la conduite de l'enquête (stratégies, requêtes web, analyse de réseau) que sur la compréhension de l'ontologie (peuplement, entités et relations, cohérence). C'est lui qui pilote les autres services, formule les stratégies d'enquête et rédige les narrations.

### 2. Les services informatiques auto-hébergés

| Service | Rôle |
|---|---|
| **Zotero kNOW-HOW +4°C** | La bibliothèque partagée : prompts de base, inscriptions remontées par vague, dossiers de contexte des agents, résultats (`individus.ttl`) et leur documentation |
| **Hindsight** | La mémoire long terme de l'agent (zai-glm-5-2 + mistral-embed) : actualisation du contexte entre les sessions |
| **ontology_population.py** | Le script de peuplement (zai-glm-5-3-flash, multimodal) : transforme les narrations en entités et relations |
| **Ontologies CIDOC CRM** | Le formalisme : `ontologie.ttl` et les contraintes SWRL qui garantissent la cohérence du graphe |

### 3. Les services informatiques externes

| Service | Rôle |
|---|---|
| **Brave Search** | La recherche web qui alimente les stratégies d'enquête |
| **Crawl4ai** | Le crawling et le scraping du web (pages, PDF, contenus média) |
| **MinerU** | La conversion PDF → Markdown pour rendre les documents exploitables |
| **Mistral AI** | Le fournisseur LLM (CNRS Emmy) |
| **kumu.io** | La visualisation du graphe Social Network Analysis |

### 4. La base de connaissances

Le résultat : le fichier `individus.ttl` peuplé, sa documentation (les récits `Narrative` qui justifient les assertions), et le graphe visualisable dans Kumu.

## Le flux d'une vague d'enquête

Une vague d'enquête est un acte de **création** d'une **narration** : l'agent cherche à raconter l'enquête dans une histoire, en mobilisant des récits autour d'événements[^narrative-model].

!!! info "Narration vs récits"

    - Les **récits** (*Narrative*) sont « ce qui est raconté » : ils se composent d'événements.
    - La **narration** (*Narration*) est « comment c'est raconté » : pour un agent IA, c'est la logique logicielle associée.

Le flux en deux boucles :

### Boucle pilotée par l'agent IA

1. **Requêtes web corrigées**, le prompt d'enquête amène l'agent à définir une stratégie d'enquête pour identifier les événements sur le territoire (ex. le SCoT grenoblois) qui ont traité les sujets de l'enquête. La stratégie est corrigée par l'enquêteur.
2. **URLs automatiques**, sur la base de la stratégie, l'agent crawl et scrape le web via Crawl4ai à la recherche d'inscriptions (PDF, pages web, comptes rendus, articles, rapports, contenus média).
3. **Fichiers Markdown automatiques**, les PDF trouvés dans les URLs sont convertis par MinerU ; les URLs sont converties en Markdown.
4. **Entités & relations automatiques**, à partir des inscriptions identifiées (récits), l'agent constitue une narration ; sur la base de sa narration, il mobilise des entités qui ont des relations entre elles. C'est ce mapping que le script `ontology_population.py` traduit en équivalence entre la narration et la base de connaissance (`individus.ttl`).

### Boucle pilotée par l'humain

1. **Narrative de l'enquête**, l'enquêteur relit la narration produite et la corrige.
2. **Déclarations justificatives / Entités & relations corrigées**, chaque affirmation de la narration doit être justifiée par un fragment d'inscription ; l'enquêteur valide ou corrige les entités et relations proposées.

!!! note "Rôle de Zotero dans le flux"

    Zotero est le pivot : les inscriptions remontées par vague y sont stockées (un dossier par vague `<Evenement>`, avec les fichiers de contexte des agents (KVcache, Entry, Output)). Ces fichiers aboutissent au `individus.ttl` `<Resultat>`, accompagné de sa documentation `<Collection>` qui présente les récits justifiant les assertions. Zotero alimente aussi directement **Kumu** pour la visualisation du graphe, et **Hindsight** pour l'actualisation du contexte de l'agent.

---

## Rôles : qui fait quoi ?

| Étape | Agent IA | Humain |
|---|---|---|
| Stratégie d'enquête | Propose | **Corrige et valide** |
| Crawl / scrape | Fait (Crawl4ai) | — |
| Conversion (MinerU) | Fait | — |
| Narration | Rédige | **Relit et corrige** |
| Entités & relations | Propose | **Valide** |
| Peuplement (`individus.ttl`) | Fait (`ontology_population.py`) | — |
| Cohérence (vérification ontologique) | Vérifie et **s'autocorrige** | **Corrige si l'incohérence persiste** |
| Visualisation (Kumu) | Exporte | **Interprète, anime** |

Votre poste de travail à installer : [les prérequis](../installation/prerequis.md).

---

[^narrative-model]: Modèle narratif inspiré de Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. CMN 2016. Le dispositif adapte la triade fabula/narration/plot aux besoins de l'enquête SNA : voir la présentation du [module narratif](https://cidoc-crm.org/Resources/steps-towards-a-formal-ontology-of-narratives).
