---
title: USER.md
---

# USER.md : le profil de l'enquêteur

`USER.md` dit à l'agent **qui il accompagne** (le profil de l'utilisateur, ses attentes, ses habitudes de travail). C'est le pendant de [SOUL.md](soul.md), l'un décrivant l'agent et l'autre l'enquêteur.

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory){: target="_blank"} :

- le fichier décrit l'**utilisateur** : rôle, préférences, style de communication, attentes ;
- c'est l'agent qui le remplit, via l'outil `memory`, quand l'enquêteur lui confie un fait durable (« retiens que... »). Les deux systèmes ne se nourrissent pas l'un de l'autre. Éditer `SOUL.md` ne remplit pas le profil, et le profil ne change pas la voix de l'agent ;
- comme `MEMORY.md`, il est borné (environ 1 375 caractères) et injecté figé au démarrage de chaque session.

## La version de référence

`USER.md` n'est pas livré par la distribution, l'allowlist `distribution_owned` du manifest ne le revendique pas. Chaque profil Enquête installé garde le sien sur son poste, l'agent le remplit à mesure et aucune mise à jour (`hermes profile update`) ne l'écrase. Le dépôt tient une version de référence, elle illustre le portrait attendu de l'enquêteur :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/USER.md"
`````

Le portrait s'étoffe ensuite de lui-même. À mesure que l'enquêteur travaille, l'agent y retient ce qui lui a été confié de durable. Les rôles détaillés par étape sont dans [Mener la vague d'enquête](../../../tutoriel/mener-vague-enquete.md).

Ces trois fichiers (identité, notes, portrait) configurent l'agent une fois pour toutes. La compétence opérationnelle, elle, vit dans les **skills** du profil, des documents de connaissance que l'agent charge à la demande quand l'étape en cours l'appelle ([documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills){: target="_blank"}). Le profil embarque une skill par domaine de travail — les domaines de la vague d'enquête et le domaine maintenance —, chaque skill s'ouvrant après l'initialisation de l'enquête (skill [Initialiser l'enquête](skills/enquete-initialisation.md)). La première : [Établir la stratégie d'enquête](skills/enquete-strategie.md).

Les skills du profil sont **verrouillées** (`hermes curator lock`). L'agent ne peut les créer, les modifier ni les supprimer dans aucun type de session. C'est ce verrou qui rend le processus standard indépendant de l'appréciation de chacun. Les procédures ne se réécrivent pas en conversation, leur évolution appartient à l'équipe de Narragora.
