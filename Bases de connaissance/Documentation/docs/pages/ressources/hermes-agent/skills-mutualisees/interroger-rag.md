---
title: Interroger RAG
---

# Interroger RAG

Skill du domaine LightRAG, portée par le profil commun. Elle porte l'interrogation du corpus du profil qui l'appelle, indexé dans son instance LightRAG locale, l'instance de la Documentation pour le profil narragora du mainteneur, celle de l'enquête pour un profil installé au nom d'une enquête.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans la distribution du profil commun, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/interroger-rag/SKILL.md"
`````

Le rôle du professionnel ou de l'enquêteur dans la skill : formuler les questions sur le corpus. L'agent interroge l'instance LightRAG et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../services-locaux/lightrag.md).

La page du profil qui déploie cette skill : [SOUL.md du profil narragora](../profil-narragora/soul.md). La skill mutualisée suivante : [Synchronisation RAG](synchronisation-rag.md).
