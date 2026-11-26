---
title: Gérer le dépôt Git de l'enquête
---

# Gérer le dépôt Git de l'enquête

Skill du domaine Git du profil Enquête. Elle porte l'usage du dépôt Git de l'enquête, créé depuis le template du dépôt officiel de Narragora, seul dépôt sur lequel le profil agit.

<div class="step-tools" markdown>
<span class="tool-tag">Git</span>
</div>

## Ce que fait l'agent

1. **Avant toute demande, il actualise le contexte** : un `git pull` amène l'état distant du dépôt de l'enquête, pour travailler sur la version à jour du corpus, de l'ABox et de la documentation. Aucune action ne part d'un état périmé.
2. Il interagit **uniquement avec le dépôt Git de l'enquête**. Les autres dépôts, et d'abord le dépôt officiel de Narragora, ne relèvent pas du profil Enquête.
3. Il dépose sur le dépôt les **fichiers ABox** de l'enquête (l'ABox d'introspection `commits.ttl`, l'ABox peuplée `individus.ttl`). Le gestuel de mutualisation du corpus vit dans le `README.md` du dossier `LightRAG/` du dépôt.

## Le rôle de l'enquêteur

**Demander et valider les dépôts** : l'agent exécute les commandes Git et rend compte. L'enquêteur décide des moments de commit et de push, la procédure d'ouverture du dépôt vit dans [Ouvrir une enquête](../ouvrir-enquete.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Interroger le corpus de l'enquête](enquete-lightrag.md).
