---
title: Forge Git
---

# Forge Git : GitHub

**GitHub** est la forge des dépôts Git de Narragora (le rôle du service dans Narragora, voir [Outils & usages](../../installation/outils.md#forge-git)). La base de connaissance vit dans les dépôts qu'il héberge, le dépôt officiel du dispositif et les dépôts des enquêtes.

## 1. Créer le compte GitHub

1. Créez un compte sur [github.com/signup](https://github.com/signup) si nécessaire.
2. Demandez à l'équipe l'accès au **dépôt Git de votre enquête** (un administrateur de l'équipe vous l'accorde).

Aucune clé API n'est à brancher. L'agent travaille avec git directement, les droits d'écriture portés par votre compte suffisent.

## 2. Les dépôts de Narragora

| Dépôt | Rôle |
|---|---|
| [Konsilion/Narragora](https://github.com/Konsilion/Narragora) | Le dépôt officiel de Narragora, public en lecture, qui porte seul sa documentation (les droits d'écriture sont réservés à l'équipe de recherche) |
| [Konsilion/narragora-enquete](https://github.com/Konsilion/narragora-enquete) | Le template officiel des enquêtes, d'où chaque dépôt d'enquête est créé |
| Le dépôt de l'enquête | Créé depuis le template officiel des enquêtes, cloné dans `~/.narragora/enquetes/<nom-enquete>/`, il reçoit le résultat des vagues |

La gestion et la modération des droits se font entièrement côté GitHub, avec ses outils de gestion et de modération. Le protocole d'enquête y suit la grammaire Git, une saisie est un commit, une vague une branche (voir [la logique système](../../dispositif/logique-systeme/logique-systeme.md)).

## 3. Vérifier les droits d'écriture

À l'ouverture d'une enquête existante, le profil Enquête clone le dépôt puis vérifie vos droits d'écriture par un **test de push réel**, avant toute autre action (voir [Ouvrir une enquête](../hermes-agent/profils-enquete/ouvrir-enquete.md)). Si les droits manquent, il s'arrête et le dit.

??? note "Alternatives potentielles"

    D'autres forges (ex. GitLab, Forgejo, Gitea) pourraient héberger cette brique, une instance auto-hébergée gardant même les dépôts du projet sur le poste. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur GitHub, seule forge testée et intégrée.
