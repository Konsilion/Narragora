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

Le profil Narragora est **unique** sur le poste et couvre **toutes les enquêtes** (voir la [logique système](../../../dispositif/logique-systeme/logique-systeme.md#la-base-de-connaissance)). Son dossier de travail est `~/.narragora/`, fixé par la clé officielle `terminal.cwd`, et chaque enquête est un dépôt Git sous cette racine, créé depuis le template officiel des enquêtes et cloné dans `~/.narragora/<nom-enquete>/`. Le profil agit sur toutes les enquêtes du poste, il gère la stack Docker à l'installation. La première session d'une enquête, son initialisation, vit dans la skill [Initialiser l'enquête](skills/enquete-initialisation.md).

Le fichier réel vit dans le dépôt, importé avec le profil (voir [l'installation de Narragora](../../../installation/hermes.md#3-lancer-linstallation-de-narragora)), il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/SOUL.md"
`````

L'identité se lit avec les deux autres fichiers du profil : [MEMORY.md](memory.md), les notes de l'agent, et [USER.md](user.md), le profil de l'enquêteur.
