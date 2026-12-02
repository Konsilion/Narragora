---
title: Vue d'ensemble
---

# Conduire une enquête avec Narragora

Cette page ouvre la section Tutoriel. Elle présente la grammaire de l'enquête avec Narragora, la répartition des rôles entre l'agent et l'humain, puis le parcours en sept étapes, de la mise en place de l'enquête à l'enchaînement des vagues. La doctrine complète vit dans [la logique système](../dispositif/logique-systeme/logique-systeme.md). Cette page n'en porte que les échos utiles au parcours.

La section compte cinq pages.

- **Cette vue d'ensemble**, la grammaire de l'enquête et le plan du parcours.
- **[Créer une enquête](creer-enquete.md)**, la mise en place d'une enquête sur le poste : la création par le profil Narragora, l'initialisation par le profil Enquête.
- **[Mener la vague d'enquête](mener-vague-enquete.md)**, une vague d'enquête complète, du cadrage initial à la clôture de la vague, étape par étape avec les outils.
- **[Clôturer une vague](cloturer-une-vague.md)**, la séquence de clôture détaillée : les commits de la vague, le merge vers la branche principale et le contrôle d'additivité.
- **[Scinder une enquête](scinder-enquete.md)**, le moment où le travail en cours cesse d'être une vague et devient une nouvelle enquête.

La grille de peuplement (dépouiller, ancrer, proposer, situer) vit dans [Peupler l'ontologie](peupler-ontologie.md), servie dans la section [Ontologies](../ressources/ontologies/pont-ontologies.md) des Ressources.

Lisez d'abord cette page, qui sert de plan. Mettez ensuite l'enquête en place avec [Créer une enquête](creer-enquete.md). Déroulez [Mener la vague d'enquête](mener-vague-enquete.md) de haut en bas, puis enchaînez les vagues. Gardez la grille de peuplement à portée de main pendant l'étape 3.

Le fil de la page mobilise un cas d'illustration, à savoir la gestion de l'eau sur le territoire du SCoT grenoblois.

Narragora vaut pour tout triptyque territoire/thématique/temps confié à une enquête. Le cas grenoblois n'en est qu'un exemple parmi d'autres.

## La grammaire de l'enquête

Une enquête avance par vagues successives. Une vague d'enquête est l'unité de travail de Narragora : elle part d'une question posée sur un territoire et aboutit à un graphe peuplé, vérifié et visualisé. Chaque vague mergée enrichit le graphe de l'enquête et discute les précédentes, jusqu'à ce que la question posée soit tenue ou que le travail en cours appelle une enquête à part ([Scinder une enquête](scinder-enquete.md)).

La grammaire d'une vague tient en six mécanismes, chacun renvoyant à sa section de la logique système.

- **Une branche par vague.** Chaque vague d'enquête est une nouvelle branche Git de l'enquête ([la grammaire Git du protocole](../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)).
- **Tout se déroule dans Zotero.** La vague vit de bout en bout dans la bibliothèque Zotero de groupe de l'enquête, avec l'humain dedans ([le flux d'une vague d'enquête](../dispositif/logique-systeme/logique-systeme.md#le-flux-dune-vague-denquete)).
- **Deux racines.** La bibliothèque sépare les dossiers racines « en cours » et « terminées », les vagues en construction et de négociation d'un côté, les vagues mergées de l'autre ([le rôle de Zotero dans le flux](../dispositif/logique-systeme/logique-systeme.md#le-flux-dune-vague-denquete)).
- **Des collections de phase.** Le dossier de la vague en cours porte les collections « 1 - Strategie & Corpus initial », « 2 - Enquete & Corpus final » et « 3 - Narration & Graphe », où les étapes déposent leurs résultats ([le flux d'une vague d'enquête](../dispositif/logique-systeme/logique-systeme.md#le-flux-dune-vague-denquete)). Le dossier est recopié depuis le gabarit `vague-template/` du dossier `Bases de connaissance/Bibliotheque/` du dépôt, qui porte la structure seule, aucune information d'état de la bibliothèque.
- **La clôture par merge.** Le merge de la branche ramène la vague sur le dépôt Git de l'enquête, créé depuis le template officiel des enquêtes ([la boucle pilotée par l'humain](../dispositif/logique-systeme/logique-systeme.md#boucle-pilotee-par-lhumain)).
- **Non négociable après le merge.** La vague mergée ne se renégocie plus, discutable uniquement par les vagues suivantes ([le rôle de Zotero dans le flux](../dispositif/logique-systeme/logique-systeme.md#le-flux-dune-vague-denquete)).

Les termes du parcours (vague, inscription, narration, récit) sont définis dans le [glossaire](../ressources/glossaire.md).

## Qui fait quoi

Les étapes 0 à 3 existent en deux voies, **Avec IA** et **Sans IA**, présentées en onglets dans [Mener la vague d'enquête](mener-vague-enquete.md). Les étapes 4 à 6 suivent le même déroulé dans les deux voies.

| Voie | Déroulé des étapes 0 à 3 |
|---|---|
| **Avec IA** | L'agent propose la stratégie d'enquête, collecte les inscriptions sur le web, rédige la narration et peuple l'ontologie. L'humain corrige et valide à chaque étape. |
| **Sans IA** | L'enquêteur établit la stratégie, collecte à la main, rédige au carnet et saisit les entités et relations dans Kumu. L'agent vérifie ensuite l'export. |

L'humain reste dans la boucle dans les deux voies (human in the loop). Il intervient à cinq moments clés.

1. **Corriger la stratégie** d'enquête, à l'étape 0.
2. **Relire la narration**, à l'étape 2.
3. **Valider les entités et relations** du peuplement, à l'étape 3.
4. **Corriger dans Kumu** les incohérences signalées par l'agent, à l'étape 4.
5. **Demander la clôture** et valider le merge, à l'étape 6.

??? note "Ce que l'agent porte seul"

    La vérification de cohérence de l'ontologie est portée par l'agent, et par lui seul. En cas d'incohérence, il signale les triplets fautifs, sans modifier lui-même le fichier des individus. La correction se fait dans Kumu, puis l'agent revalide l'export.

    La mémoire entre les sessions reste du côté de l'agent, qui écrit seul dans Hindsight ce qui doit être retenu de la vague.

Le tableau complet des rôles, étape par étape, vit dans la [logique système](../dispositif/logique-systeme/logique-systeme.md#roles-qui-fait-quoi).

## Les étapes du parcours

Le parcours compte sept étapes, numérotées de 0 à 6. Chaque ligne du tableau mène à l'étape correspondante de [Mener la vague d'enquête](mener-vague-enquete.md), avec l'outil principal.

| Étape | Outil principal |
|---|---|
| **0.** [Établir la stratégie d'enquête](mener-vague-enquete.md#etape-0-etablir-la-strategie-denquete) | Hermes Agent, ou moteur de recherche |
| **1.** [Enquêter sur le web](mener-vague-enquete.md#etape-1-enqueter-sur-le-web) | Brave Search, Crawl4AI et MinerU, ou collecte manuelle |
| **2.** [Mettre en récit](mener-vague-enquete.md#etape-2-mettre-en-recit) | Hermes Agent, ou carnet de l'enquêteur |
| **3.** [Peupler l'ontologie](mener-vague-enquete.md#etape-3-peupler-lontologie) | `peupler-individus.py`, ou saisie dans Kumu |
| **4.** [Surveiller l'ontologie](mener-vague-enquete.md#etape-4-surveiller-lontologie) | `verifier-individus.py`, l'agent vérifie seul |
| **5.** [Visualiser le graphe](mener-vague-enquete.md#etape-5-visualiser-le-graphe) | Kumu |
| **6.** [Clôturer la vague](cloturer-une-vague.md) | Merge de la branche, consigné par `consigner-cloture-vague.py` |

Les étapes 0 à 3 se lisent dans la voie choisie, via les onglets de la page [Mener la vague d'enquête](mener-vague-enquete.md).

Les étapes 4 à 6 sont communes aux deux voies (voir [Qui fait quoi](#qui-fait-quoi)).

## Avant de commencer

Avant une première vague, deux pages préparent le terrain.

- **Le poste à installer.** Docker, git et Hermes Desktop, puis les comptes et clés des services en ligne. Le gestuel complet vit dans [Prérequis](../installation/prerequis.md).
- **L'enquête à mettre en place.** Le profil Enquête au nom de l'enquête, le dépôt Git créé depuis le template officiel des enquêtes, la bibliothèque Zotero de groupe et l'instance LightRAG. Le gestuel complet vit dans les skills : création ([Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)), initialisation ([Initialiser l'enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md)), le parcours pas à pas dans [Créer une enquête](creer-enquete.md).
- **Une enquête existante à rejoindre.** L'accès à la bibliothèque Zotero de groupe et au dépôt Git de l'enquête se demande à l'équipe. Le profil Narragora clone ensuite le dépôt ([Prérequis](../installation/prerequis.md), [Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)).

---

!!! tip "Dérouler le parcours"

    Ouvrez [Mener la vague d'enquête](mener-vague-enquete.md) et déroulez la première vague de bout en bout, du prompt initial au merge de la branche.
