---
title: Logique logicielle
---

# Comment s'organise Narragora

Narragora s'organise en **quatre zones**, à savoir le cœur du système (Hermes Agent), les services locaux, les services en ligne, et la base de connaissance. Les flux distinguent ce qui est **piloté par l'agent IA** de ce qui est **piloté par l'humain** (human in the loop).

## Vue d'ensemble

<figure markdown>
  ![Configuration logicielle de Narragora](../../../assets/gifs/Configuration_logicielle.gif){ loading=lazy }
  <figcaption>Configuration logicielle de Narragora.</figcaption>
</figure>

## Les quatre zones

### 1. Le cœur, le harness Hermes Agent

L'agent (le modèle du poste et son niveau de raisonnement, réglés dans [`narragora-config.yaml`](../../ressources/services-en-ligne/fournisseur-llm.md) au choix de l'utilisateur) est l'orchestrateur. Il est configuré par le **profil Narragora** de Narragora, un profil unique qui porte toutes les enquêtes, et qui l'accompagne autant sur la conduite de l'enquête (stratégies, requêtes web, analyse de réseau) que sur la compréhension de l'ontologie (peuplement, entités et relations, cohérence). Le mainteneur du dispositif travaille avec le même profil, son droit d'écriture sur le dépôt officiel se gère côté GitHub avec ses outils de gestion et de modération, le profil pointe sur ce dépôt comme il pointe sur Zotero. Le profil est auto-porteur : il déploie la stack des services locaux à l'installation, ajoute au compose le bloc profilé d'une enquête à son ouverture, initialise et conduit les enquêtes. Plusieurs enquêtes simultanées partagent la même stack. L'agent pilote les autres services, formule les stratégies d'enquête et rédige les narrations.

### 2. Les services locaux

<table>
  <thead>
    <tr>
      <th>Outil</th>
      <th>À quoi ça sert</th>
      <th class="pastille-col">Open source</th>
      <th class="pastille-col">Alternatives</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>LightRAG</strong></td><td>Consultation de la connaissance</td><td class="pastille-col"><span class="pastille pastille--carree pastille--vert"></span></td><td class="pastille-col"><span class="pastille pastille--orange"></span></td></tr>
    <tr><td><strong>Hindsight</strong></td><td>Mémoire long terme</td><td class="pastille-col"><span class="pastille pastille--carree pastille--vert"></span></td><td class="pastille-col"><span class="pastille pastille--jaune"></span></td></tr>
    <tr><td><strong>Crawl4AI</strong></td><td>Crawl / scrape</td><td class="pastille-col"><span class="pastille pastille--carree pastille--vert"></span></td><td class="pastille-col"><span class="pastille pastille--jaune"></span></td></tr>
    <tr><td><strong>individu.py</strong></td><td>Peuplement</td><td class="pastille-col"><span class="pastille pastille--carree pastille--gris"></span></td><td class="pastille-col"><span class="pastille pastille--rouge"></span></td></tr>
    <tr><td><strong>verifier-individus.py</strong></td><td>Vérification (raisonneur, additivité, infos minimales)</td><td class="pastille-col"><span class="pastille pastille--carree pastille--gris"></span></td><td class="pastille-col"><span class="pastille pastille--rouge"></span></td></tr>
    <tr><td><strong>consigner-cloture-vague.py</strong></td><td>Clôture de la vague dans <code>commits.ttl</code></td><td class="pastille-col"><span class="pastille pastille--carree pastille--gris"></span></td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td></tr>
    <tr><td><strong>chunk.py</strong></td><td>Chunks de citation des assertions</td><td class="pastille-col"><span class="pastille pastille--carree pastille--gris"></span></td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td></tr>
    <tr><td><strong>assertion.py</strong></td><td>Assertions de la narration (items Zotero, chips vers les chunks)</td><td class="pastille-col"><span class="pastille pastille--carree pastille--gris"></span></td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td></tr>
    <tr class="legende"><td colspan="4">Open source : <span class="pastille pastille--carree pastille--vert"></span> open source · <span class="pastille pastille--carree pastille--orange"></span> partiellement · <span class="pastille pastille--carree pastille--rouge"></span> fermé · <span class="pastille pastille--carree pastille--gris"></span> conçu par Narragora</td></tr>
    <tr class="legende"><td colspan="4">Alternatives : <span class="pastille pastille--vert"></span> simple câblage · <span class="pastille pastille--jaune"></span> une skill à adapter · <span class="pastille pastille--orange"></span> des mécaniques à reprendre · <span class="pastille pastille--rouge"></span> pas d'alternative simple</td></tr>
  </tbody>
</table>

Les services tournent dans la stack Docker du poste, les cinq scripts de la vague sont portés par le dépôt officiel cloné ([Installation](../../installation/logiciels.md)), le fonctionnement détaillé de chaque service dans les pages de [Ressources](../../ressources/services-locaux/docker-compose/narragora.md).

### 3. Les services en ligne

<table>
  <thead>
    <tr>
      <th>Outil</th>
      <th>À quoi ça sert</th>
      <th class="pastille-col">Open source</th>
      <th class="pastille-col">Alternatives</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Fournisseur LLM</strong></td><td>Le modèle qui fait tourner l'agent</td><td class="pastille-col"><span class="pastille pastille--carree pastille--orange"></span></td><td class="pastille-col"><span class="pastille pastille--vert"></span></td></tr>
    <tr><td><strong>Brave Search</strong></td><td>Recherche web</td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td><td class="pastille-col"><span class="pastille pastille--vert"></span></td></tr>
    <tr><td><strong>MinerU</strong></td><td>PDF → Markdown</td><td class="pastille-col"><span class="pastille pastille--carree pastille--vert"></span></td><td class="pastille-col"><span class="pastille pastille--jaune"></span></td></tr>
    <tr><td><strong>Kumu</strong></td><td>Visualisation et manipulation du graphe (saisie et correction manuelles)</td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td><td class="pastille-col"><span class="pastille pastille--orange"></span></td></tr>
    <tr><td><strong>Zotero</strong></td><td>Mémoire partagée</td><td class="pastille-col"><span class="pastille pastille--carree pastille--vert"></span></td><td class="pastille-col"><span class="pastille pastille--orange"></span></td></tr>
    <tr><td><strong>Forge Git</strong></td><td>Hébergement des dépôts (officiel et enquêtes)</td><td class="pastille-col"><span class="pastille pastille--carree pastille--rouge"></span></td><td class="pastille-col"><span class="pastille pastille--vert"></span></td></tr>
    <tr class="legende"><td colspan="4">Open source : <span class="pastille pastille--carree pastille--vert"></span> open source · <span class="pastille pastille--carree pastille--orange"></span> partiellement · <span class="pastille pastille--carree pastille--rouge"></span> fermé</td></tr>
    <tr class="legende"><td colspan="4">Alternatives : <span class="pastille pastille--vert"></span> simple câblage · <span class="pastille pastille--jaune"></span> une skill à adapter · <span class="pastille pastille--orange"></span> des mécaniques à reprendre · <span class="pastille pastille--rouge"></span> pas d'alternative simple</td></tr>
  </tbody>
</table>

Chaque service se branche par sa clé API à l'installation ([Installation](../../installation/logiciels.md)), le fonctionnement détaillé de chaque outil dans les pages de [Ressources](../../ressources/services-en-ligne/fournisseur-llm.md).

### La base de connaissance

La base de connaissance vit dans les **dépôts Git**, sous la catégorie « Bases de connaissance/ », que tout dépôt Narragora ou enquête porte et qui rassemble les éléments qui constituent la connaissance, les inscriptions et les processus de traduction associés au processus de co-production autour du dépôt. Le dépôt officiel de Narragora en est le point de convergence. La doctrine y distingue deux bases. La base « Documentation/ », git-native, existe dans tout dépôt, la documentation du dispositif dans le dépôt officiel, la documentation propre à l'enquête dans son dépôt, née d'un scaffold Zensical minimal embarqué par le template. Les deux ne se valent pas, sans hiérarchie entre elles. Les ajouts propres aux enquêtes au fil de l'eau ne peuvent pas vivre dans les skills de la distribution, écrasées par la mise à jour du profil. Leur lieu d'accueil est le dossier `Hermes Agent/profil-narragora/` du dépôt, vide à la création et livré par le template, qui porte un add-on par skill officielle, même nom de fichier, dont les éléments complètent la skill sans jamais la contredire. Le dossier `Hermes Agent/enquete/` du dépôt porte les documents libres de l'équipe de l'enquête, hors standard Narragora. La base « Bibliotheque/ », commune à tout dépôt, y embarque la logique du lien, le gabarit `vague-template/` et le gestuel API, son outillage actuel est Zotero, seul outil testé dans le PoC. Les deux ne sont pas équivalentes, « Documentation/ » est la base du dépôt Narragora, « Bibliotheque/ » est l'articulation repo de la base côté enquêtes, une asymétrie fonctionnelle sans hiérarchie. Un futur outil s'ajoute au pluriel sans toucher à la doctrine. Chaque enquête vit dans son propre dépôt, créé depuis le template officiel des enquêtes et cloné dans `~/.narragora/<nom-enquete>/`. Le dossier « Bibliotheque/ » y est le versant inscription de l'enquête, pas l'enquête elle-même, le dépôt entier est l'enquête. Narragora se traite lui-même comme une enquête, son groupe Zotero « narragora » en est le support actuel. Chacun porte le pont et ses imports locaux, l'ABox d'introspection `commits.ttl` et un `README.md`. Le graphe peuplé y vit dans `individus.ttl`, avec les récits `Narrative` qui justifient les assertions, source de vérité de Narragora versée après la vérification de l'agent. Le protocole d'enquête suit la grammaire Git, une saisie est un commit, une vague une branche, un territoire-thématique un fork, formalisée par le module Git du pont (voir le [pont ontologique](../../dispositif/ontologies/bridge-ontologic.md)). Chaque enquête est un dépôt sous `~/.narragora/`, et le profil unique agit sur toutes les enquêtes du poste ([SOUL.md du profil Narragora](../../ressources/hermes-agent/profil-narragora/soul.md), l'ouverture dans [Gérer le profil et les enquêtes](../../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md)).

## Le flux d'une vague d'enquête

Une vague d'enquête est un acte de **création**, dont la **narration**[^narrative-model] produit une histoire peuplable. Les trois termes (récits, narration, fabula) sont définis dans le [glossaire](../../ressources/glossaire.md).

Le flux se déroule en deux boucles.

### Boucle pilotée par l'agent IA

1. **Requêtes web corrigées**, le prompt d'enquête amène l'agent à définir une stratégie d'enquête pour identifier les événements sur le territoire (ex. le SCoT grenoblois) qui ont traité les sujets de l'enquête. La stratégie est corrigée par l'enquêteur.
2. **URLs automatiques**, sur la base de la stratégie, l'agent crawl et scrape le web via Crawl4AI à la recherche d'inscriptions (PDF, pages web, comptes rendus, articles, rapports, contenus média).
3. **Fichiers Markdown automatiques**, les PDF sont convertis par MinerU, qu'ils viennent du crawl ou du corpus initial déposé dans Zotero, et les URLs sont converties en Markdown.
4. **Entités & relations automatiques**, à partir des inscriptions identifiées, l'agent constitue une narration. Le peuplement (ce mapping vers la base de connaissance `individus.ttl`) est porté par les scripts `chunk.py`, `assertion.py` et `individu.py` (voir [Piloter Kumu](../../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md) et la [grille de peuplement](../../tutoriel/peupler-ontologie.md)).

### Boucle pilotée par l'humain

1. **Narration de l'enquête**, l'enquêteur relit la narration produite et la corrige.
2. **Déclarations justificatives / Entités & relations corrigées**, chaque affirmation de la narration doit renvoyer à une assertion, item de la bibliothèque Zotero lié à ses chunks d'inscription, et être reliée à son acte de signature E13. La règle complète vit dans la skill [Piloter Kumu](../../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md). L'enquêteur valide ou corrige les entités et relations proposées.

3. **Merge de la vague vers le dépôt Git**, le `.ttl` peuplé, une fois la cohérence vérifiée par l'agent (voies script et saisie Kumu confondues) et la narration raccordée après le retour de Kumu, la vague est ramenée sur le dépôt Git de l'enquête, créé depuis le template officiel des enquêtes, par le **merge de sa branche** — à la demande explicite de l'enquêteur, la séquence détaillée vit dans [Clôturer une vague](../../tutoriel/cloturer-une-vague.md). La vague vit dans Zotero pendant toute sa durée, le merge la consigne sur Git.

!!! note "Rôle de Zotero dans le flux"

    Toute la vague se déroule dans la bibliothèque Zotero de l'enquête, étape par étape, avec l'humain dedans. Les étapes de la boucle y déposent leurs résultats dans le dossier de la vague (collections de phase « 1 - Strategie & Corpus initial », « 2 - Enquete & Corpus final », « 3 - Narration & Graphe »). Une distinction majeure, les dossiers racines « en cours » et « terminées », les vagues en construction et de négociation d'un côté, les vagues mergées de l'autre, qui ne peuvent plus être négociées. Seules les inscriptions intermédiaires portent de l'information sur le processus de traduction en cours, il n'est pas suivi dans l'ontologie pendant la vague. Le merge de la branche ramène enfin la vague sur le dépôt.

    Ces informations d'état vivent dans la bibliothèque Zotero de l'enquête, jamais dans le dépôt Git : le détail du lien et du gabarit `vague-template/` vit dans la page [Zotero](../../ressources/services-en-ligne/zotero.md).

---

## Rôles, qui fait quoi ?

| Étape | Agent IA | Humain |
|---|---|---|
| Stratégie d'enquête | Propose | **Corrige et valide** |
| Crawl / scrape | Fait (Crawl4AI) | — |
| Conversion (MinerU) | Fait | — |
| Narration | Rédige | **Relit et corrige** |
| Entités & relations | Propose | **Valide**, ou saisit directement dans **Kumu** |
| Peuplement (`individus.ttl`) | Fait (`individu.py`) | **Valide (entités & relations)**, ou saisit via **Kumu** |
| Cohérence (surveillance de l'ontologie) | **Vérifie seul**, signale les triplets fautifs | **Corrige dans Kumu** (l'agent revalide l'export) |
| Merge de la vague (dépôt Git) | **Fait** (merge de la branche), après sa propre vérification, **à la demande explicite de l'enquêteur** | **Demande la clôture et valide le merge** |
| Visualisation (Kumu) | Exporte | **Interprète, anime** |

!!! note "Le raisonneur prend du temps"

    Le contrôle de cohérence complet (raisonneur HermiT) charge le pont, ses imports, le thésaurus et les ABox, puis raisonne sur l'ensemble. La durée croît avec la taille de l'ABox, de quelques minutes à la première vague à davantage au fil de l'enquête. En cours de vague, l'agent itère en mode rapide (contrôles d'additivité et d'informations minimales, quasi immédiats), le passage complet du raisonneur se fait **une fois, à la clôture de la vague**, en tâche de fond.

Votre poste de travail à installer est présenté dans [les prérequis](../../installation/prerequis.md).

[^narrative-model]: Modèle narratif inspiré de Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. CMN 2016. Narragora adapte la triade fabula/narration/plot aux besoins de l'enquête SNA (voir la présentation du [module narratif](https://cidoc-crm.org/Resources/steps-towards-a-formal-ontology-of-narratives)).
