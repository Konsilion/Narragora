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

`MEMORY.md` est le seul fichier du prompt système que l'agent réécrit lui-même, à sa main. Les règles qui fondent Narragora n'y ont donc pas leur place. Une consigne donnée en conversation pourrait amener l'agent à les retoucher, et le processus standard dériverait d'un enquêteur à l'autre. La répartition :

- les **principes de conduite** vivent dans [SOUL.md](soul.md), rédigé par l'équipe et hors de portée de l'agent ;
- la **procédure de chaque étape** vit dans les [skills du profil](user.md), verrouillées. Une demande faite en conversation ne réécrit pas le standard, son évolution relève de l'équipe ;
- `MEMORY.md` ne retient que des faits d'environnement : rien qui fasse autorité sur la conduite de l'enquête.

## La version de Narragora

Le profil importé embarque des notes de départ :

```markdown
Zotero est le pivot de Narragora : un dossier par vague d'enquête, avec les
inscriptions, les contextes, les résultats (individus.ttl) et leur documentation.
§
Les cinq skills du profil couvrent les étapes 0 à 4 de la vague : elles sont
verrouillées, l'agent ne les modifie ni ne les remplace.
§
La mémoire long terme vit dans Hindsight, service auto-hébergé de Narragora :
l'agent y écrit librement.
```

## Notes du profil, mémoire des enquêtes

Les notes du profil portent les faits d'environnement. La mémoire des enquêtes vit dans [Hindsight](../../services-locaux/hindsight.md), la mémoire long terme de l'agent, dans la **banque mémoire propre au profil Enquête**. En cours d'enquête, la skill active et la session portent le détail. Les notes ne retiennent que ce qui doit survivre à la vague.
