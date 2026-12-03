# Hindsight : la mémoire long terme

Hindsight est la **mémoire long terme** de l'agent dans Narragora. La mémoire traverse les étapes de l'enquête et les sessions, et chaque profil y dispose de sa **banque mémoire propre**. Le déploiement et le paramétrage de la stack vivent sur [La stack Narragora](docker-compose/narragora.md), le gestuel de gestion du service dans [Hindsight](../hermes-agent/profil-narragora/skills/stack-docker/hindsight.md) de la section Stack docker.

## Présentation

Les trois fichiers du profil ([SOUL.md](../hermes-agent/profil-narragora/soul.md), [MEMORY.md](../hermes-agent/profil-narragora/memory.md), [USER.md](../hermes-agent/profil-narragora/user.md)) configurent l'agent une fois pour toutes, et les [skills](../hermes-agent/profil-narragora/skills/enquete-strategie.md) portent ses domaines de travail. Hindsight est d'un autre ordre. Selon la [documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers){: target="_blank"}, c'est un graphe de connaissances avec résolution d'entités et recherche multicritère, et le service agit à chaque tour de conversation :

- **avant le tour**, il rappelle automatiquement les souvenirs pertinents et les injecte dans le contexte. L'agent retrouve ce qui a été dit dans les sessions passées sans qu'on le répète.
- **après le tour**, il retient la conversation en arrière-plan (faits, entités, relations). Ce qui vient d'être dit devient cherchable dès le tour suivant.

L'agent dispose en outre de trois outils de mémoire :

| Outil | Rôle |
|---|---|
| **`hindsight_retain`** | Retenir un fait, avec extraction des entités |
| **`hindsight_recall`** | Chercher dans les souvenirs (sémantique, mots-clés, graphe d'entités) |
| **`hindsight_reflect`** | Synthétiser un raisonnement à travers les souvenirs |

**Une banque mémoire par profil.** Chaque profil a sa banque mémoire propre dans le serveur Hindsight du poste, et pour les postes qui mènent plusieurs enquêtes en parallèle, une par enquête. Les souvenirs d'un profil n'entament pas ceux de l'autre. Le profil y conserve les faits et arbitrages de ses enquêtes. Chaque banque est l'un des services auto-hébergés de Narragora (voir la [logique système](../../dispositif/logique-systeme/logique-systeme.md)). Elle reste sur le poste, elle n'entre pas dans la catégorie « Bases de connaissance/ » de la doctrine, qui rassemble la connaissance des dépôts. Seules les phases de consolidation de la mémoire passent par le [fournisseur LLM](../services-en-ligne/fournisseur-llm.md) de Narragora, réglé par `narragora-config.yaml`. L'agent y écrit librement, sans solliciter l'humain à chaque entrée. C'est une convention permanente de Narragora.

Là où `MEMORY.md` porte les règles stables du profil, toujours dans le contexte, Hindsight conserve les faits des enquêtes et actualise le contexte de l'agent entre les sessions (stratégies validées, arbitrages, événements retenus d'une vague). Le pivot de la vague y contribue. L'agent écrit lui-même dans Hindsight ce qui doit être retenu de la vague, les sources vivant dans Zotero. La mémoire entre sessions est portée par l'agent seul, des deux côtés de la boucle. Il retient ce qui doit survivre à la vague et le retrouve à la suivante. Le tableau récapitulatif de [Mener la vague d'enquête](../../tutoriel/mener-vague-enquete.md) en porte la ligne « Mémoire entre sessions ». La conduite de la mémoire vit dans la skill [Utiliser Hindsight](../hermes-agent/profil-narragora/skills/utiliser-hindsight.md).

## Installation & vérification

Rien à installer à la main. Hindsight tourne en Docker, sur le poste, dans la [stack Narragora](docker-compose/narragora.md) déployée à l'installation. Hermes pointe sur ce serveur local (mode `local_external`). La mémoire fonctionne sans autre réglage de votre part. Le gestuel complet de vérification vit sur [La stack Narragora](docker-compose/narragora.md#5-verifier-la-stack), la probe propre au service (8888 par défaut, si le poste a déjà un Hindsight le déploiement retient le premier port libre suivant, voir [La stack Narragora](docker-compose/narragora.md)) :

```bash
curl -s http://localhost:8888/health
```

**La banque du profil naît avec le profil.** Une banque mémoire par profil, donc la banque se crée au moment où le profil se met en place, jamais après coup. À l'installation du profil, l'agent crée la banque `hermes-<nom-enquete>` par l'API du service (l'appel crée la banque si elle manque, la met à jour sinon, et la probe `curl -s http://localhost:8888/v1/default/banks` la liste). À la création d'une enquête suivante, le profil en place crée de la même façon celle de la nouvelle enquête, `hermes-<nom-enquete>`, et branche le nouveau profil dessus (voir [Gérer les profils](../../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md)).

## Alternatives potentielles

D'autres fournisseurs de mémoire long terme (ex. Mem0, Zep) pourraient équiper l'agent. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Hindsight, seul service testé et intégré.
