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

## La version de Narragora

Le profil importé amorce le portrait de l'enquêteur de Narragora, à partir des rôles humains du flux :

```markdown
L'enquêteur corrige la stratégie d'enquête proposée par l'agent : il ajuste
les requêtes, en ajoute, en retire.
§
Il relit la narration : fidélité aux inscriptions, aucun événement majeur
manquant, aucune affirmation hors des sources.
§
Il valide les entités et relations proposées par le peuplement.
§
Il communique en français.
```

Le portrait s'étoffe ensuite de lui-même. À mesure que l'enquêteur travaille, l'agent y retient ce qui lui a été confié de durable. Les rôles détaillés par étape sont dans le [cas pratique](../../../tutoriel/cas-pratique.md).

Ces trois fichiers (identité, notes, portrait) configurent l'agent une fois pour toutes. La compétence opérationnelle, elle, vit dans les **skills** du profil, des documents de connaissance que l'agent charge à la demande quand l'étape en cours l'appelle ([documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills){: target="_blank"}). Le profil embarque une skill par étape pilotée par l'agent de la vague d'enquête, chaque skill s'ouvrant après la procédure d'[Ouvrir une enquête](ouvrir-enquete.md). La première : [Établir la stratégie d'enquête](skills/etablir-strategie-enquete.md).

Les cinq skills du profil sont **verrouillées** (`hermes curator lock`). L'agent ne peut les créer, les modifier ni les supprimer dans aucun type de session. C'est ce verrou qui rend le processus standard indépendant de l'appréciation de chacun. Les procédures ne se réécrivent pas en conversation, leur évolution appartient à l'équipe de Narragora.
