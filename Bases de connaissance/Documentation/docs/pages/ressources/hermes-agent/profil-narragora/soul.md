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

Un profil Enquête correspond à **une enquête** (voir la [logique système](../../../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)). Le dossier de travail du profil est le dépôt Git de l'enquête, créé depuis le template officiel des enquêtes, cloné dans `~/.narragora/enquetes/<nom-enquete>/` et fixé par la clé officielle `terminal.cwd`. Le profil n'agit que sur cette enquête, il fonctionne et pense dans ce périmètre, il gère la stack Docker du poste à l'initialisation. La première session, l'initialisation de l'enquête, vit dans la skill [Initialiser l'enquête](skills/enquete-initialisation.md).

Le fichier réel vit dans le dépôt, importé avec le profil (voir [l'installation de Narragora](../../../installation/hermes.md#3-lancer-linstallation-de-narragora)), il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/SOUL.md"
`````

L'identité se lit avec les deux autres fichiers du profil : [MEMORY.md](memory.md), les notes de l'agent, et [USER.md](user.md), le profil de l'enquêteur.
