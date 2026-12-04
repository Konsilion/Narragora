# Mener la vague d'enquête de bout en bout

Ce tutoriel suit une vague d'enquête complète avec Narragora, du cadrage initial à la clôture de la vague. La vague d'enquête se déroule dans la bibliothèque Zotero de l'enquête, étape par étape, et le merge de sa branche Git ramène le tout sur le dépôt à la clôture.

La vue d'ensemble du parcours se lit dans [la page d'entrée du tutoriel](index.md), la doctrine complète dans [la logique système](../dispositif/logique-systeme/logique-systeme.md).

Le cas d'illustration, Narragora valant pour tout triptyque territoire/thématique/temps confié à une enquête, est la question **« Quels acteurs se sont mobilisés autour de la gestion de l'eau sur le territoire du SCoT grenoblois ? »**

Les étapes 0 à 3 existent en deux versions, **pilotée par l'agent** ou **pilotée par l'humain**. Choisissez la version avec les onglets de chaque étape.

Les étapes 4 à 6 sont communes aux deux voies. L'agent y vérifie et clôture, l'humain y interprète le graphe et valide le merge.

## Le principe de travail

On travaille toujours **à partir d'énoncés** (textes libres, comptes rendus, articles, notes de terrain), jamais à partir des classes de l'ontologie. L'ontologie est une grille de lecture. L'énoncé est le matériau.

!!! abstract "La règle d'or"

    > Un énoncé n'est jamais une information flottante : c'est un ensemble de propositions que quelqu'un porte sur des événements, inscrites dans un récit. Peupler l'ontologie, c'est rendre explicites ces quatre dimensions.

La grille de peuplement (dépouiller, ancrer, proposer, situer) est détaillée dans [Peupler l'ontologie](peupler-ontologie.md). Cette page montre comment ils s'enchaînent sur un cas réel, et **quand utiliser chaque outil** de Narragora. Chaque étape pilotée par l'agent mobilise une **skill** du profil, présentée dans la section [Ressources : Hermes Agent, Profil Narragora](../ressources/hermes-agent/profil-narragora/skills/enquete-strategie.md).

Les cinq scripts de la vague (`chunk.py`, `assertion.py`, `individu.py`, `verifier-individus.py`, `consigner-cloture-vague.py`) sont portés par la documentation, ils vivent dans le clone du dépôt officiel (`Hermes Agent/profil-narragora/tools/`).

## Étape 0 : Établir la stratégie d'enquête

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Hermes Agent</span>
    </div>

    L'enquêteur formule le prompt d'enquête et le dépose, avec le premier corpus, dans la collection « 1 - Strategie & Corpus initial » du dossier de la vague. À partir de ces éléments, l'agent propose un **fichier de cadrage**, le cahier des charges qui pilote la vague d'enquête, ses **trois axes de cadrage** (période temporelle, périmètre géographique, thématique enquêtée), ses requêtes web et ses **graines** (les nœuds de départ de la vague, événements du territoire et inscriptions du premier corpus). Il vérifie chaque graine contre les trois axes et dépose avec le cadrage son tableau de vérification, un verdict dedans ou dehors par axe et par graine.

    **Rôle humain : corriger et valider le cadrage.** C'est la première intervention du human in the loop, on ajuste les requêtes et les graines, on en ajoute, on en retire, tout verdict dehors se tranche (ajuster la graine ou la retirer), jusqu'à validation. Changer un axe n'est pas un ajustement de vague, c'est la création d'une nouvelle enquête.

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Moteur de recherche</span>
    </div>

    L'enquêteur formule la question d'enquête et la dépose, avec le premier corpus, dans la collection « 1 - Strategie & Corpus initial » du dossier de la vague. Il établit lui-même le **fichier de cadrage**, en s'appuyant sur ses connaissances du terrain, ses contacts, les veilles existantes, et note les requêtes retenues, les trois axes de cadrage (période temporelle, périmètre géographique, thématique enquêtée) et les graines, les nœuds de départ de la vague. Il vérifie chaque graine contre les trois axes avant de la garder comme point de départ.

    **Rôle humain : formuler et arbitrer.** C'est la même intervention que dans la version IA, mais ici sans proposition de l'agent à corriger, l'enquêteur écrivant le cadrage et son tableau de vérification de bout en bout.

La vague ne démarre qu'une fois le cadrage validé par l'enquêteur, les trois axes posés et chaque graine vérifiée contre eux.

Dès l'ouverture de la vague, l'agent crée sa **branche Git** (`vague-N`) depuis la branche principale du dépôt, avant tout autre geste de la vague (dossier Zotero, collecte, ABox) : aucun commit de vague ne se fait sur la branche principale, le merge à la clôture est le seul moment où la vague y revient.

## Étape 1 : Enquêter sur le web

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Brave Search</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag">Crawl4AI</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag">MinerU</span>
    </div>

    1. L'agent repart des graines vérifiées du fichier de cadrage, puis exécute les requêtes web (Brave Search) et collecte les URLs.
    2. Il crawl et scrape le web (Crawl4AI), en collectant des pages, PDF, comptes rendus, articles, rapports, contenus média.
    3. Les PDF sont convertis en Markdown (MinerU), qu'ils viennent du crawl ou du corpus initial.
    4. Il dépose les inscriptions dans la collection « 2 - Enquete & Corpus final » du dossier de la vague, et y réunit le corpus initial : les items de « 1 - Strategie & Corpus initial » y sont ajoutés sans être retirés de « 1 » (les collections Zotero se cumulent sur un même item).

    **Résultat : le corpus final de la vague**, inscriptions collectées et corpus initial réunis dans la collection « 2 - Enquete & Corpus final », dans Zotero. La collecte est entièrement portée par l'agent, le gestuel complet vit dans la skill [Conduire la vague d'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-vague.md).

    **Amorcer le RAG (facultatif, proposé par l'agent).** Une fois le corpus final réuni, l'agent propose d'amorcer le corpus de l'instance LightRAG de l'enquête — quelques documents suffisent, tout le corpus n'est pas attendu, les graines du corpus initial sont un bon point de départ.

    **Rôle humain : poser le geste Zotero de l'amorce.** C'est l'enquêteur qui glisse les items choisis dans le dossier « RAG » de la bibliothèque et pose le tag `narragoRAG` sur les attachments `.md`. La synchronisation de l'instance suit sur sa demande, par la skill [Synchroniser le corpus](../ressources/hermes-agent/profil-narragora/skills/synchronisation-rag.md).

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Recherche web manuelle</span>
    <span class="tool-tag">Zotero</span>
    <span class="tool-tag">Extraction PDF</span>
    </div>

    1. L'enquêteur exécute lui-même les requêtes web et dépouille les résultats, source par source.
    2. Il collecte à la main les pages, PDF, comptes rendus, articles, rapports, contenus média.
    3. Les PDF utiles sont convertis en Markdown au cas par cas, au fil du dépouillement.
    4. Il réunit le tout dans la collection « 2 - Enquete & Corpus final » du dossier de la vague, et y ajoute le corpus initial : les items de « 1 - Strategie & Corpus initial » y sont ajoutés sans être retirés de « 1 » (les collections Zotero se cumulent sur un même item).

    **Rôle humain : dépouiller et classer.** La collecte est plus lente mais l'enquêteur lit en même temps qu'il collecte, et repère d'emblée ce qui compte dans chaque source.

    **Résultat : le corpus final de la vague**, inscriptions collectées et corpus initial réunis dans la collection « 2 - Enquete & Corpus final », dans Zotero.

    **Amorcer le RAG (facultatif).** Une fois le corpus final réuni, l'enquêteur peut amorcer le corpus de l'instance LightRAG de l'enquête — quelques documents suffisent, les graines du corpus initial sont un bon point de départ. Il glisse les items choisis dans le dossier « RAG » de la bibliothèque et pose le tag `narragoRAG` sur les attachments `.md`, puis demande la synchronisation par la skill [Synchroniser le corpus](../ressources/hermes-agent/profil-narragora/skills/synchronisation-rag.md).

!!! tip "Qu'est-ce qu'une inscription ?"

    Une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule (article, rapport, loi, courriel, carte, enregistrement...). Chaque inscription est typée (article de presse, entretien, carte...) par le thésaurus de Narragora.

## Étape 2 : Mettre en récit

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Hermes Agent</span>
    </div>

    À partir des inscriptions du corpus final, l'agent rédige la **narration**, l'histoire de la mobilisation autour de l'eau sur le territoire (qui a fait quoi, quand, avec quels effets). La narration vit dans l'item Zotero **« Narration vague N - v1 »** (article de revue, sans créateur ni métadonnée), déposé dans la sous-collection **« 1 - Avant Kumu »** de la collection « 3 - Narration & Graphe » du dossier de la vague.

    Elle se compose de **notes narratives** attachées à cet item, « Narrative n°1 », « Narrative n°2 », etc., autant que nécessaire. Chaque note — une **narrative** — traite une histoire et mobilise des sources du corpus final (événements, acteurs, etc.), comme les chapitres d'un livre. Le nombre de narratives se juge à l'ampleur de la connaissance à mobiliser : aucun compte imposé, la liberté de mise en récit du corpus (inférence) est le principe. Le renvoi suit la chaîne complète affirmation → assertion → chunk → inscription : chaque affirmation renvoie à une **assertion**, item de la bibliothèque Zotero déposé dans la sous-collection « Assertions », qui renvoie à ses chunks, liés chacun à une inscription du corpus final. Les chunks naissent du JSON d'assertions de la vague, avant les assertions ; chaque assertion est un item « document » dont la note enfant porte les chips vers ses chunks. Les chips de la narration ne citent que des assertions : ils sont posés dans les notes une fois les assertions enregistrées, à l'étape 3.

    **Rôle humain : relire la narration.** On ne cherche pas la perfection littéraire. On vérifie que chaque narrative est fidèle aux inscriptions, qu'aucun événement majeur ne manque, qu'aucune affirmation ne sort des sources. Le gestuel complet vit dans la skill [Conduire la vague d'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-vague.md).

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Carnet de l'enquêteur</span>
    </div>

    À partir des inscriptions du corpus final, l'enquêteur rédige lui-même la **narration**. Même doctrine que pour l'agent : elle vit dans l'item Zotero **« Narration vague N - v1 »** (article de revue, sans créateur ni métadonnée), déposé dans la sous-collection **« 1 - Avant Kumu »** de la collection « 3 - Narration & Graphe », et se compose de **notes narratives** attachées à cet item, « Narrative n°1 », « Narrative n°2 », etc.

    Chaque note — une **narrative** — traite une histoire et mobilise des sources du corpus final, comme les chapitres d'un livre. Le nombre de narratives se juge à l'ampleur de la connaissance à mobiliser, la liberté de mise en récit (inférence) est le principe. Même règle de renvoi que pour l'agent : chaque affirmation renvoie à une assertion, qui renvoie à ses chunks, liés chacun à une inscription du corpus final.

    **Rôle humain : écrire puis relire.** La plume est humaine du premier au dernier mot. La relecture devient une relecture d'auteur, en vérifiant la fidélité aux sources et la complétude des événements.

## Étape 3 : Peupler l'ontologie

=== "Avec IA"

    <div class="step-tools" markdown>
    <span class="tool-tag tool-tag--code">chunk.py</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag tool-tag--code">assertion.py</span>
    <span class="tool-sep" aria-hidden="true">→</span>
    <span class="tool-tag tool-tag--code">individu.py</span>
    </div>

    La chaîne se construit **avant** la rédaction : `chunk.py` puis `assertion.py` enregistrent les chunks et les assertions de la vague, et les narratives s'écrivent ensuite en citant les items Assertion déjà en place. Une fois la narration complète — **toutes** les narratives rédigées et relues par l'enquêteur — l'agent lance le peuplement par `individu.py`. Le JSON d'assertions de la vague est la **semence** : `chunk.py` en tire les chunks, items Zotero de la collection « Chunks », ancrés dans les inscriptions du corpus final ; sa commande `registration` exige les prérequis `localisation` puis `extraction`, qui fabriquent le cache `chunk.json`. `assertion.py` enregistre ensuite chaque affirmation comme un **item Assertion** de la collection « Assertions », dont la note enfant porte les chips vers ses chunks ; son extraction **reconstruit** le cache `assertion.json` depuis Zotero, qui fait foi après enregistrement. L'extraction d'`individu.py` reçoit en outre les deux caches de la vague (`--assertion-json assertion.json`, `--chunk-json chunk.json`) et propose des **entités et relations** (acteurs, événements, participations, inscriptions, positions...). Le modèle et l'effort de raisonnement se lisent dans `narragora-config.yaml` (bloc `outils-abox`, lu à l'exécution par `individu.py`), le détail sur le [Fournisseur LLM](../ressources/services-en-ligne/fournisseur-llm.md). La `registration` d'`individu.py` écrit ces propositions dans le fichier `individus.ttl`, en équivalence avec la narration : toute inscription et tout chunk des caches vivent dans l'ABox, une proposition sans assertion sourcée par un chunk valide est rejetée (le raccord complet vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md)).

    Un acteur déjà peuplé par une vague antérieure n'est pas redéclaré : il est réutilisé, sa vague d'origine reste la sienne. Une longue narration se peuple par sections, et le cache de l'extraction est conservé, un peuplement à rejouer ne se repaye pas. Le gestuel des options d'`individu.py extraction` (`--sections`, `--gleaning`, `--force-llm`) vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md).

    Les résultats sont stockés à **deux endroits** : `ABox/individus.ttl` (écriture **strictement additive**, aucune modification ni suppression de l'existant) et `import-kumu.xlsx`, **dérivé** d'`individus.ttl` par `individu.py kumu export` (équivalence exacte, format d'import Kumu, feuilles `Elements` et `Connections`, chaque nouvelle entrée portant l'ID de vague). Les deux pièces jointes sont déposées avec l'item « Narration vague N - v1 », dans la sous-collection « 1 - Avant Kumu ».

    **Rôle humain : valider les déclarations justificatives.** Chaque affirmation renvoie à une assertion, qui renvoie à ses chunks d'inscription, c'est ici que s'applique la [grille de peuplement](peupler-ontologie.md).

=== "Sans IA"

    <div class="step-tools" markdown>
    <span class="tool-tag">Kumu</span>
    </div>

    L’enquêteur saisit lui-même les **entités et relations** dans Kumu. La saisie part des énoncés et inscriptions de la vague, jamais des classes de l’ontologie (le [principe de travail](#le-principe-de-travail) vaut pour les deux voies). L’agent vérifie ensuite l’export.

    **Rôle humain : saisir et sourcer.** La saisie manuelle suit la [grille de peuplement](peupler-ontologie.md) à l'identique, chaque affirmation renvoyant à une assertion, elle-même liée à ses chunks d'inscription, et à son acte de signature E13 (*P14* qui asserte, l'enquêteur qui saisit).

La grille s'applique dans les deux voies.

- **Dépouiller** : chaque mention de la narration est-elle typée correctement (événement, acteur, lieu, inscription, mesure) ?
- **Ancrer** : chaque proposition est-elle rattachée à un événement, avec ses participants et ses effets ?
- **Proposer** : chaque affirmation est-elle décomposée en proposition élémentaire, portée par une assertion liée à ses chunks d'inscription, et reliée à son acte de signature **E13** (*P14* qui asserte, l'agent ou l'enquêteur) ?
- **Situer** : chaque événement est-il rattaché au récit de l'enquête ?

## Étape 4 : Surveiller l'ontologie

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

La vérification de cohérence est **portée par l'agent, et par lui seul**. Narragora doit rester accessible, et cette étape repose sur une logique informatique, pas sur la manipulation manuelle d'un éditeur d'ontologie.

L'agent charge le fichier `individus.ttl` avec l'ontologie et lance la vérification par le script `verifier-individus.py` (raisonneur HermiT sur le pont ontologique complet), sans choix ni configuration de la part de l'enquêteur. Cinq contrôles doivent être au vert avant la clôture.

1. La **compatibilité avec le pont**.
2. Le **caractère strictement additif** du peuplement (aucun individu ni triplet existant modifié ou retiré).
3. Les **informations minimales du [template d'import Kumu](../../../../Hermes Agent/profil-narragora/kumu/import_kumu_template.xlsx)**, à savoir label, type, description, source, et l'ID de vague renseigné sur chaque nouvelle entrée.
4. Le **raccord Zotero** : toute proposition porte son assertion, toute assertion porte ses chunks, tout chunk Zotero porte sa citation et son inscription, tout identifiant porte une URI Zotero bien formée (le détail vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md)).
5. Les **doublons par label normalisé** : les homonymes distincts sont listés en avertissement non bloquant, à vérifier dans Kumu — des homonymes légitimes existent.

??? note "Sous le capot"

    Les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, GeoSPARQL, OWL-Time) **embarquent les vocabulaires de l'ontologie**, le thésaurus des types se chargeant à côté d'elles. L'agent mobilise le raisonneur adapté à ce que l'ontologie embarque.

En cas d'incohérence détectée, l'agent **signale les triplets fautifs en précisant les informations incohérentes**. Il ne modifie jamais le fichier de sa propre main.

L'humain corrige directement dans Kumu. L'agent reprend le fichier exporté et le vérifie, jusqu'à validation. Les déclarations (E13) ne sont enregistrées dans l'ontologie qu'une fois les modifications validées.

Le détail des contrôles et du cycle de correction vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md).

!!! warning "Incohérence post-Kumu"

    La vérification ne s'arrête pas à la sortie du peuplement. Si une incohérence est détectée par l'agent **après la visualisation ou la manipulation du graphe dans Kumu** (étape 5), l'humain est de même sollicité pour la corriger. L'agent veille en continu sur la cohérence de la base.

## Étape 5 : Visualiser le graphe

<div class="step-tools" markdown>
<span class="tool-tag">Kumu</span>
</div>

L'agent accompagne l'**upload d'`import-kumu.xlsx`** dans Kumu, jusqu'à la carte affichée. La carte du réseau (les acteurs, leurs liens, les clusters) est le moment de l'analyse SNA proprement dite. L'enquêteur travaille ensuite dans Kumu : saisies et corrections manuelles, interprétation du graphe.

**Le retour de Kumu.** À son retour, l'enquêteur fournit `export-kumu.xlsx`. L'agent met à jour `individus.ttl` en fonction des différences entre `import-kumu.xlsx` et `export-kumu.xlsx`, puis lance `verifier-individus.py`. Au vert, rien n'a été cassé dans Kumu ; sinon il signale les triplets fautifs, l'enquêteur corrige dans Kumu, et le cycle se refait.

**Le raccordement de la narration.** Après le retour de Kumu validé, l'agent examine ce qui a changé dans le peuplement et l'impact sur les narratives. Il propose la mise à jour de la narration pour la mettre en accord avec le nouveau `individus.ttl` : version consolidée **« Narration vague N - v2 »**, déposée dans la sous-collection « 2 - Apres Kumu ». L'enquêteur relit et valide. La clôture n'est enclenchable qu'une fois la narration et l'ontologie raccord — pas avant.

- **Diagnostiquer la structure** : le réseau est-il centralisé autour d'un acteur dominant ? Fragmenté en clusters ?
- **Comprendre les dynamiques** : quels liens favorisent la collaboration ? Où sont les blocages ?
- **Situer les acteurs** : qui sont les intermédiaires (brokers) ? Qui est central ? Qui est périphérique ?

**Rôle humain : interpréter, agir et corriger.** Le diagnostic débouche sur le network weaving (quelles connexions créer, quels intermédiaires renforcer, quelles inscriptions faire circuler). La correction des triplets fautifs signalés se fait dans Kumu, la narrative consolidée se relit et se valide.

Le détail du cycle Kumu vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md).

## Étape 6 : Clôturer la vague

<div class="step-tools" markdown>
<span class="tool-tag">Git</span>
<span class="tool-sep" aria-hidden="true">→</span>
<span class="tool-tag tool-tag--code">consigner-cloture-vague.py</span>
</div>

Une fois les contrôles au vert et la narration raccordée à l'ontologie, la vague peut être clôturée — à la demande explicite de l'enquêteur. La séquence complète (commits de la vague, consignation dans `commits.ttl`, commit des ABox, merge vers la branche principale, contrôle d'additivité, dossier Zotero en « terminées ») vit dans la page dédiée [Clôturer une vague](cloturer-une-vague.md).

**Rôle humain : demander la clôture et valider le merge.** Sans cette validation, la branche de la vague reste ouverte.

!!! abstract "La vague clôturée"

    Après le merge, la vague est **non négociable**. Elle reste discutable, mais uniquement par les vagues suivantes.

## Récapitulatif : quel outil, quand ?

| Étape | Outil | Piloté par |
|---|---|---|
| Stratégie d'enquête (fichier de cadrage) | Hermes (IA) ou rédaction manuelle | Agent, **cadrage corrigé et validé par l'humain**, ou Humain |
| Recherche web | Brave Search (IA) ou moteur de recherche | Agent ou Humain |
| Crawl / scrape | Crawl4AI (IA) ou collecte manuelle | Agent ou Humain |
| Conversion PDF | MinerU (IA) ou extraction manuelle | Agent ou Humain |
| Narration | Hermes (IA) ou carnet de l'enquêteur | Agent, **narratives relu par l'humain**, ou Humain |
| Peuplement | chaîne `chunk.py` puis `assertion.py` (prérequis `localisation` puis `extraction` avant `registration` pour les chunks), puis `individu.py` (IA, lancé après toutes les narratives validées, `extraction` puis `registration` puis `kumu export`, mode strictement additif, double stockage `individus.ttl` + `import-kumu.xlsx` dérivé du ttl), ou Kumu (saisie manuelle) | Agent, **validé par l'humain**, ou Humain |
| Surveillance de la cohérence | verifier-individus.py (raisonneur HermiT, compatibilité avec le pont, additivité, template Kumu et ID de vague, raccord Zotero) | L'agent **vérifie seul** et signale les triplets fautifs. L'**humain corrige dans Kumu**, puis l'agent revalide l'export |
| Visualisation | Kumu (upload d'`import-kumu.xlsx`, retour `export-kumu.xlsx`, mise à jour de `individus.ttl` par diff, puis raccordement de la narration en « Narration vague N - v2 ») | Humain **dans Kumu**, l'agent met à jour, vérifie et propose la narration consolidée, **relue et validée par l'humain** |
| Clôture de la vague | [Page dédiée](cloturer-une-vague.md) : commits de la vague, consignation dans `commits.ttl`, commit des ABox, merge vers la branche principale, contrôle d'additivité, dossier Zotero en « terminées » | Agent, **à la demande explicite de l'enquêteur**, après sa vérification. Merge **validé par l'humain** |
| Mémoire entre sessions | Hindsight | Agent |
| Lieu de travail de la vague | Zotero | Les deux |

---

Passer aux détails méthodologiques dans [Peupler l'ontologie](peupler-ontologie.md). La vue d'ensemble du parcours d'enquête se lit dans [la page d'entrée du tutoriel](index.md).
