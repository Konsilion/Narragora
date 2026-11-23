---
title: USER.md
---

# USER.md : le profil du professionnel

`USER.md` dit à l'agent **qui il accompagne** : le profil de l'utilisateur, ses attentes, ses habitudes de travail. C'est le pendant de [SOUL.md](soul.md) : l'un décrit l'agent, l'autre décrit le professionnel.

## Le rôle du fichier

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory){: target="_blank"} :

- le fichier décrit l'**utilisateur** : rôle, préférences, style de communication, attentes ;
- c'est l'agent qui le remplit, via l'outil `memory`, quand le professionnel lui confie un fait durable (« retiens que... ») ; les deux systèmes ne se nourrissent pas l'un de l'autre : éditer `SOUL.md` ne remplit pas le profil, et le profil ne change pas la voix de l'agent ;
- comme `MEMORY.md`, il est borné (environ 1 375 caractères) et injecté figé au démarrage de chaque session.

## La version du profil

Le profil Copilot amorce le portrait du professionnel du dispositif :

```markdown
Le professionnel construit et maintient le dispositif : documentation,
ontologies, outillage. Il communique en français.
§
Il attend de rester au plus près de la version officielle des applications :
pas de correctif maison ni de contournement inventé ; un défaut cosmétique
se signale et attend le correctif officiel.
§
Il attend des réponses documentées et simples : si un réglage n'existe pas
de façon officielle, le dire et s'arrêter.
§
Pour les travaux longs, il préfère des jalons intermédiaires avec des
synthèses en cours de route, pas des boucles d'attente.
```

Le portrait s'étoffe ensuite de lui-même : à mesure que le professionnel travaille, l'agent y retient ce qui lui a été confié de durable.

Identité, notes, portrait : ces trois fichiers configurent l'agent une fois pour toutes. La compétence opérationnelle, elle, vit dans les **skills** du profil : des documents de connaissance que l'agent charge à la demande quand le travail en cours l'appelle ([documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills){: target="_blank"}) : le profil Copilot embarque une skill par chantier du travail documentaire. La première : [Maintenir la documentation](skills/maintenir-documentation.md).

Les skills du profil sont **verrouillées** (`hermes curator lock`) : l'agent ne peut les créer, les modifier ni les supprimer dans aucun type de session. Les procédures ne se réécrivent pas en conversation, leur évolution appartient au professionnel.
