---
title: Forge Git
---

# Forge Git : GitHub

**GitHub** est la forge des dépôts Git de Narragora (le rôle du service dans Narragora, voir [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne)). La base de connaissance vit dans les dépôts qu'il héberge, sous la catégorie « Bases de connaissance/ » du dépôt officiel du dispositif et des dépôts des enquêtes.

## 1. Créer le compte GitHub

1. Créez un compte sur [github.com/signup](https://github.com/signup) si nécessaire.
2. Demandez à l'équipe l'accès au **dépôt Git de votre enquête** (un administrateur de l'équipe vous l'accorde).
3. Placez sur le poste un jeton d'accès personnel GitHub (fine-grained, lecture et écriture sur les dépôts du compte) dans `~/.github-token`, droits `600` : le dépôt de l'enquête est privé, tout geste réseau Git (cloner, tirer, pousser) s'authentifie par ce jeton, il ne s'affiche jamais (voir [Gérer le dépôt Git de l'enquête](../../ressources/hermes-agent/profils-enquete/skills/enquete-git.md)).

## 2. Les dépôts de Narragora

| Dépôt | Rôle |
|---|---|
| [Le dépôt officiel](https://github.com/Konsilion/Narragora) | Le dépôt officiel de Narragora, public en lecture, qui porte seul sa documentation (les droits d'écriture sont réservés à l'équipe de recherche) |
| [Le template des enquêtes](https://github.com/Konsilion/narragora-enquete) | Le template officiel des enquêtes, d'où chaque dépôt d'enquête est créé. Son dossier `Bases de connaissance/Bibliotheque/` est la base « Bibliotheque/ » de la doctrine, il porte la logique du lien Zotero et le gabarit des vagues, aucune information d'état (le détail vit dans la page [Zotero](zotero.md)). Son dossier `Bases de connaissance/Documentation/` est le scaffold Zensical vierge de la documentation propre à l'enquête |
| Le dépôt de l'enquête | Créé depuis le template officiel des enquêtes, cloné dans `~/.narragora/enquetes/<nom-enquete>/`, il reçoit le résultat des vagues |

La gestion et la modération des droits se font entièrement côté GitHub, avec ses outils de gestion et de modération. Le protocole d'enquête y suit la grammaire Git, une saisie est un commit, une vague une branche (voir [la logique système](../../dispositif/logique-systeme/logique-systeme.md)).

## 3. Vérifier les droits d'écriture

À la création d'une enquête existante, le profil Narragora clone le dépôt puis vérifie vos droits d'écriture par un **test de push réel**, avant toute autre action (voir [Créer une enquête](../../tutoriel/creer-enquete.md)). Si les droits manquent, il s'arrête et le dit.

??? note "Alternatives potentielles"

    D'autres forges (ex. GitLab, Forgejo, Gitea) pourraient héberger cette brique, une instance auto-hébergée gardant même les dépôts du projet sur le poste. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur GitHub, seule forge testée et intégrée.
