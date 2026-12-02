---
title: Créer une enquête
---

# Créer une enquête

Cette page du tutoriel met une enquête sur le poste : le profil Enquête qui la conduit, son dépôt Git, sa bibliothèque Zotero, son instance LightRAG et sa banque mémoire. Elle se lit après [l'installation du poste](../installation/prerequis.md) et avant [Mener la vague d'enquête](mener-vague-enquete.md), qui suppose l'enquête en place.

Une enquête vit sur un triptyque propre territoire, thématique, temps, consigné dans la `README.md` de son dépôt au cadrage ([glossaire](../ressources/glossaire.md)).

Dans Narragora, la création puis l'initialisation se demandent par la conversation : l'utilisateur demande la création au **profil Narragora** (le profil Enquête, le dépôt, l'instance LightRAG, la banque mémoire), puis le **profil Enquête** initialise l'enquête à sa première session (la fiche du dépôt, la bibliothèque Zotero, les clés). Cette page suit ce déroulé, sans en répéter le gestuel : la création vit dans [Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md), l'initialisation dans [Initialiser l'enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md).

## Nommer l'enquête

Le nom de l'enquête devient le nom du **profil Enquête** qui la conduit, un mot unique choisi par l'utilisateur : le profil Narragora installe le profil sous ce nom, seul le profil Enquête à le porter, le profil Narragora garde le sien (`narragora`).

Une enquête créée correspond à un profil Enquête, qui correspond à un dépôt Git ([logique système](../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)). Trois enfants d'un même compte de poste, trois noms distincts.

## Créer le dépôt ou le rejoindre

L'enquête vit dans un dépôt Git, créé depuis le [template officiel des enquêtes](https://github.com/Konsilion/narragora-enquete) et cloné sur le poste. Deux cas de figure, tranche selon la situation :

- **L'enquête est nouvelle.** Le profil Narragora crée le dépôt en ligne, à l'hébergeur indiqué, puis le clone sur le poste.
- **L'enquête existe déjà.** Le profil Narragora clone le dépôt, puis vérifie les droits d'écriture par un test de push réel, et s'arrête s'ils manquent. L'accès au dépôt et à la bibliothèque Zotero se demande à l'équipe ([Prérequis](../installation/prerequis.md)).

Le clone vit dans `~/.narragora/enquetes/<nom-enquete>/`, la racine du dépôt sur le poste. Le profil Narragora fixe le dossier de travail du profil Enquête sur cette racine, l'agent de l'enquête y vit, les fichiers de l'enquête y vivent.

## Initialiser l'enquête

Le profil Enquête initialise l'enquête, guidé par l'utilisateur, à la première session ([Initialiser l'enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md)) :

| Bloc | Rôle |
|---|---|
| **Dépôt Git** | Créé ou rejoint, il reçoit les résultats des vagues de l'enquête. |
| **Bibliothèque Zotero** | Une bibliothèque de groupe, jamais personnelle, où les vagues se déroulent de bout en bout. |
| **Clés des services en ligne** | Brave Search, MinerU, Zotero..., placées dans le `.env` du profil. |
| **Instance LightRAG** | Une instance par enquête, déployée dans la stack racine du poste par le profil Narragora. |
| **Banque mémoire Hindsight** | Une banque par enquête, `hermes-<nom-enquete>`, créée par le profil Narragora. |
| **Documentation de l'enquête** | Une base « Documentation/ » sous « Bases de connaissance/ », scaffold Zensical vierge embarqué par le template, sa constitution propre à l'enquête. |
| **Dossiers Hermes Agent de l'enquête** | Les dossiers `Hermes Agent/` du dépôt, livrés par le template. Le dossier `Hermes Agent/profil-narragora/` porte un add-on par skill officielle, même nom de fichier, le dossier `Hermes Agent/enquete/` les documents libres de l'équipe. |

Chaque ligne du tableau renvoie au gestuel complet : la création dans [Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md), l'initialisation dans [Initialiser l'enquête](../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md), la documentation dans [Accompagner la documentation](../ressources/hermes-agent/profils-enquete/skills/enquete-documentation.md), les services en ligne dans la section [Services en ligne](../ressources/services-en-ligne/fournisseur-llm.md), les services locaux du poste dans la section [Services locaux](../ressources/services-locaux/lightrag.md).

La bibliothèque Zotero de l'enquête ne se confond pas avec le dépôt : les corpus et narrations vivent dans la bibliothèque, le dépôt reçoit le résultat des vagues au merge, et son dossier `Bases de connaissance/Bibliotheque/` ne porte que la logique du lien, aucune information d'état.

## Première session

L'enquête initialisée (fiche validée, bibliothèque branchée, clés en place), l'enquête commence par sa première vague : ouvrez une session du profil Enquête (`<nom-enquete>`) et déroulez [Mener la vague d'enquête](mener-vague-enquete.md), qui suit une vague complète de l'étape 0 à l'étape 6.

Le lecteur qui vient d'une enquête existante garde l'essentiel : le dépôt est déjà sur le poste, la bibliothèque déjà connectée, la première session reprend la documentation là où elle en est.

---

!!! tip "Raccourci"
    Le déploiement de Narragora se termine par une proposition : « Une fois la stack en place, propose-moi de créer une enquête (profil Enquête) » ([Hermes Desktop](../installation/hermes.md)). L'installation vient d'être faite ? L'initialisation se demande dans la suite de la conversation.
