---
title: Interroger le corpus de la documentation
---

# Interroger le corpus de la documentation

Skill du domaine LightRAG du profil Narragora. Elle porte l'interrogation du corpus de la documentation, indexé dans l'instance LightRAG de la Documentation (port 9621). Elle travaille aux côtés de la skill [Déployer les services et le corpus](narragora-lightrag.md), qui déploie l'instance, la synchronisation du corpus est portée par [Synchronisation RAG](synchronisation-rag.md).

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/narragora-interroger-corpus/SKILL.md"
```

Le rôle du professionnel dans la skill : demander les interrogations. Le professionnel formule ses questions sur le corpus de la documentation, l'agent interroge l'instance et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Synchronisation RAG](synchronisation-rag.md).
