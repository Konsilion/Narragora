---
title: Prérequis
---

# Prérequis

Avant de commencer, réunissez les **logiciels** et les **comptes et clés** ci-dessous. Toutes les informations nécessaires à l'installation du poste vivent dans la section [Ressources](../ressources/services-locaux/docker-compose/narragora.md) de la documentation, et l'installation proprement dite (Hermes Desktop, puis le déploiement des services) peut être confiée à l'agent par un prompt unique (voir [Hermes Desktop, §3](hermes.md#3-lancer-linstallation-de-narragora)).

## Le parcours d'installation

L'installation complète compte sept étapes, dans l'ordre, à cocher au fil de l'avancement pour toujours savoir où l'on en est. Les étapes 3 à 6 sont couvertes par ce prompt unique, l'agent les enchaîne sans autre intervention de votre part que les clés demandées.

- [ ] **1. Installer les prérequis.** Les logiciels et les comptes et clés des deux sections ci-dessous.
- [ ] **2. Installer Hermes Desktop et son paramétrage de base.** Le fournisseur LLM et le modèle en place ([Hermes Desktop](hermes.md)).
- [ ] **3. Cloner le dépôt officiel de Narragora** (<https://github.com/Konsilion/Narragora>) dans le dossier caché `~/.narragora/officiel/narragora/`, l'unique emplacement de tout ce qui est Narragora sur le poste ([La stack Narragora](../ressources/services-locaux/docker-compose/narragora.md)).
- [ ] **4. Installer le profil Narragora.** Le profil par défaut de Hermes l'importe depuis le clone, au prompt de déploiement ([Hermes Desktop, §3](hermes.md#3-lancer-linstallation-de-narragora)).
- [ ] **5. Paramétrer Narragora.** Le profil Narragora déploie la stack des services locaux et branche les clés des services en ligne ([Hermes Desktop, §3](hermes.md#3-lancer-linstallation-de-narragora)).
- [ ] **6. Créer un profil Enquête.** Le profil Narragora l'installe une fois la stack en place, le bloc modèle du poste et son niveau de raisonnement s'appliquent à la création ([Gérer les profils Enquête](../../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)).
- [ ] **7. Paramétrer l'enquête** (existante ou nouvelle). Le profil Enquête câble le périmètre, le dépôt Git cloné dans `~/.narragora/enquetes/<nom-enquete>/`, la bibliothèque Zotero de groupe, les clés et l'instance LightRAG : la création (profil Enquête, dépôt, instance LightRAG) appartient au profil Narragora ([Gérer les profils Enquête](../../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)), l'initialisation (fiche, Zotero, clés) au profil Enquête ([Initialiser l'enquête](../../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md)).

## Fourni par l'équipe

- [ ] **Cette documentation.** Toutes les informations utiles et nécessaires à l'installation et au fonctionnement de Narragora se trouvent dans la section [Ressources](../ressources/services-locaux/docker-compose/narragora.md) du site.
- [ ] **L'accès à la bibliothèque de groupe Zotero de l'enquête** (demandez-le à l'équipe, un administrateur vous invite au groupe).
- [ ] **L'accès au dépôt Git de l'enquête** (demandez-le à l'équipe), qui reçoit le résultat des vagues d'enquête, ramené par le merge de leur branche (voir [la logique système](../dispositif/logique-systeme/logique-systeme.md)). Le dépôt officiel de Narragora est public, seule l'équipe de recherche en a les droits d'écriture. La forge est documentée dans [Forge Git](../ressources/services-en-ligne/forge-git.md).

## Prérequis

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
- [ ] **Compte GitHub**, à créer sur [github.com/signup](https://github.com/signup) (le détail sur [Forge Git](../ressources/services-en-ligne/forge-git.md)).

Commencez par [installer Hermes Desktop](hermes.md).
