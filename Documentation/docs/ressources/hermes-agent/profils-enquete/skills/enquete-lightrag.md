---
title: Interroger le corpus de l'enquête
---

# Interroger le corpus de l'enquête

Skill du domaine connaissance du profil Enquête. Elle porte l'interrogation du corpus de l'enquête, indexé dans son instance LightRAG. Son périmètre précis se définit à l'usage de la première enquête.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/enquete-lightrag/SKILL.md"
```

Le rôle de l'enquêteur dans la skill : demander les interrogations. L'enquêteur formule ses questions sur le corpus, l'agent interroge l'instance et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Synchronisation RAG](synchronisation-rag.md).
