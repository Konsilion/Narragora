# Cas pratique : une vague d'enquête de bout en bout

Ce tutoriel suit une vague d'enquête complète, du prompt initial au graphe visualisé. Le cas : **« Quels acteurs se sont mobilisés autour de la gestion de l'eau sur le territoire du SCoT grenoblois ? »**

## Le principe de travail

On travaille toujours **à partir d'énoncés** (textes libres, comptes rendus, articles, notes de terrain), jamais à partir des classes de l'ontologie. L'ontologie est une grille de lecture ; l'énoncé est le matériau.

!!! abstract "La règle d'or"

    > Un énoncé n'est jamais une information flottante : c'est un ensemble de propositions que quelqu'un porte sur des événements, inscrites dans un récit. Peupler l'ontologie, c'est rendre explicites ces quatre dimensions.

Les quatre gestes (dépeuiller, ancrer, proposer, situer) sont détaillés dans [les quatre gestes](quatre-gestes.md). Cette page montre comment ils s'enchaînent sur un cas réel, et **quand utiliser chaque outil** du dispositif.

## Étape 0 : Lancer la vague

**Outil : Hermes Agent**

L'enquêteur formule le prompt d'enquête et le confie à l'agent. L'agent propose une **stratégie d'enquête** : la liste des requêtes web à mener pour identifier les événements du territoire liés au sujet.

**Rôle humain : corriger la stratégie.** C'est la première intervention du human in the loop, on ajuste les requêtes, on en ajoute, on en retire.

## Étape 1 : Ramener les inscriptions

**Outils : Brave Search → Crawl4ai → MinerU** *(piloté par l'agent)*

1. L'agent exécute les requêtes web corrigées (Brave Search) et collecte les URLs.
2. Il crawl et scrape le web (Crawl4ai) : pages, PDF, comptes rendus, articles, rapports, contenus média.
3. Les PDF trouvés sont convertis en Markdown (MinerU).

**Résultat : un ensemble d'inscriptions** déposées dans le dossier de la vague, dans Zotero.

!!! tip "Qu'est-ce qu'une inscription ?"

    Une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule : article, rapport, loi, courriel, carte, enregistrement... Chaque inscription est typée (article de presse, entretien, carte...) par le thésaurus du dispositif.

## Étape 2 : Laisser l'agent narrer

**Outil : Hermes Agent**

À partir des inscriptions, l'agent rédige une **narration** : l'histoire de la mobilisation autour de l'eau sur le territoire (qui a fait quoi, quand, avec quels effets). Cette narration mobilise des entités qui ont des relations entre elles.

**Rôle humain : relire la narration.** On ne cherche pas la perfection littéraire : on vérifie que l'histoire est fidèle aux inscriptions, qu'aucun événement majeur ne manque, qu'aucune affirmation ne sort des sources.

## Étape 3 : Peupler l'ontologie

**Outil : ontology_population.py (zai-glm-5-3-flash, multimodal)**

Sur la base de la narration, le script de peuplement propose des **entités et relations** (acteurs, événements, participations, inscriptions, positions...) et les écrit dans le fichier `individus.ttl`, en équivalence avec la narration.

**Rôle humain : valider les déclarations justificatives.** Chaque assertion doit renvoyer à un fragment d'inscription, c'est ici qu'on applique les [quatre gestes](quatre-gestes.md) :

- **Dépeuiller** : chaque mention de la narration est-elle typée correctement (événement, acteur, lieu, inscription, mesure) ?
- **Ancrer** : chaque proposition est-elle rattachée à un événement, avec ses participants et ses effets ?
- **Proposer** : chaque affirmation est-elle décomposée en proposition élémentaire, sourcée par un fragment ?
- **Situer** : chaque événement est-il rattaché au récit de l'enquête ?

## Étape 4 : Vérifier la cohérence

**Outil : Hermes Agent (vérification ontologique)**

La vérification de cohérence est **portée par l'agent** : le dispositif doit rester accessible, et cette étape repose sur une logique informatique et d'autocorrection, pas sur la manipulation manuelle d'un éditeur d'ontologie. L'agent charge le fichier `individus.ttl` avec l'ontologie et lance la vérification, sans choix ni configuration de la part de l'utilisateur.

??? note "Sous le capot"

    Les **vérificateurs et raisonneurs nécessaires sont déjà définis par les ontologies du dispositif** (CIDOC CRM et ses extensions, GeoSPARQL, OWL-Time, contraintes SWRL) : l'agent mobilise le raisonneur pertinent selon ce que l'ontologie embarque.

En cas d'incohérence détectée, l'agent **tente d'abord l'autocorrection** (corriger l'assertion fautive, réaligner le peuplement sur la narration). Seule une incohérence qui résiste à l'autocorrection est **remontée à l'humain** pour correction.

!!! warning "Incohérence post-Kumu"

    La vérification ne s'arrête pas à la sortie du peuplement : si une incohérence est détectée par l'agent **après la visualisation ou la manipulation du graphe dans Kumu** (étape 5), l'humain est de même sollicité pour la corriger. L'agent veille en continu sur la cohérence de la base.

## Étape 5 : Visualiser et interpréter

**Outil : Kumu**

L'export vers Kumu produit la carte du réseau : les acteurs, leurs liens, les clusters. C'est le moment de l'analyse SNA proprement dite :

- **Diagnostiquer la structure** : le réseau est-il centralisé autour d'un acteur dominant ? Fragmenté en clusters ?
- **Comprendre les dynamiques** : quels liens favorisent la collaboration ? Où sont les blocages ?
- **Situer les acteurs** : qui sont les intermédiaires (brokers) ? Qui est central ? Qui est périphérique ?

**Rôle humain : interpréter et agir.** Le diagnostic débouche sur le network weaving : quelles connexions créer, quels intermédiaires renforcer, quelles inscriptions faire circuler.

## Récapitulatif : quel outil, quand ?

| Étape | Outil | Piloté par |
|---|---|---|
| Stratégie d'enquête | Hermes | Agent, **corrigé par l'humain** |
| Recherche web | Brave Search | Agent |
| Crawl / scrape | Crawl4ai | Agent |
| Conversion PDF | MinerU | Agent |
| Narration | Hermes | Agent, **relu par l'humain** |
| Peuplement | ontology_population.py | Agent, **validé par l'humain** |
| Cohérence | Vérification ontologique, pilotée par l'agent | Agent (autocorrection), **humain si incohérence persistante** |
| Visualisation | Kumu | Humain |
| Mémoire entre sessions | Hindsight | Agent |
| Stockage partagé | Zotero | Les deux |

---

Passer aux détails méthodologiques : [les quatre gestes](quatre-gestes.md).
