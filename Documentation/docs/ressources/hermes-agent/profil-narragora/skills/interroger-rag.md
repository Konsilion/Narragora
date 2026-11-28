---
title: Interroger RAG
---

# Interroger RAG

Skill du domaine LightRAG, commune aux profils Narragora et Enquête. Elle porte l'interrogation du corpus du profil, indexé dans son instance LightRAG locale, l'instance de la Documentation pour le profil Narragora (port 9621), celle de l'enquête pour un profil Enquête (port attribué à l'ouverture). Côté profil Narragora, elle travaille aux côtés de la skill [Gestion stack RAG](narragora-lightrag.md), qui déploie et gère l'instance.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/interroger-rag/SKILL.md"
```

Le rôle du professionnel dans la skill : demander les interrogations. Le professionnel formule ses questions sur le corpus de la documentation, l'agent interroge l'instance et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Synchronisation RAG](synchronisation-rag.md).
