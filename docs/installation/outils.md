# Outils & usages : quand utiliser quoi

Aide-mémoire du poste installé : pour chaque outil du dispositif, à quoi il sert, quand il intervient et qui le pilote.

| Outil | À quoi ça sert | Quand | Piloté par |
|---|---|---|---|
| [Hermes Agent](#hermes-agent) | Orchestration générale | Tout au long | Agent + humain |
| [Zotero](#zotero) | Mémoire partagée | Tout au long | Les deux |
| [Brave Search](#brave-search) | Recherche web | Étape stratégie | Agent |
| [Crawl4ai](#crawl4ai) | Crawl / scrape | Étape collecte | Agent |
| [MinerU](#mineru) | PDF → Markdown | Étape collecte | Agent |
| [Hindsight](#hindsight) | Mémoire long terme | Entre sessions | Agent |
| [LightRAG](#lightrag) | Gestion de la connaissance | Requêtes corpus, synchronisation sur demande | Agent, déclenché par l'humain |
| [ontology_population.py](#ontology_populationpy) | Peuplement | Étape peuplement | Agent, validé par l'humain |
| [Vérification ontologique](#verification-ontologique) | Cohérence | Étape vérification (+ continu) | Agent seul (signalement), humain corrige dans Kumu |
| [Kumu](#kumu) | Visualisation et manipulation du graphe (saisie et correction manuelles) | Étapes peuplement (alternative humaine) et analyse | Humain |

## Hermes Agent

Le harness orchestre tout : il formule les stratégies d'enquête, pilote les services, rédige les narrations, peuple l'ontologie et vérifie la cohérence. Le dispositif utilise **deux profils** qui accompagnent l'agent sur tous ces volets — le [profil Enquête](../ressources/hermes-agent/profils-enquete/soul.md) et le [profil Copilot](../ressources/hermes-agent/profil-copilot/soul.md).

L'humain intervient à quatre moments clés : corriger la stratégie, relire la narration, valider le peuplement, puis corriger dans Kumu les incohérences signalées par l'agent. Le déroulé complet d'une vague : [le cas pratique](../tutoriel/cas-pratique.md).

## Zotero

La mémoire partagée : inscriptions remontées par vague, fichiers de contexte des agents, résultats (`individus.ttl`) et leur documentation. Un dossier par vague d'enquête : bien ranger une inscription dans Zotero, c'est la rendre exploitable par tous les autres outils (Hindsight, Kumu). La structure de la bibliothèque : [la logique système](logique-systeme.md).

## Brave Search

Le moteur de recherche web de l'agent : il alimente les stratégies d'enquête en identifiant les événements du territoire liés au sujet. On ne l'utilise jamais directement : l'agent formule les requêtes, l'humain les corrige, l'agent les exécute.

## Crawl4ai

Le crawling et le scraping du web : ramener les inscriptions depuis les URLs identifiées. Service auto-hébergé installé à la demande par l'agent à la première vague — le détail : [Crawl4ai](../ressources/hermes-agent/crawl4ai.md) ; son usage à l'étape de collecte : la skill [Enquêter](../ressources/hermes-agent/profils-enquete/skills/enqueter.md).

## MinerU

La conversion des PDF en Markdown : rendre les documents PDF exploitables par l'agent. Aucune intervention humaine, tout passe par la clé API branchée à l'installation.

## Hindsight

La mémoire long terme de l'agent : le [rôle détaillé du service dans le dispositif](../ressources/hermes-agent/hindsight.md). Le service tourne en tâche de fond sur le poste, aucune intervention humaine.

## LightRAG

La gestion de la connaissance documentaire du dispositif : le [rôle détaillé du service dans le dispositif](../ressources/hermes-agent/lightrag.md).

## ontology_population.py

Le script de peuplement (`zai-glm-5-3-flash`, multimodal). Le détail de son rôle à l'étape de peuplement : la skill [Peupler l'ontologie](../ressources/hermes-agent/profils-enquete/skills/peupler-ontologie.md).

## Vérification ontologique

La vérification de la cohérence du graphe peuplé : le [rôle détaillé](../ressources/hermes-agent/profils-enquete/skills/surveiller-ontologie.md).

## Kumu

La visualisation et la manipulation du graphe SNA : la base de connaissance devient une carte lisible (acteurs, liens, clusters, positions). L'export Zotero → Kumu produit la carte ; le travail humain commence alors : diagnostiquer la structure, comprendre les dynamiques, situer les acteurs, et concevoir les interventions (network weaving). Voir [la présentation](../dispositif/presentation.md#le-rendu-operationnel-network-weaving).

Kumu est aussi la **surface de saisie manuelle** du dispositif : l'enquêteur y saisit et corrige, à la main, les entités et relations du graphe, l'alternative humaine au script de peuplement. La saisie suit les mêmes exigences que le peuplement par l'agent : toute affirmation renvoie à un fragment d'inscription et à son acte de signature E13 ; la [grille de peuplement](../tutoriel/peupler-ontologie.md) s'applique à l'identique. L'agent vérifie ensuite l'export comme pour toute saisie, avant son versement au dépôt git partagé.

---

!!! success "Installation terminée"

    Votre poste est installé, câblé et vérifié : tous les prérequis sont réunis, les services locaux déployés, les clés des services en ligne branchées dans le `.env` de Hermes. Il n'y a plus rien à installer.

    Passez au [tutoriel](../tutoriel/cas-pratique.md) pour une première vague d'enquête complète.
