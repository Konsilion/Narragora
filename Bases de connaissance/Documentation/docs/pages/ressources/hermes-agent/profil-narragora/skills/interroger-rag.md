---
title: Interroger RAG
---

# Interroger RAG

Skill du domaine LightRAG, portée par le profil Narragora. Elle porte l'interrogation du corpus de l'enquête que le profil conduit, indexé dans son instance LightRAG locale : l'instance de la Documentation pour le corpus documentaire, celle de l'enquête pour le corpus de l'enquête.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans la distribution du profil Narragora, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/interroger-rag/SKILL.md"
`````

Le rôle du professionnel ou de l'enquêteur dans la skill : formuler les questions sur le corpus. L'agent interroge l'instance LightRAG et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md).

La page du profil qui déploie cette skill : [SOUL.md du profil Narragora](../soul.md). La skill suivante : [Synchronisation RAG](synchronisation-rag.md).
