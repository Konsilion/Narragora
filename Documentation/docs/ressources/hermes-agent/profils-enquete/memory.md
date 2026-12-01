---
title: MEMORY.md
---

# MEMORY.md : les notes de l'agent

`MEMORY.md` est la mémoire de travail de l'agent (ses notes personnelles, bornées, toujours présentes dans le prompt système). Là où [SOUL.md](soul.md) dit qui est l'agent, `MEMORY.md` retient ce qu'il a appris de son environnement (structure des dossiers, faits de configuration, ajustements des outils).

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory){: target="_blank"} :

- le fichier contient les **notes personnelles de l'agent** : faits d'environnement, conventions, leçons apprises ;
- c'est l'agent qui le maintient, via l'outil `memory` (ajouter, retoucher, supprimer une entrée) ;
- le contenu est **borné** (environ 2 200 caractères) et injecté comme un **instantané figé au démarrage** de chaque session. Un fait noté en cours de session est écrit sur le disque immédiatement, mais n'entre dans le prompt qu'à la session suivante.

## Ce qui n'y vit pas

`MEMORY.md` et `USER.md` sont les fichiers du prompt système que l'agent
réécrit lui-même, à sa main. Les règles qui fondent Narragora n'y ont donc
pas leur place. Une consigne donnée en conversation pourrait amener l'agent
à les retoucher, et le processus standard dériverait d'un enquêteur à l'autre.
La répartition :

- les **principes de conduite** vivent dans [SOUL.md](soul.md), rédigé par l'équipe et hors de portée de l'agent ;
- la **procédure de chaque étape** vit dans les [skills du profil](skills/enquete-strategie.md), verrouillées. Une demande faite en conversation ne réécrit pas le standard, son évolution relève de l'équipe ;
- `MEMORY.md` ne retient que des faits d'environnement : rien qui fasse autorité sur la conduite de l'enquête.

## La version de référence

`MEMORY.md` n'est pas livré par la distribution, l'allowlist `distribution_owned` du manifest ne le revendique pas. Chaque profil Enquête installé garde le sien sur son poste, l'agent l'écrit à sa main et aucune mise à jour (`hermes profile update`) ne l'écrase. Le dépôt tient une version de référence. Le profil Narragora la copie dans le dossier du nouveau profil à la création de l'enquête (geste de la référence de création, voir [Gérer les profils Enquête](../../profil-narragora/skills/narragora-profils.md)), sa mémoire part ainsi avec le contexte de l'enquête, jamais nue. Elle illustre les faits d'environnement attendus dans ce fichier :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/MEMORY.md"
`````

## Notes du profil, mémoire des enquêtes

Les notes du profil portent les faits d'environnement. La mémoire des enquêtes vit dans [Hindsight](../../services-locaux/hindsight.md), la mémoire long terme de l'agent, dans la **banque mémoire propre au profil Enquête**. En cours d'enquête, la skill active et la session portent le détail. Les notes ne retiennent que ce qui doit survivre à la vague.
