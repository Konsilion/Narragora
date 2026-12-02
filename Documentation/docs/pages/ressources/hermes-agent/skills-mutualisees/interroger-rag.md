---
title: Interroger RAG
---

# Interroger RAG

Skill du domaine LightRAG, mutualisée entre les profils Narragora et Enquête. Elle porte l'interrogation du corpus du profil qui l'appelle, indexé dans son instance LightRAG locale, l'instance de la Documentation pour le profil Narragora, celle de l'enquête pour un profil Enquête.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

La skill vit en deux exemplaires identiques dans le dépôt, un par dossier de profil. La page importe l'exemplaire du profil Enquête, le fichier réel est la source unique :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/interroger-rag/SKILL.md"
`````

Le rôle du professionnel ou de l'enquêteur dans la skill : formuler les questions sur le corpus. L'agent interroge l'instance LightRAG et restitue les résultats sourcés. Le détail du service vit dans [LightRAG](../../services-locaux/lightrag.md).

Les pages des profils qui déploient cette skill : [SOUL.md du profil Enquête](../profils-enquete/soul.md) et [SOUL.md du profil Narragora](../profil-narragora/soul.md). La skill mutualisée suivante : [Synchronisation RAG](synchronisation-rag.md).
