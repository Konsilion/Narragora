---
title: Synchronisation RAG
---

# Synchronisation RAG

Skill du domaine LightRAG du profil Enquête. Elle porte la synchronisation entre le dossier « RAG » de la bibliothèque Zotero de l'enquête et le corpus de son instance LightRAG, un acte à la demande, jamais automatique. Elle est appelée par la skill [Interroger le corpus de l'enquête](enquete-lightrag.md), qui conduit l'interrogation.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/synchronisation-rag/SKILL.md"
```

Le rôle de l'enquêteur dans la skill : demander les synchronisations et décider des moments de commit et de push. Le miroir relit l'état réel de Zotero et de l'instance, rejoue les écarts, l'agent rend compte de chaque action jouée. Le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Exploiter Hindsight](enquete-hindsight.md).
