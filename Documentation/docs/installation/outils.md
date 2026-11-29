# Outils & usages, quand utiliser quoi

Aide-mémoire du poste installé, indiquant pour chaque outil de Narragora à quoi il sert, quand il intervient et qui le pilote.

| Outil | À quoi ça sert | Quand | Piloté par |
|---|---|---|---|
| [Hermes Agent](#hermes-agent) | Orchestration générale | Tout au long | Agent + humain |
| [Fournisseur LLM](#fournisseur-llm) | Le modèle qui fait tourner l'agent | Tout au long | Aucun, service enrôlé |
| [Zotero](#zotero) | Mémoire partagée | Tout au long | Les deux |
| [Brave Search](#brave-search) | Recherche web | Étape stratégie | Agent |
| [Crawl4ai](#crawl4ai) | Crawl / scrape | Étape collecte | Agent |
| [MinerU](#mineru) | PDF → Markdown | Étape collecte | Agent |
| [Hindsight](#hindsight) | Mémoire long terme | Entre sessions | Agent |
| [LightRAG](#lightrag) | Gestion de la connaissance | Requêtes corpus, synchronisation sur demande | Agent, déclenché par l'humain |
| [individus_population.py](#individus_populationpy) | Peuplement | Étape peuplement | Agent, validé par l'humain |
| [verif_individus.py](#verif_individuspy) | Vérification (raisonneur, additivité, infos minimales) | Étape vérification (+ continu) | Agent seul (signalement), humain corrige dans Kumu |
| [commits_population.py](#commits_populationpy) | Clôture de la vague dans `commits.ttl` | Clôture de la vague (merge) | Agent, après sa vérification, merge validé par l'humain |
| [Kumu](#kumu) | Visualisation et manipulation du graphe (saisie et correction manuelles) | Étapes peuplement (alternative humaine) et analyse | Humain |
| [Forge Git](#forge-git) | Hébergement des dépôts (officiel et enquêtes) | Tout au long | Humain et agent |
| [Ouvrir une enquête](../ressources/hermes-agent/profils-enquete/ouvrir-enquete.md) | Câbler le périmètre d'une enquête | Ouverture d'une enquête | Agent (profil Enquête), arbitré par l'humain |

## Hermes Agent

Le harness orchestre tout, en formulant les stratégies d'enquête, pilotant les services, rédigeant les narrations, peuplant l'ontologie et vérifiant la cohérence. Narragora utilise **deux profils** qui accompagnent l'agent sur tous ces volets (le [profil Enquête](../ressources/hermes-agent/profils-enquete/soul.md) et le [profil Narragora](../ressources/hermes-agent/profil-narragora/soul.md)). Le profil Narragora déploie la stack des services locaux à l'installation, le profil Enquête ouvre et conduit les enquêtes.

L'humain intervient à quatre moments clés : corriger la stratégie, relire la narration, valider le peuplement, puis corriger dans Kumu les incohérences signalées par l'agent. Le déroulé complet d'une vague vit dans [le cas pratique](../tutoriel/cas-pratique.md).

## Fournisseur LLM

Le service en ligne qui sert le modèle principal de l'agent, l'extraction de LightRAG et la consolidation d'Hindsight. Narragora est branché sur Mistral AI (instance CNRS Emmy), d'autres fournisseurs d'API compatible OpenAI restent possibles (le détail sur le [Fournisseur LLM](../ressources/services-en-ligne/fournisseur-llm.md)).

## Zotero

La mémoire partagée de Narragora. La vague d'enquête s'y déroule de bout en bout (inscriptions remontées, fichiers de contexte des agents, narrations, corpus), avec l'humain dedans, jusqu'à ce que le merge de sa branche la ramène sur Git. Bien ranger une inscription dans Zotero, c'est la rendre exploitable par la visualisation Kumu et par les étapes suivantes de la vague. La structure de la bibliothèque vit dans [la logique système](../dispositif/logique-systeme/logique-systeme.md).

## Brave Search

Le moteur de recherche web de l'agent alimente les stratégies d'enquête en identifiant les événements du territoire liés au sujet. On ne l'utilise jamais directement, puisque l'agent formule les requêtes, l'humain les corrige, et l'agent les exécute.

## Crawl4ai

Le crawling et le scraping du web ramènent les inscriptions depuis les URLs identifiées. Service auto-hébergé déployé avec le reste de la stack à l'installation, mobilisé à l'étape de collecte (le détail sur [Crawl4ai](../ressources/services-locaux/crawl4ai.md), et son usage dans la skill [Conduire la vague d'enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-vague.md)).

## MinerU

La conversion des PDF en Markdown rend les documents PDF exploitables par l'agent. Aucune intervention humaine, tout passe par la clé API branchée à l'installation.

## Hindsight

La mémoire long terme de l'agent, dont le [rôle détaillé du service dans Narragora](../ressources/services-locaux/hindsight.md) est décrit dans les ressources. Le service tourne en tâche de fond sur le poste, aucune intervention humaine.

## LightRAG

La gestion de la connaissance documentaire de Narragora, dont le [rôle détaillé du service dans Narragora](../ressources/services-locaux/lightrag.md) est décrit dans les ressources.

## individus_population.py

Le script de peuplement (`zai-glm-5-3-Flash`, multimodal). Il extrait les entités et relations de la narration, les écrit à la suite de `individus.ttl` en mode strictement additif (aucune modification ni suppression de l'existant), puis produit l'équivalence exacte du fichier au format d'import Kumu (xlsx, feuilles `Elements` et `Connections`). Le détail de son rôle vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profils-enquete/skills/enquete-kumu.md).

## verif_individus.py

Le script de vérification (raisonneur HermiT sur le pont ontologique complet). Trois contrôles, tous au vert avant toute clôture de vague : i) la compatibilité de `individus.ttl` avec le pont ontologique (raisonneur), ii) le caractère strictement additif (aucun individu ni triplet existant modifié ou retiré), iii) les informations minimales du template d'import Kumu (label, type, description, source) et l'ID de vague renseigné sur chaque nouvelle entrée. En cas d'échec, l'agent signale les triplets fautifs, il ne modifie jamais le fichier : la correction se fait dans Kumu, puis l'export est revérifié jusqu'au vert.

## commits_population.py

Le script de clôture (`ABox/commits.ttl`). Utilisé uniquement à la clôture d'une vague, quand `verif_individus.py` est au vert, et seul script à écrire dans `commits.ttl`. Il enregistre ce que la vague apporte à la branche principale : la vague (`git:Branch`), un commit par apport propre de la vague (`git:Commit`), et le merge s'il est effectué (`git:Merge`). Le travail interne à la vague (réunions, allers-retours du groupe) n'y est pas consigné, seules les actions finales de regroupement vers la branche principale le sont.

## Kumu

La visualisation et la manipulation du graphe SNA font de la base de connaissance une carte lisible (acteurs, liens, clusters, positions). L'export Zotero → Kumu produit la carte, et le travail humain commence alors. Il s'agit de diagnostiquer la structure, comprendre les dynamiques, situer les acteurs, et concevoir les interventions (network weaving). Voir [la présentation](../dispositif/presentation.md#le-rendu-operationnel-network-weaving).

Kumu est aussi la **surface de saisie manuelle** de Narragora, où l'enquêteur saisit et corrige, à la main, les entités et relations du graphe, en alternative humaine au script de peuplement. La saisie suit les mêmes exigences que le peuplement par l'agent, où toute affirmation renvoie à un fragment d'inscription et à son acte de signature E13. La [grille de peuplement](../tutoriel/peupler-ontologie.md) s'applique à l'identique. L'agent vérifie ensuite l'export comme pour toute saisie, avant que le merge de la vague ne ramène le résultat sur Git.

## Forge Git

L'hébergement des dépôts Git, le dépôt officiel de Narragora et les dépôts des enquêtes, fait de GitHub le point de convergence de la base de connaissance. La gestion et la modération des droits se font entièrement côté forge, avec ses outils de gestion et de modération (le détail sur [Forge Git](../ressources/services-en-ligne/forge-git.md)).

---

!!! success "Installation terminée"

    Votre poste est installé, câblé et vérifié. Tous les prérequis sont réunis, les services locaux déployés, les clés des services en ligne branchées dans le `.env` de Hermes. Il n'y a plus rien à installer. La suite appartient aux enquêtes, le câblage du périmètre d'une enquête vit dans [Ouvrir une enquête](../ressources/hermes-agent/profils-enquete/ouvrir-enquete.md).

    Passez au [tutoriel](../tutoriel/cas-pratique.md) pour une première vague d'enquête complète.
