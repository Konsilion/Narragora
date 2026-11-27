---
title: Prérequis
---

# Prérequis

Avant de commencer, réunissez les **logiciels** et les **comptes et clés** ci-dessous. Toutes les informations nécessaires à l'installation du poste vivent dans la section [Ressources](../ressources/services-locaux/docker-compose/copilot.md) de la documentation, et l'installation proprement dite (Hermes Desktop, puis le déploiement des services) peut être confiée à l'agent par un prompt unique (voir [Hermes Desktop, §3](hermes.md#3-lancer-linstallation-de-narragora)).

## Fourni par l'équipe

- [ ] **Cette documentation.** Toutes les informations utiles et nécessaires à l'installation et au fonctionnement de Narragora se trouvent dans la section [Ressources](../ressources/services-locaux/docker-compose/copilot.md) du site.
- [ ] **L'accès à la bibliothèque de groupe Zotero de l'enquête** (demandez-le à l'équipe, un administrateur vous invite au groupe).
- [ ] **L'accès au dépôt Git de l'enquête** (demandez-le à l'équipe), qui reçoit le résultat des vagues d'enquête, ramené par le merge de leur branche (voir [la logique système](../dispositif/logique-systeme/logique-systeme.md)). Le dépôt officiel de Narragora est public, seule l'équipe de recherche en a les droits d'écriture.

## Pré-requis

### Logiciels à préparer

- [ ] **Docker** (20.10 ou plus récent) et **docker compose** (v2.24 ou plus récent, généralement inclus avec Docker), via [docs.docker.com](https://docs.docker.com/desktop/){: target="_blank"}. Les services auto-hébergés (Hindsight, LightRAG, Crawl4ai) tournent dans Docker sur le poste.
- [ ] **git**, pour cloner des dépôts et pousser les résultats des vagues vers le dépôt Git de l'enquête (voir [la logique système](../dispositif/logique-systeme/logique-systeme.md)).
- [ ] **Hermes Desktop**, l'application de Narragora, à installer page [Hermes Desktop](hermes.md).

### Comptes et clés à créer

- [ ] **Compte Zotero + clé API** (lecture/écriture sur le groupe), à créer sur [zotero.org](https://www.zotero.org/user/register/) puis [zotero.org/settings/keys](https://www.zotero.org/settings/keys) (le détail sur [Zotero](../ressources/services-en-ligne/zotero.md)).
- [ ] **Clé API Brave Search** (plan Free, 2 000 requêtes/mois), à créer sur [brave.com/search/api](https://brave.com/search/api/) (le détail sur [Brave Search](../ressources/services-en-ligne/brave-search.md)).
- [ ] **Clé API MinerU**, à créer sur [mineru.net](https://mineru.net) (le détail sur [MinerU](../ressources/services-en-ligne/mineru.md)).
- [ ] **Clé API du fournisseur LLM** (Mistral AI), à obtenir par l'utilisateur (le détail sur le [Fournisseur LLM](../ressources/services-en-ligne/fournisseur-llm.md)).
- [ ] **Compte Kumu** (gratuit), à créer sur [kumu.io](https://kumu.io/) (le détail sur [Kumu](../ressources/services-en-ligne/graphe-sna.md)).

Commencez par [installer Hermes Desktop](hermes.md).
