---
title: Prérequis
---

# Prérequis

Avant de commencer, réunissez les **logiciels** et les **comptes et clés** ci-dessous : toutes les informations nécessaires à l'installation du poste vivent dans la section [Ressources](../ressources/hermes-agent/hindsight.md) de la documentation, et l'installation proprement dite (Hermes Desktop, puis le déploiement des services) peut être confiée à l'agent par un prompt unique (voir [Hermes Desktop, §4](hermes.md#4-lancer-linstallation-du-dispositif)).

## Fourni par l'équipe

- [ ] **Cette documentation.** C'est la seule chose fournie par l'équipe : toutes les informations utiles et nécessaires à l'installation et au fonctionnement du dispositif se trouvent dans la section [Ressources](../ressources/hermes-agent/profils-install.md) du site.

## Pré-requis

### Logiciels à préparer

- [ ] **Docker** (20.10 ou plus récent) et **docker compose** (v2.24 ou plus récent, généralement inclus avec Docker) — [docs.docker.com](https://docs.docker.com/desktop/){: target="_blank"}. Les services auto-hébergés (Hindsight, LightRAG, Crawl4ai) tournent dans Docker sur le poste.
- [ ] **git** — pour cloner des dépôts et pousser les exports `.ttl` vers le dépôt partagé (voir [la logique système](logique-systeme.md)).
- [ ] **Hermes Desktop** — l'application du dispositif, à installer page [Hermes Desktop](hermes.md).

### Comptes et clés à créer

- [ ] **Compte Zotero + clé API** (lecture/écriture sur le groupe) — [zotero.org](https://www.zotero.org/user/register/) puis [zotero.org/settings/keys](https://www.zotero.org/settings/keys) — le détail : [Zotero](../ressources/hermes-agent/zotero.md).
- [ ] **Clé API Brave Search** (plan Free, 2 000 requêtes/mois) — [brave.com/search/api](https://brave.com/search/api/) — le détail : [Brave Search](../ressources/hermes-agent/brave-search.md).
- [ ] **Clé API MinerU** — [mineru.net](https://mineru.net) — le détail : [MinerU](../ressources/hermes-agent/mineru.md).
- [ ] **Compte Kumu** (gratuit) — [kumu.io](https://kumu.io/) — le détail : [Kumu](../ressources/hermes-agent/graphe-sna.md).
- [ ] **Accès au dépôt git partagé** du dispositif (demandez-le à l'équipe), qui reçoit les exports `.ttl` du graphe — voir [la logique système](logique-systeme.md).

Commencez par [installer Hermes Desktop](hermes.md).
