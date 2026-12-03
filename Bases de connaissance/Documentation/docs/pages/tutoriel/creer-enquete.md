---
title: Créer une enquête
---

# Créer une enquête

Cette page du tutoriel ouvre une enquête sur le poste : le profil unique qui la conduit, son dépôt Git, sa bibliothèque Zotero et son instance LightRAG. Elle se lit après [l'installation du poste](../installation/prerequis.md) et avant [Mener la vague d'enquête](mener-vague-enquete.md), qui suppose l'enquête en place.

Une enquête vit sur un triptyque propre territoire, thématique, temps, consigné dans la `README.md` de son dépôt au cadrage ([glossaire](../ressources/glossaire.md)).

Dans Narragora, l'ouverture puis l'initialisation se demandent par la conversation, au profil unique : l'utilisateur demande l'ouverture (le dépôt, l'instance LightRAG), puis le profil initialise l'enquête à sa première session (la fiche du dépôt, la bibliothèque Zotero, les clés). Cette page suit ce déroulé, sans en répéter le gestuel : l'ouverture vit dans [Gérer le profil et les enquêtes](../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md), l'initialisation dans [Initialiser l'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-initialisation.md).

## 1. Nommer l'enquête

Le nom de l'enquête est un mot unique choisi par l'utilisateur. Il nomme le dépôt de l'enquête, plus jamais un profil : le profil Narragora s'installe une fois pour le poste, sous le nom `narragora`.

Une enquête correspond à un dépôt Git ([logique système](../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)). Deux enquêtes d'un même poste portent deux noms distincts.

## 2. Créer le dépôt ou le rejoindre

L'enquête vit dans un dépôt Git, créé depuis le [template officiel des enquêtes](https://github.com/Konsilion/narragora-enquete) et cloné sur le poste. Deux cas de figure, tranche selon la situation :

- **L'enquête est nouvelle.** Le profil crée le dépôt en ligne, à l'hébergeur indiqué, puis le clone sur le poste.
- **L'enquête existe déjà.** Le profil clone le dépôt, puis vérifie les droits d'écriture par un test de push réel, et s'arrête s'ils manquent. L'accès au dépôt et à la bibliothèque Zotero se demande à l'équipe ([Prérequis](../installation/prerequis.md)).

Le clone vit dans `~/.narragora/<nom-enquete>/`, la racine du dépôt sur le poste. Le profil travaille depuis `~/.narragora/`, la racine de tous les dépôts, l'agent y accède à l'enquête et à ses fichiers.

## 3. Initialiser l'enquête

Le profil initialise l'enquête, guidé par l'utilisateur, à la première session ([Initialiser l'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-initialisation.md)) :

| Bloc | Rôle |
|---|---|
| **Dépôt Git** | Créé ou rejoint, il reçoit les résultats des vagues de l'enquête. |
| **Bibliothèque Zotero** | Une bibliothèque de groupe, jamais personnelle, où les vagues se déroulent de bout en bout. |
| **Clés des services en ligne** | Brave Search, MinerU, Zotero..., placées dans le `.env` du profil. |
| **Instance LightRAG** | Une instance par enquête, déployée dans la stack du poste par le profil lui-même. |
| **Banque mémoire Hindsight** | La banque `hermes-narragora`, créée à l'installation du profil, une seule pour toutes les enquêtes ; les mémoires de l'enquête y portent le tag de son nom. |
| **Documentation de l'enquête** | Une base « Documentation/ » sous « Bases de connaissance/ », scaffold Zensical vierge embarqué par le template, sa constitution propre à l'enquête. |
| **Dossiers Hermes Agent de l'enquête** | Les dossiers `Hermes Agent/` du dépôt, livrés par le template. Le dossier `Hermes Agent/profil-narragora/` porte un add-on par skill officielle, même nom de fichier, le dossier `Hermes Agent/enquete/` les documents libres de l'équipe. |

Chaque ligne du tableau renvoie au gestuel complet : l'ouverture dans [Gérer le profil et les enquêtes](../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md), l'initialisation dans [Initialiser l'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-initialisation.md), la documentation dans [Accompagner la documentation](../ressources/hermes-agent/profil-narragora/skills/enquete-documentation.md), les services en ligne dans la section [Services en ligne](../ressources/services-en-ligne/fournisseur-llm.md), les services locaux du poste dans la section [Services locaux](../ressources/services-locaux/lightrag.md).

La bibliothèque Zotero de l'enquête ne se confond pas avec le dépôt : les corpus et narrations vivent dans la bibliothèque, le dépôt reçoit le résultat des vagues au merge, et son dossier `Bases de connaissance/Bibliotheque/` ne porte que la logique du lien, aucune information d'état.

## 4. Première session

L'enquête initialisée (fiche validée, bibliothèque branchée, clés en place), l'enquête commence par sa première vague : ouvrez une session du profil (`narragora`) et déroulez [Mener la vague d'enquête](mener-vague-enquete.md), qui suit une vague complète de l'étape 0 à l'étape 6.

Le lecteur qui vient d'une enquête existante garde l'essentiel : le dépôt est déjà sur le poste, la bibliothèque déjà connectée, la première session reprend la documentation là où elle en est.

---

!!! tip "Raccourci"
    Le déploiement de Narragora se termine par la première session du profil unique : la stack en place, l'ouverture d'une enquête se demande à la conversation ([Hermes Desktop](../installation/hermes.md)). L'installation vient d'être faite ? L'ouverture puis l'initialisation se demandent dans la suite de la conversation.
