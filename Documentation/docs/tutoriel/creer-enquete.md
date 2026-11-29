---
title: Créer une enquête
---

# Créer une enquête

Cette page du tutoriel ouvre une enquête sur le poste : le profil Enquête qui la conduit, son dépôt Git, sa bibliothèque Zotero, son instance LightRAG et sa banque mémoire. Elle se lit après [l'installation du poste](../installation/prerequis.md) et avant [le cas pratique](cas-pratique.md), qui suppose l'enquête ouverte.

Une enquête vit sur un triptyque propre territoire, thématique, temps, consigné dans la `README.md` de son dépôt au cadrage ([glossaire](../ressources/glossaire.md)).

Dans Narragora, une enquête s'ouvre par la conversation : l'utilisateur demande l'ouverture au **profil Narragora**, et l'agent enchaîne les gestes en rendant compte à chacun. Cette page suit ce déroulé, sans en répéter le gestuel : la doctrine complète vit dans [Ouvrir une enquête](../ressources/hermes-agent/profils-enquete/ouvrir-enquete.md).

## Nommer l'enquête

Le nom de l'enquête devient le nom du **profil Enquête** qui la conduit, un mot unique choisi par l'utilisateur : le profil Narragora installe le profil sous ce nom, seul le profil Enquête à le porter, le profil Narragora garde le sien (`narragora`).

Une enquête ouverte correspond à un profil Enquête, qui correspond à un dépôt Git ([logique système](../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)). Trois enfants d'un même compte de poste, trois noms distincts.

## Créer le dépôt ou le rejoindre

L'enquête vit dans un dépôt Git, créé depuis le [template officiel des enquêtes](https://github.com/Konsilion/narragora-enquete) et cloné sur le poste. Deux cas de figure, tranche selon la situation :

- **L'enquête est nouvelle.** Le profil crée le dépôt en ligne, à l'hébergeur indiqué, puis le clone sur le poste.
- **L'enquête existe déjà.** Le profil clone le dépôt, puis vérifie les droits d'écriture par un test de push réel, et s'arrête s'ils manquent. L'accès au dépôt et à la bibliothèque Zotero se demande à l'équipe ([Prérequis](../installation/prerequis.md)).

Le clone vit dans `~/.narragora/enquetes/<nom-enquete>/`, la racine du dépôt sur le poste. Le profil Narragora fixe le dossier de travail du profil Enquête sur cette racine, l'agent de l'enquête y vit, les fichiers de l'enquête y vivent.

## Câbler le périmètre

Le profil Enquête câble le périmètre de l'enquête, guidé par l'utilisateur, à la première session :

| Bloc | Rôle |
|---|---|
| **Dépôt Git** | Créé ou rejoint, il reçoit les résultats des vagues de l'enquête. |
| **Bibliothèque Zotero** | Une bibliothèque de groupe, jamais personnelle, où les vagues se déroulent de bout en bout. |
| **Clés des services en ligne** | Brave Search, MinerU, Zotero..., placées dans le `.env` du profil. |
| **Instance LightRAG** | Une instance par enquête, déployée dans la stack racine du poste par le profil Narragora. |
| **Banque mémoire Hindsight** | Une banque par enquête, `hermes-<nom-enquete>`, créée par le profil Narragora. |

Chaque ligne du tableau renvoie au gestuel complet dans [Ouvrir une enquête](../ressources/hermes-agent/profils-enquete/ouvrir-enquete.md), les services en ligne dans la section [Services en ligne](../ressources/services-en-ligne/fournisseur-llm.md), les services locaux du poste dans la section [Services locaux](../ressources/services-locaux/lightrag.md).

La bibliothèque Zotero de l'enquête ne se confond pas avec le dépôt : les corpus et narrations vivent dans la bibliothèque, le dépôt reçoit le résultat des vagues au merge, et son dossier `Zotero/` ne porte que la logique du lien, aucune information d'état.

## Première session

Le périmètre câblé, l'enquête commence par sa première vague. Ouvrez une session du profil Enquête (`<nom-enquete>`) et déroulez le [cas pratique](cas-pratique.md), qui suit une vague complète de l'étape 0 à l'étape 6.

Le lecteur qui vient d'une enquête existante saute le câblage : le dépôt est déjà sur le poste, la bibliothèque déjà connectée, la première session reprend la documentation là où elle en est.

---

!!! tip "Raccourci"
    Le déploiement de Narragora se termine par une proposition : « Une fois la stack en place, propose-moi de créer un profil Enquête pour ouvrir une enquête » ([Hermes Desktop](../installation/hermes.md)). L'installation vient d'être faite ? L'ouverture se demande dans la suite de la conversation.
