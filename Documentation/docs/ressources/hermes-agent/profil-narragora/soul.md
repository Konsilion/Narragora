---
title: SOUL.md
---

# SOUL.md : l'identité de l'agent

`SOUL.md` est le fichier d'identité de l'agent Hermes (son contenu est la première chose placée dans le prompt système de chaque session, avant tout autre contexte). Pour le profil Narragora, c'est là que se règle la conduite de l'agent qui accompagne le professionnel **autour** de Narragora (documentation, ontologies, outillage), dans la construction et la maintenance du dispositif.

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/guides/use-soul-with-hermes){: target="_blank"}, le fichier est rédigé et modifié par l'humain, chargé au démarrage de chaque session, et ne porte ni chemins ni conventions de projet, la voix seule.

## La version du profil

Le fichier réel vit dans le dépôt, il est la source unique de cette page :

`````text
--8<-- "docs/assets/hermes-agent/profil-narragora/SOUL.md"
`````

L'identité se lit avec les deux autres fichiers du profil : [MEMORY.md](memory.md), les notes de l'agent, et [USER.md](user.md), le profil du professionnel.
