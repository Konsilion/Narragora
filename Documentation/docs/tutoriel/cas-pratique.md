# Cas pratique : une vague d'enquête de bout en bout

Ce tutoriel suit une vague d'enquête complète avec Narragora, du cadrage initial à la clôture de la vague. La vague d'enquête se déroule dans la bibliothèque Zotero de l'enquête, étape par étape, et le merge de sa branche Git ramène le tout sur le dépôt à la clôture.

La vue d'ensemble du parcours se lit dans [la page d'entrée du tutoriel](index.md), la doctrine complète dans [la logique système](../dispositif/logique-systeme/logique-systeme.md).

Le cas d'illustration, Narragora valant pour tout couple territoire/thématique confié à une vague d'enquête, est la question **« Quels acteurs se sont mobilisés autour de la gestion de l'eau sur le territoire du SCoT grenoblois ? »**

Les étapes 0 à 3 existent en deux versions, **pilotée par l'agent** ou **pilotée par l'humain**. Choisissez la version avec les onglets de chaque étape.

## Le principe de travail

On travaille toujours **à partir d'énoncés** (textes libres, comptes rendus, articles, notes de terrain), jamais à partir des classes de l'ontologie. L'ontologie est une grille de lecture. L'énoncé est le matériau.

!!! abstract "La règle d'or"

    > Un énoncé n'est jamais une information flottante : c'est un ensemble de propositions que quelqu'un porte sur des événements, inscrites dans un récit. Peupler l'ontologie, c'est rendre explicites ces quatre dimensions.

La grille de peuplement (dépouiller, ancrer, proposer, situer) est détaillée dans [Peupler l'ontologie](peupler-ontologie.md). Cette page montre comment ils s'enchaînent sur un cas réel, et **quand utiliser chaque outil** de Narragora. Chaque étape pilotée par l'agent mobilise une **skill** du profil d'enquête, présentée dans la section [Ressources : Hermes Agent, Profils Enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-strategie.md).

Les trois scripts de la vague (`individus_population.py`, `verif_individus.py`, `commits_population.py`) sont portés par la documentation, dans `docs/assets/hermes-agent/profil-enquete/tools/`.

## Étape 0 : Établir la stratégie d'enquête

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Hermes Agent</span>
    </div>

    L'enquêteur formule le prompt d'enquête et le dépose, avec le premier corpus, dans la collection « 1 - Strategie & Corpus initial » du dossier de la vague. À partir de ces éléments, l'agent propose un **fichier de cadrage**, le cahier des charges qui pilote la vague d'enquête.

    **Rôle humain : corriger et valider le cadrage.** C'est la première intervention du human in the loop, on ajuste les requêtes, on en ajoute, on en retire, jusqu'à validation.

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Moteur de recherche</span>
    </div>

    L'enquêteur formule la question d'enquête et la dépose, avec le premier corpus, dans la collection « 1 - Strategie & Corpus initial » du dossier de la vague. Il établit lui-même le **fichier de cadrage**, en s'appuyant sur ses connaissances du terrain, ses contacts, les veilles existantes, et note les requêtes retenues.

    **Rôle humain : formuler et arbitrer.** C'est la même intervention que dans la version IA, mais ici sans proposition de l'agent à corriger, l'enquêteur écrivant le cadrage de bout en bout.

## Étape 1 : Enquêter sur le web

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Brave Search</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag">Crawl4ai</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag">MinerU</span>
    </div>

    1. L'agent exécute les requêtes web corrigées (Brave Search) et collecte les URLs.
    2. Il crawl et scrape le web (Crawl4ai), en collectant des pages, PDF, comptes rendus, articles, rapports, contenus média.
    3. Les PDF sont convertis en Markdown (MinerU), qu'ils viennent du crawl ou du corpus initial déposé dans Zotero.

    **Résultat : un ensemble d'inscriptions** déposées dans le dossier de la vague, dans Zotero.

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Recherche web manuelle</span>
    <span class="tool-tag">Zotero</span>
    <span class="tool-tag">Extraction PDF</span>
    </div>

    1. L'enquêteur exécute lui-même les requêtes web et dépouille les résultats, source par source.
    2. Il collecte à la main les pages, PDF, comptes rendus, articles, rapports, contenus média, et les range dans le dossier de la vague, dans Zotero.
    3. Les PDF utiles sont convertis en Markdown au cas par cas, au fil du dépouillement.

    **Rôle humain : dépouiller et classer.** La collecte est plus lente mais l'enquêteur lit en même temps qu'il collecte, et repère d'emblée ce qui compte dans chaque source.

    **Résultat : un ensemble d'inscriptions** déposées dans le dossier de la vague, dans Zotero.

!!! tip "Qu'est-ce qu'une inscription ?"

    Une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule (article, rapport, loi, courriel, carte, enregistrement...). Chaque inscription est typée (article de presse, entretien, carte...) par le thésaurus de Narragora.

## Étape 2 : Mettre en récit

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Hermes Agent</span>
    </div>

    À partir des inscriptions, l'agent rédige une **narration**, l'histoire de la mobilisation autour de l'eau sur le territoire (qui a fait quoi, quand, avec quels effets). Cette narration mobilise des entités qui ont des relations entre elles.

    **Rôle humain : relire la narration.** On ne cherche pas la perfection littéraire. On vérifie que l'histoire est fidèle aux inscriptions, qu'aucun événement majeur ne manque, qu'aucune affirmation ne sort des sources.

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Carnet de l'enquêteur</span>
    </div>

    À partir des inscriptions, l'enquêteur rédige lui-même la **narration**, l'histoire de la mobilisation autour de l'eau sur le territoire (qui a fait quoi, quand, avec quels effets). Même exigence que pour l'agent. La narration ne mobilise que des entités et des relations, et chaque affirmation renvoie à une inscription.

    **Rôle humain : écrire puis relire.** La plume est humaine du premier au dernier mot. La relecture devient une relecture d'auteur, en vérifiant la fidélité aux sources et la complétude des événements.

## Étape 3 : Peupler l'ontologie

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag tool-tag--code">individus_population.py</span>
    </div>

    Sur la base de la narration, le script de peuplement (modèle zai-glm-5-3-Flash, multimodal) propose des **entités et relations** (acteurs, événements, participations, inscriptions, positions...) et les écrit dans le fichier `individus.ttl`, en équivalence avec la narration.

    **Rôle humain : valider les déclarations justificatives.** Chaque assertion doit renvoyer à un fragment d'inscription, c'est ici que s'applique la [grille de peuplement](peupler-ontologie.md).

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Kumu</span>
    </div>

    L’enquêteur saisit lui-même les **entités et relations** dans Kumu. La saisie part des énoncés et inscriptions de la vague, jamais des classes de l’ontologie (le [principe de travail](#le-principe-de-travail) vaut pour les deux voies). L’agent vérifie ensuite l’export.

    **Rôle humain : saisir et sourcer.** La saisie manuelle suit la [grille de peuplement](peupler-ontologie.md) à l'identique, chaque affirmation renvoyant à un fragment d'inscription et à son acte de signature E13 (*P14* qui asserte, l'enquêteur qui saisit, *P4* la vague d'enquête).

La grille s'applique dans les deux voies.

- **Dépouiller** : chaque mention de la narration est-elle typée correctement (événement, acteur, lieu, inscription, mesure) ?
- **Ancrer** : chaque proposition est-elle rattachée à un événement, avec ses participants et ses effets ?
- **Proposer** : chaque affirmation est-elle décomposée en proposition élémentaire, sourcée par un fragment, et reliée à son acte de signature **E13** (*P14* qui asserte, l'agent ou l'enquêteur, *P4* la vague d'enquête) ?
- **Situer** : chaque événement est-il rattaché au récit de l'enquête ?

## Étape 4 : Surveiller l'ontologie

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

La vérification de cohérence est **portée par l'agent, et par lui seul**. Narragora doit rester accessible, et cette étape repose sur une logique informatique, pas sur la manipulation manuelle d'un éditeur d'ontologie. L'agent charge le fichier `individus.ttl` avec l'ontologie et lance la vérification, sans choix ni configuration de la part de l'utilisateur.

??? note "Sous le capot"

    Les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, GeoSPARQL, OWL-Time) **embarquent les vocabulaires nécessaires**. L'agent mobilise le raisonneur adapté à ce que l'ontologie embarque.

En cas d'incohérence détectée, l'agent **signale les triplets fautifs en précisant les informations incohérentes**. Il ne modifie pas lui-même le fichier des individus. L'humain corrige directement dans Kumu, l'agent vérifie ensuite le fichier exporté, jusqu'à ce que les modifications soient valides. Les déclarations (E13) ne sont enregistrées dans l'ontologie qu'une fois ces modifications validées.

!!! warning "Incohérence post-Kumu"

    La vérification ne s'arrête pas à la sortie du peuplement. Si une incohérence est détectée par l'agent **après la visualisation ou la manipulation du graphe dans Kumu** (étape 5), l'humain est de même sollicité pour la corriger. L'agent veille en continu sur la cohérence de la base.

## Étape 5 : Visualiser le graphe

<div class="step-tools" markdown>
<span class="tool-tag">Kumu</span>
</div>

L'export vers Kumu produit la carte du réseau (les acteurs, leurs liens, les clusters). C'est le moment de l'analyse SNA proprement dite.

- **Diagnostiquer la structure** : le réseau est-il centralisé autour d'un acteur dominant ? Fragmenté en clusters ?
- **Comprendre les dynamiques** : quels liens favorisent la collaboration ? Où sont les blocages ?
- **Situer les acteurs** : qui sont les intermédiaires (brokers) ? Qui est central ? Qui est périphérique ?

**Rôle humain : interpréter et agir.** Le diagnostic débouche sur le network weaving (quelles connexions créer, quels intermédiaires renforcer, quelles inscriptions faire circuler).

## Récapitulatif : quel outil, quand ?

| Étape | Outil | Piloté par |
|---|---|---|
| Stratégie d'enquête | Hermes (IA) ou recherche manuelle | Agent, **corrigé par l'humain**, ou Humain |
| Recherche web | Brave Search (IA) ou moteur de recherche | Agent ou Humain |
| Crawl / scrape | Crawl4ai (IA) ou collecte manuelle | Agent ou Humain |
| Conversion PDF | MinerU (IA) ou extraction manuelle | Agent ou Humain |
| Narration | Hermes (IA) ou carnet de l'enquêteur | Agent, **relu par l'humain**, ou Humain |
| Peuplement | individus_population.py (IA) ou Kumu (saisie manuelle) | Agent, **validé par l'humain**, ou Humain |
| Surveillance de la cohérence | verif_individus.py (raisonneur HermiT, additivité, infos minimales) | L'agent **vérifie seul** et signale les triplets fautifs. L'**humain corrige dans Kumu**, puis l'agent revalide l'export |
| Merge de la vague | Merge de la branche, consigné dans `commits.ttl` par commits_population.py | Agent, **après sa vérification**. Merge validé par l'humain |
| Visualisation | Kumu | Humain |
| Mémoire entre sessions | Hindsight | Agent |
| Lieu de travail de la vague | Zotero | Les deux |

---

Passer aux détails méthodologiques dans [Peupler l'ontologie](peupler-ontologie.md).
