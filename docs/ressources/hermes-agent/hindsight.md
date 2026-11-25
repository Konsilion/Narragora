---
title: Hindsight
---

# Hindsight : la mémoire long terme

Les trois fichiers de chaque profil ([SOUL.md](profils-enquete/soul.md), [MEMORY.md](profils-enquete/memory.md), [USER.md](profils-enquete/user.md) pour le profil d'enquête et la même triade pour le [profil Copilot](profil-copilot/soul.md)) configurent l'agent une fois pour toutes, et les [skills](profils-enquete/skills/etablir-strategie-enquete.md) portent ses étapes de travail. Hindsight est d'un autre ordre. C'est la **mémoire long terme** de l'agent, qui traverse les étapes et les sessions. Chaque profil, Copilot comme Enquête, y dispose de sa **banque mémoire propre**.

## Le rôle

Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers){: target="_blank"}, Hindsight est le fournisseur de mémoire long terme de l'agent, un graphe de connaissances avec résolution d'entités et recherche multicritère. Il agit à chaque tour de conversation :

- **avant le tour**, il rappelle automatiquement les souvenirs pertinents et les injecte dans le contexte. L'agent retrouve ce qui a été dit dans les sessions passées sans qu'on le répète.
- **après le tour**, il retient la conversation en arrière-plan (faits, entités, relations). Ce qui vient d'être dit devient cherchable dès le tour suivant.

L'agent dispose en outre de trois outils de mémoire :

| Outil | Rôle |
|---|---|
| **`hindsight_retain`** | Retenir un fait, avec extraction des entités |
| **`hindsight_recall`** | Chercher dans les souvenirs (sémantique, mots-clés, graphe d'entités) |
| **`hindsight_reflect`** | Synthétiser un raisonnement à travers les souvenirs |

## La banque mémoire

Chaque profil a sa **banque mémoire propre**, dans le serveur Hindsight du poste : une pour le profil Enquête, une pour le profil Copilot et, pour les dispositifs qui ouvrent plusieurs profils d'enquête en parallèle, une par profil d'enquête. Les souvenirs d'un profil n'entament pas ceux de l'autre. Le profil Enquête y conserve les faits et arbitrages de ses enquêtes, le profil Copilot ceux des chantiers autour de Narragora (documentation, ontologies). Chaque banque est l'un des services auto-hébergés de Narragora (voir la [logique système](../../dispositif/logique-systeme/logique-systeme.md)). Elle reste sur le poste. Seules les phases de consolidation de la mémoire passent par le fournisseur LLM de Narragora. L'agent y écrit librement, sans solliciter l'humain à chaque entrée. C'est une convention permanente de Narragora.

## Ce que la mémoire change pour l'enquête

Là où `MEMORY.md` porte les règles stables du profil, toujours dans le contexte, Hindsight conserve les faits des enquêtes et actualise le contexte de l'agent entre les sessions : stratégies validées, arbitrages, événements retenus d'une vague. Le pivot de la vague y contribue. Zotero alimente Hindsight pour l'actualisation du contexte de l'agent (voir la [logique système](../../dispositif/logique-systeme/logique-systeme.md)).

La mémoire entre sessions est portée par l'agent seul, des deux côtés de la boucle. Il retient ce qui doit survivre à la vague et le retrouve à la suivante. Le tableau récapitulatif du [cas pratique](../../tutoriel/cas-pratique.md) en porte la ligne « Mémoire entre sessions ».

La place de la mémoire dans l'architecture complète de Narragora : la [logique système](../../dispositif/logique-systeme/logique-systeme.md).
