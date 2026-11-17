# Outils & usages : quand utiliser quoi

Cette page sert d'aide-mémoire : pour chaque outil du dispositif, à quoi il sert, quand l'utiliser et qui le pilote.

## Vue synthétique

| Outil | À quoi ça sert | Quand | Piloté par |
|---|---|---|---|
| [Hermes Agent](#hermes-agent) | Orchestration générale | Tout au long | Agent + humain |
| [Zotero](#zotero) | Mémoire partagée | Tout au long | Les deux |
| [Brave Search](#brave-search) | Recherche web | Étape stratégie | Agent |
| [Crawl4ai](#crawl4ai) | Crawl / scrape | Étape collecte | Agent |
| [MinerU](#mineru) | PDF → Markdown | Étape collecte | Agent |
| [Hindsight](#hindsight) | Mémoire long terme | Entre sessions | Agent |
| [ontology_population.py](#ontology_populationpy) | Peuplement | Étape peuplement | Agent, validé par l'humain |
| [Vérification ontologique](#verification-ontologique) | Cohérence | Étape vérification (+ continu) | Agent (autocorrection) |
| [Kumu](#kumu) | Visualisation SNA | Étape analyse | Humain |

## Hermes Agent

**À quoi ça sert.** Le harness orchestre tout : il formule les stratégies d'enquête, pilote les services, rédige les narrations, peuple l'ontologie et vérifie la cohérence. Le dispositif utilise **un seul profil**, qui accompagne l'agent sur tous ces volets, de la conduite de l'enquête à la compréhension de l'ontologie.

**Quand.** En continu. L'humain intervient à trois moments clés : corriger la stratégie, relire la narration, valider le peuplement.

**Usage.** On lance une vague d'enquête par un prompt, on suit le flux, on valide à chaque étape. Voir [le cas pratique](cas-pratique.md).

## Zotero

**À quoi ça sert.** La mémoire partagée : inscriptions remontées par vague, fichiers de contexte des agents, résultats (`individus.ttl`) et leur documentation.

**Quand.** En continu, chaque inscription collectée y est déposée ; chaque résultat s'y archive.

**Usage.** Un dossier par vague d'enquête. Bien ranger une inscription dans Zotero, c'est la rendre exploitable par tous les autres outils. Voir [l'installation](../installation/zotero.md).

## Brave Search

**À quoi ça sert.** Le moteur de recherche web de l'agent : il alimente les stratégies d'enquête en identifiant les événements du territoire liés au sujet.

**Quand.** Étape 0 du flux (stratégie), l'agent formule des requêtes, l'humain les corrige, l'agent les exécute.

**Usage.** On ne l'utilise jamais directement : tout passe par l'agent. L'humain corrige les requêtes proposées.

## Crawl4ai

**À quoi ça sert.** Le crawling et le scraping du web : ramener les inscriptions (pages, PDF, comptes rendus, articles, contenus média) depuis les URLs identifiées.

**Quand.** Étape 1 du flux (collecte), automatiquement après la recherche.

**Usage.** Installé à la demande de l'agent lors de la première vague (`pip install crawl4ai`). On valide l'installation, l'agent fait le reste.

## MinerU

**À quoi ça sert.** La conversion des PDF en Markdown : rendre les documents PDF exploitables par l'agent.

**Quand.** Étape 1 du flux (collecte), automatiquement sur chaque PDF remonté par le crawl.

**Usage.** Nécessite une clé API (voir [l'installation](../installation/services.md#2-mineru)). Aucune intervention humaine.

## Hindsight

**À quoi ça sert.** La mémoire long terme de l'agent : il actualise son contexte entre les sessions, retient les acquis des vagues précédentes.

**Quand.** Entre les sessions et entre les vagues, en continu, de façon transparente.

**Usage.** Aucune intervention : le service auto-hébergé tourne en tâche de fond. Voir [la logique système](../dispositif/logique-systeme.md).

## ontology_population.py

**À quoi ça sert.** Le script de peuplement (zai-glm-5-3-flash, multimodal) : il transforme la narration de l'agent en entités et relations, et écrit le fichier `individus.ttl`.

**Quand.** Étape 3 du flux (peuplement), après la narration relue et corrigée.

**Usage.** L'humain valide les déclarations justificatives : chaque assertion doit renvoyer à un fragment d'inscription. C'est le moment d'appliquer [les quatre gestes](quatre-gestes.md).

## Vérification ontologique

**À quoi ça sert.** La vérification de la cohérence du graphe peuplé : s'assurer qu'aucune contradiction n'existe entre les assertions du `individus.ttl` et l'ontologie.

**Quand.** Étape 4 du flux (vérification), puis en continu : l'agent surveille la cohérence de la base, y compris après la visualisation ou la manipulation du graphe dans Kumu.

**Usage.** Portée entièrement par l'agent : en cas d'incohérence, il tente d'abord l'autocorrection ; seule une incohérence persistante est remontée à l'humain. Aucune manipulation d'éditeur d'ontologie n'est requise.

??? note "Sous le capot"

    Les vérificateurs et raisonneurs nécessaires sont déjà définis par les ontologies du dispositif (CIDOC CRM et ses extensions, GeoSPARQL, OWL-Time, contraintes SWRL) : l'agent mobilise le raisonneur pertinent selon ce que l'ontologie embarque.

## Kumu

**À quoi ça sert.** La visualisation du graphe SNA : la base de connaissance devient une carte lisible (acteurs, liens, clusters, positions).

**Quand.** Étape 5 du flux (analyse), une fois la base peuplée et vérifiée.

**Usage.** L'export Zotero → Kumu produit la carte. Le travail humain commence alors : diagnostiquer la structure, comprendre les dynamiques, situer les acteurs, et concevoir les interventions (network weaving). Voir [la présentation](../dispositif/presentation.md#le-rendu-operationnel-network-weaving).
