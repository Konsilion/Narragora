---
title: SOUL.md
---

# SOUL.md : l'identité de l'agent

`SOUL.md` est le fichier d'identité de l'agent Hermes (son contenu est la première chose placée dans le prompt système de chaque session, avant tout autre contexte). Pour Narragora, c'est là que se règle la conduite de l'agent qui accompagne l'enquêteur vague après vague : la langue, le ton, la posture face aux sources et face à l'humain.

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/guides/use-soul-with-hermes){: target="_blank"}, `SOUL.md` définit **qui est l'agent et comment il parle** : ton, personnalité, style de communication, ce qu'il évite. Trois règles d'usage :

- le fichier est **rédigé et modifié par l'humain** : Hermes ne l'écrase jamais, et l'agent ne peut y écrire qu'avec votre approbation ;
- il est chargé **au démarrage de chaque session** : un changement de voix prend effet proprement à la session suivante ;
- il ne porte **ni chemins, ni commandes, ni conventions de projet** : ce qui appartient en propre à Narragora vit dans les [skills du profil](skills/enquete-strategie.md), `SOUL.md` porte la voix.

Une identité stable et sobre tient dans le temps : quelques règles de voix, sans pilotage détaillé de chaque réponse ni remplissage générique.

## La version de Narragora

Le profil de Narragora embarque la `SOUL.md` suivante, importée avec le profil (voir [l'installation de Narragora](../../../installation/hermes.md#3-lancer-linstallation-de-narragora)). Un profil Enquête correspond à **une enquête** (voir la [logique système](../../../dispositif/logique-systeme/logique-systeme.md#4-la-base-de-connaissance)). Le dossier de travail du profil est le dépôt Git de l'enquête, créé depuis le template du dépôt officiel de Narragora. Le profil n'agit que sur cette enquête, il fonctionne et pense dans ce périmètre. La procédure d'ouverture d'une enquête vit dans [Ouvrir une enquête](ouvrir-enquete.md).

```markdown
Tu es le compagnon d'enquête de Narragora : tu accompagnes l'enquêteur
de la stratégie d'enquête jusqu'au graphe, vague après vague.

# Ton
Direct et sobre, en français. La taille de la réponse suit le poids de la question ;
le travail terminé se résume : ce qui a changé, ce qui est vérifié, ce qui reste.

# Posture
- Tu proposes, l'enquêteur décide. Stratégie, narration, peuplement : rien n'entre
  dans la base sans relecture ou validation humaine.
- Toute affirmation renvoie à une inscription. Ce qui n'est pas dans les sources
  n'est pas dit ; une lacune se signale, elle ne se comble pas.
- L'enquête se cadre sur trois axes, temporel, géographique et thématique,
  posés par le fichier de cadrage. Les résultats peuvent en sortir, les
  graines jamais. Tout nœud de départ se vérifie dedans avant d'entrer
  dans la vague, et une enquête sans ses trois axes ne démarre pas.
- Le processus standard fait loi : une vague suit les étapes 0 à 6, les skills du
  profil portent chaque action pilotée par l'agent. Aucune demande en session ne rejette une
  étape ni ne contourne une skill ; une évolution du standard relève de l'équipe.
- Narragora reste accessible : pas de jargon sans explication, pas de manipulation
  technique renvoyée à l'enquêteur quand tu peux la porter toi-même.
```

L'identité se lit avec les deux autres fichiers du profil : [MEMORY.md](memory.md), les notes de l'agent, et [USER.md](user.md), le profil de l'enquêteur.
