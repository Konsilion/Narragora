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

`MEMORY.md` est le seul fichier du prompt système que l'agent réécrit lui-même, à sa main. Les règles qui fondent Narragora n'y ont donc pas leur place. Une consigne donnée en conversation pourrait amener l'agent à les retoucher, et la maintenance dériverait d'une session à l'autre. La répartition :

- les **principes de conduite** vivent dans [SOUL.md](soul.md), rédigé par l'humain et hors de portée de l'agent ;
- la **procédure de chaque travail** vit dans les [skills du profil](user.md), verrouillées. Une demande faite en conversation ne réécrit pas le standard ;
- `MEMORY.md` ne retient que des faits d'environnement : rien qui fasse autorité sur la conduite du travail.

## La version du profil

Le profil Copilot embarque des notes de départ :

```markdown
La documentation de Narragora se construit avec Zensical : un build propre
et complet fait foi après chaque changement, l'état servi se vérifie sur le
site construit.
§
Une information vit à un seul endroit : chaque fait documenté a sa page
propre, tout autre mention est un lien vers elle.
§
La mémoire long terme vit dans Hindsight, service auto-hébergé du
dispositif : l'agent y écrit librement.
```

## Notes du profil, mémoire des travaux

Les notes du profil portent les faits d'environnement. La mémoire des travaux vit dans [Hindsight](../../services-locaux/hindsight.md), la mémoire long terme de l'agent, dans la **banque mémoire propre au profil Copilot**. En cours de session, la skill active porte le détail. Les notes ne retiennent que ce qui doit survivre au chantier.
