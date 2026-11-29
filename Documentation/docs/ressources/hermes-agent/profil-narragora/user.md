---
title: USER.md
---

# USER.md : le profil du professionnel

`USER.md` dit à l'agent **qui il accompagne** (le profil de l'utilisateur, ses attentes, ses habitudes de travail). C'est le pendant de [SOUL.md](soul.md), l'un décrivant l'agent et l'autre le professionnel.

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory){: target="_blank"} :

- le fichier décrit l'**utilisateur** : rôle, préférences, style de communication, attentes ;
- c'est l'agent qui le remplit, via l'outil `memory`, quand le professionnel lui confie un fait durable (« retiens que... »). Les deux systèmes ne se nourrissent pas l'un de l'autre. Éditer `SOUL.md` ne remplit pas le profil, et le profil ne change pas la voix de l'agent ;
- comme `MEMORY.md`, il est borné (environ 1 375 caractères) et injecté figé au démarrage de chaque session.

## La version de référence

`USER.md` n'est pas livré par la distribution, l'allowlist `distribution_owned` du manifest ne le revendique pas. Chaque profil installé garde le sien sur son poste, l'agent le remplit à mesure et aucune mise à jour (`hermes profile update`) ne l'écrase. Le dépôt tient une version de référence, elle illustre le portrait attendu du professionnel :

`````text
--8<-- "docs/assets/hermes-agent/profil-narragora/USER.md"
`````

Le portrait s'étoffe ensuite de lui-même. À mesure que le professionnel travaille, l'agent y retient ce qui lui a été confié de durable.

Ces trois fichiers (identité, notes, portrait) configurent l'agent une fois pour toutes. La compétence opérationnelle, elle, vit dans les **skills** du profil, des documents de connaissance que l'agent charge à la demande quand le travail en cours l'appelle ([documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills){: target="_blank"}). Le profil Narragora embarque une skill par domaine de chantier. La première : [Gestion stack RAG](skills/narragora-lightrag.md).

Les skills du profil sont **verrouillées** (`hermes curator lock`). L'agent ne peut les créer, les modifier ni les supprimer dans aucun type de session. Les procédures ne se réécrivent pas en conversation, leur évolution appartient au professionnel.
