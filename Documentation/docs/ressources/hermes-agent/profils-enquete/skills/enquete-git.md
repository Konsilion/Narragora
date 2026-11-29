---
title: Gérer le dépôt Git de l'enquête
---

# Gérer le dépôt Git de l'enquête

Skill du domaine Git du profil Enquête. Elle porte l'usage du dépôt Git de l'enquête, créé depuis le template officiel des enquêtes, seul dépôt sur lequel le profil agit.

<div class="step-tools" markdown>
<span class="tool-tag">Git</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/enquete-git/SKILL.md"
`````

Le rôle de l'enquêteur dans la skill : demander et valider les dépôts. L'agent exécute les commandes Git et rend compte, l'enquêteur décide des moments de commit et de push, la création du dépôt à l'initialisation de l'enquête vit dans la skill [Initialiser l'enquête](enquete-initialisation.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Interroger RAG](../../skills-mutualisees/interroger-rag.md).
