---
title: Ouvrir une enquête
---

# Ouvrir une enquête

Dans Narragora, une enquête s'ouvre en créant le profil Enquête qui la conduit. L'utilisateur le nomme. Le profil Narragora installe le profil Enquête (`hermes profile install Documentation/docs/assets/hermes-agent/profil-enquete --name`, lancé depuis la racine du clone), applique au nouveau profil le bloc modèle du poste et son niveau de raisonnement, règle le temps d'attente des questions à illimité sur le nouveau profil (la clé `agent.clarify_timeout`, voir [Hermes Desktop](../../../installation/hermes.md#4-regler-le-temps-dattente-des-questions)), puis sème sa mémoire avant sa première session (la version de référence de [MEMORY.md](memory.md), copiée du dépôt dans le dossier du nouveau profil). Il fixe ensuite le dossier de travail du profil sur le dépôt de l'enquête, par la clé officielle `terminal.cwd`. Il crée enfin la banque mémoire Hindsight du profil, `hermes-<nom-enquete>`, et branche le profil dessus. Le profil câble alors le périmètre de l'enquête, le dépôt Git, la bibliothèque Zotero, les clés des services en ligne et l'instance LightRAG de l'enquête. Un profil Enquête correspond à **une enquête**. Le dossier de travail du profil **est** le dépôt Git de cette enquête. La place du dépôt dans la base de connaissance se lit dans la [logique système](../../../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance).

## Nommer le profil

Le nom du profil Enquête est choisi par l'utilisateur. C'est un mot unique, le nom de l'enquête ; seul le profil Enquête s'installe sous ce nom, le [profil Narragora](../profil-narragora/soul.md) porte son nom fixe, `narragora`.

## Créer le dépôt ou le rejoindre

L'enquête vit dans un dépôt Git, créé depuis le template officiel des enquêtes (<https://github.com/Konsilion/narragora-enquete>), cloné dans `~/.narragora/enquetes/<nom-enquete>/`, la racine du dépôt sur le poste. La documentation du dispositif ne voyage pas dans les dépôts d'enquête, elle vit dans le dépôt officiel de Narragora.

- **L'enquête existe déjà.** Son dépôt existe en ligne. Le profil clone le dépôt, puis vérifie ses droits d'écriture par un test de push réel, avant toute autre action. Si les droits manquent, il s'arrête et le dit. Le dépôt est privé : cloner, tirer et pousser s'authentifient par le jeton du poste (`~/.github-token`, voir [Forge Git](../../services-en-ligne/forge-git.md)), le gestuel Git authentifié vit dans la skill Git du profil.
- **L'enquête est nouvelle.** Aucun dépôt n'existe. Le profil crée le dépôt en ligne, depuis le template officiel des enquêtes, à l'hébergeur indiqué par l'utilisateur, puis le clone sur le poste.

Le clone du dépôt vit dans `~/.narragora/enquetes/<nom-enquete>/`, qui est la racine du dépôt Git de l'enquête. C'est le dossier de travail du profil Enquête, fixé par le geste officiel `hermes -p <nom-enquete> config set terminal.cwd /home/<utilisateur>/.narragora/enquetes/<nom-enquete>/`. L'agent y vit, les fichiers de l'enquête y vivent. Le `README.md` du dépôt est la **fiche de présentation de l'enquête** : elle porte le projet seul — son cadre, sa question de départ, son corpus initial, ses trois axes (territoire, temporalité, thématique) en sections à part entière —, consignés par le profil Enquête au cadrage et validés par l'enquêteur. Les vagues ne s'y consignent pas, elles se lisent dans leurs traces : commits, corpus, narrations, `individus.ttl`, `commits.ttl`. Seuls les dossiers `TBox/`, `ABox/`, `RAG/` et `Zotero/` sont propres au dispositif, le reste du dépôt appartient à l'enquête. Le dossier `Zotero/` du dépôt porte la logique du lien avec la bibliothèque Zotero et le gabarit `vague-template/` recopié à l'ouverture de chaque vague ; il ne porte aucune information d'état de la bibliothèque (racines « en cours » et « terminées », corpus), qui vit dans la bibliothèque Zotero de l'enquête. Les narrations vivent dans la bibliothèque Zotero de l'enquête, le merge de la branche ramène le résultat de la vague sur le dépôt. La contrainte vaut pour les enquêtes ouvertes après cette doctrine, les clones existants restent où ils sont.

## Connecter la bibliothèque Zotero

Le profil demande à l'utilisateur la bibliothèque de groupe Zotero de l'enquête. Chaque enquête compte **une bibliothèque de groupe**, jamais une bibliothèque personnelle. Le gestuel complet (création de la clé API, branchement de la bibliothèque) vit dans [Zotero](../../services-en-ligne/zotero.md), cette page ne le répète pas. C'est dans cette bibliothèque que les vagues de l'enquête se déroulent de bout en bout. La place de Zotero dans le flux se lit dans la [logique système](../../../dispositif/logique-systeme/logique-systeme.md).

Le dépôt de l'enquête, lui, ne porte aucune information d'état de la bibliothèque : son dossier `Zotero/`, hérité du template officiel, porte la logique du lien et le gabarit `vague-template/` seul. Les racines « en cours » et « terminées », les notes et les corpus vivent dans la bibliothèque Zotero de l'enquête, seul le gabarit `vague-template/` (la structure, aucune information d'état) est recopié à l'ouverture de chaque vague.

## Brancher les clés des services en ligne

Le profil demande chaque clé des services en ligne (Brave Search, MinerU, etc.) puis la place dans le `.env` de Hermes, avec le jeton du serveur Crawl4AI du poste (CRAWL4AI_API_TOKEN, la valeur vit dans le `.env` de la stack). Le branchement des services vit dans la section [Services en ligne](../../services-en-ligne/fournisseur-llm.md), à commencer par le [Fournisseur LLM](../../services-en-ligne/fournisseur-llm.md).

## Déployer l'instance LightRAG de l'enquête

Chaque profil Enquête a **son instance LightRAG**, sur un port distinct de `9621`, celui de l'instance de la Documentation. L'instance vit dans la **stack racine du poste** (`~/.narragora/docker-compose.yml`), comme un bloc service profilé au nom de l'enquête (attribut officiel `profiles`), monté sur le dossier `RAG/` du dépôt de l'enquête. C'est le profil Narragora qui ajoute le bloc, attribue le port et démarre l'instance à l'ouverture (voir [LightRAG](../../services-locaux/lightrag.md#linstance-dune-enquete)). Le profil Enquête ne touche pas à Docker, il interroge son API locale sur `http://127.0.0.1:<port attribué>`.

Son corpus est mutualisé entre les membres de l'enquête. Après un pull, chaque membre reconstruit ses vecteurs avec l'outil officiel `lightrag-rebuild-vdb`, puis commite et pousse. Le gestuel complet de mutualisation vit dans le `README.md` du dossier `RAG/` du dépôt.

La doctrine de mutualisation se lit dans [LightRAG](../../services-locaux/lightrag.md), le paramétrage de l'instance dans [LightRAG, l'instance d'une enquête](../../services-locaux/lightrag.md#linstance-dune-enquete).

## Créer la banque mémoire Hindsight du profil

Chaque profil Enquête a **sa banque mémoire** dans le Hindsight du poste, elle part de zéro avec l'enquête. C'est le profil Narragora qui la crée à l'ouverture, en même temps qu'il installe le profil et déploie l'instance LightRAG (voir [Hindsight](../../services-locaux/hindsight.md)) : banque `hermes-<nom-enquete>`, branchement du profil par son fichier `hindsight/config.json`, vérification par un tour réel. Le profil Enquête ne crée rien, il consomme sa banque déjà en place.

## Enquête ouverte

Une fois le périmètre câblé (dépôt, bibliothèque Zotero, clés, instance LightRAG, banque mémoire Hindsight), l'enquête peut commencer. La première vague suit le [cas pratique](../../../tutoriel/cas-pratique.md).

Les autres services du poste (Hindsight, Qdrant, Crawl4AI, les données locales) sont déjà déployés par le [profil Narragora](../profil-narragora/soul.md) à l'installation, l'instance LightRAG de l'enquête et sa banque mémoire Hindsight le sont à son ouverture, créées et branchées par le profil Narragora. Le profil Enquête ne déploie rien et ne crée rien, il interroge ses API locales, sa banque mémoire déjà en place.
