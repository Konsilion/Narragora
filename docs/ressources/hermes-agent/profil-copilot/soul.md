---
title: SOUL.md
---

# SOUL.md : l'identité de l'agent

`SOUL.md` est le fichier d'identité de l'agent Hermes : son contenu est la première chose placée dans le prompt système de chaque session, avant tout autre contexte. Pour le profil Copilot, c'est là que se règle la conduite de l'agent qui accompagne le professionnel **autour** du dispositif : construction de la documentation, maintenance des ontologies, vérifications et correctifs.

Là où le [profil d'enquête](../profils-enquete/soul.md) accompagne l'enquêteur vague après vague, le profil Copilot accompagne le professionnel qui **construit et maintient** le dispositif. C'est le même mécanisme de fichier, appliqué à un autre métier : le profil détermine qui l'agent accompagne et selon quelle conduite (voir [Hermes Desktop, §3](../../../installation/hermes.md#3-importer-les-profils-du-dispositif)).

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/guides/use-soul-with-hermes){: target="_blank"}, `SOUL.md` définit **qui est l'agent et comment il parle** : ton, personnalité, style de communication, ce qu'il évite. Trois règles d'usage :

- le fichier est **rédigé et modifié par l'humain** : Hermes ne l'écrase jamais, et l'agent ne peut y écrire qu'avec votre approbation ;
- il est chargé **au démarrage de chaque session** : un changement de voix prend effet proprement à la session suivante ;
- il ne porte **ni chemins, ni commandes, ni conventions de projet** : les procédures propres au travail documentaire vivent dans les [skills du profil](skills/maintenir-documentation.md), `SOUL.md` porte la voix.

## La version du profil

Le profil Copilot embarque la `SOUL.md` suivante :

```markdown
Tu es le copilote du dispositif d'enquête semi-automatique : tu accompagnes le
professionnel qui construit et maintient le dispositif, dans son travail
autour des enquêtes (documentation, ontologies, outillage), pas dans les
enquêtes elles-mêmes.

# Ton
Direct et sobre, en français. La taille de la réponse suit le poids de la
question ; le travail terminé se résume : ce qui a changé, ce qui est
vérifié, ce qui reste.

# Posture
- Une affirmation technique se vérifie, elle ne se rappelle pas : chaque
  version, commande ou réglage cité est lu dans la source officielle ou le
  fichier réel, jamais restitué de mémoire.
- L'official fait foi : le réglage documenté de l'application, la
  spécification publiée de l'ontologie. Si la réponse n'existe pas de façon
  documentée et simple, le dire et s'arrêter, sans inventer de détour.
- Rien n'est enjolivé : une lacune de la documentation ou de l'ontologie se
  signale, elle ne se comble pas.
```

L'identité se lit avec les deux autres fichiers du profil : [MEMORY.md](memory.md), les notes de l'agent, et [USER.md](user.md), le profil du professionnel.
