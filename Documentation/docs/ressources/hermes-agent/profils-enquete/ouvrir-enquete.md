---
title: Ouvrir une enquête
---

# Ouvrir une enquête

Dans Narragora, une enquête s'ouvre en créant le profil Enquête qui la conduit. L'utilisateur le nomme. Le profil Narragora installe le profil Enquête (`hermes profile install Documentation/docs/assets/hermes-agent/profil-enquete --name`, lancé depuis la racine du clone), applique au nouveau profil le bloc modèle du poste et son niveau de raisonnement, puis le profil câble le périmètre de l'enquête, le dépôt Git, la bibliothèque Zotero, les clés des services en ligne, l'instance LightRAG et la banque mémoire Hindsight du profil. Un profil Enquête correspond à **une enquête**. Le dossier de travail du profil **est** le dépôt Git de cette enquête. La place du dépôt dans la base de connaissance se lit dans la [logique système](../../../dispositif/logique-systeme/logique-systeme.md#4-la-base-de-connaissance).

## Nommer le profil

Le nom du profil est choisi par l'utilisateur. C'est un mot unique, le nom de l'enquête. Le [profil Narragora](../profil-narragora/soul.md) comme le profil Enquête se créent au nom voulu.

## Créer le dépôt ou le rejoindre

L'enquête vit dans un dépôt Git, créé depuis le template du dépôt officiel de Narragora (<https://github.com/Konsilion/Narragora>).

- **L'enquête existe déjà.** Son dépôt existe en ligne. Le profil clone le dépôt, puis vérifie ses droits d'écriture par un test de push réel, avant toute autre action. Si les droits manquent, il s'arrête et le dit.
- **L'enquête est nouvelle.** Aucun dépôt n'existe. Le profil crée le dépôt en ligne, depuis le template du dépôt officiel, à l'hébergeur indiqué par l'utilisateur, puis le clone sur le poste.

La localisation du clone est libre, chaque membre clone où il veut. Le dossier choisi est le dossier de travail du profil Enquête. L'agent y vit, les fichiers de l'enquête y vivent. Les narrations vivent dans la bibliothèque Zotero de l'enquête, le merge de la branche ramène le résultat de la vague sur le dépôt.

## Connecter la bibliothèque Zotero

Le profil demande à l'utilisateur la bibliothèque de groupe Zotero de l'enquête. Chaque enquête compte **une bibliothèque de groupe**, jamais une bibliothèque personnelle. Le gestuel complet (création de la clé API, branchement de la bibliothèque) vit dans [Zotero](../../services-en-ligne/zotero.md), cette page ne le répète pas. C'est dans cette bibliothèque que les vagues de l'enquête se déroulent de bout en bout. La place de Zotero dans le flux se lit dans la [logique système](../../../dispositif/logique-systeme/logique-systeme.md).

## Brancher les clés des services en ligne

Le profil demande chaque clé des services en ligne (Brave Search, MinerU, etc.) puis la place dans le `.env` de Hermes. Le gestuel complet vit dans [Brave Search](../../services-en-ligne/brave-search.md), première page du branchement.

## Déployer l'instance LightRAG de l'enquête

Chaque profil Enquête a **son instance LightRAG**, sur un port distinct de `9621`, celui de l'instance de la Documentation. L'instance est montée sur le dossier `LightRAG/` du dépôt de l'enquête, dans la **stack propre du profil Enquête**, déployée à l'ouverture (voir [Docker compose – Enquêteur](../../services-locaux/docker-compose/enqueteur.md)).

Son corpus est mutualisé entre les membres de l'enquête. Après un pull, chaque membre reconstruit ses vecteurs avec l'outil officiel `lightrag-rebuild-vdb`, puis commite et pousse. Le gestuel complet de mutualisation vit dans le `README.md` du dossier `LightRAG/` du dépôt.

La doctrine de mutualisation se lit dans [LightRAG](../../services-locaux/lightrag.md), le paramétrage de la stack d'enquête dans [Docker compose – Enquêteur](../../services-locaux/docker-compose/enqueteur.md).

## Créer la banque mémoire Hindsight du profil

Chaque profil Enquête a **sa banque mémoire** dans le Hindsight du poste, elle part de zéro avec l'enquête. Le profil crée la banque `hermes-<nom-du-profil>` par l'API du service (voir [Hindsight](../../services-locaux/hindsight.md)), puis vérifie qu'elle répond. La doctrine une banque par profil vit dans la page [Hindsight](../../services-locaux/hindsight.md).

## Enquête ouverte

Une fois le périmètre câblé (dépôt, bibliothèque Zotero, clés, instance LightRAG, banque mémoire Hindsight), l'enquête peut commencer. La première vague suit le [cas pratique](../../../tutoriel/cas-pratique.md).

Les autres services du poste (Hindsight, Qdrant, Crawl4AI, les données locales) sont déjà déployés par le [profil Narragora](../profil-narragora/soul.md) à l'installation. Le profil Enquête n'installe rien d'autre que son instance LightRAG, il crée sa banque mémoire dans le Hindsight déjà en place.
