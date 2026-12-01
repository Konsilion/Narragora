---
title: Synchronisation RAG
---

# Synchronisation RAG

Skill du domaine LightRAG, mutualisée entre les profils Narragora et Enquête. Elle porte la synchronisation entre le dossier « RAG » de la bibliothèque Zotero de groupe et le corpus de l'instance LightRAG du profil qui l'appelle, un acte à la demande, jamais automatique. Elle est appelée par la skill [Interroger RAG](interroger-rag.md), qui conduit l'interrogation.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

La skill vit en deux exemplaires dans le dépôt, un par dossier de profil. L'exemplaire du profil Enquête porte des ajouts propres à l'instance d'enquête, l'arbre du profil Narragora en est le cœur commun. La page importe l'exemplaire du profil Enquête, le fichier réel est la source unique :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/synchronisation-rag/SKILL.md"
`````

Le rôle du professionnel ou de l'enquêteur dans la skill : demander les synchronisations et décider des moments de commit et de push. Le miroir relit l'état réel de Zotero et de l'instance, rejoue les écarts, l'agent rend compte de chaque action jouée. Le détail du service vit dans [LightRAG](../../services-locaux/lightrag.md).

Les pages des profils qui déploient cette skill : [SOUL.md du profil Enquête](../profils-enquete/soul.md) et [SOUL.md du profil Narragora](../profil-narragora/soul.md). La skill mutualisée suivante : [Utiliser Hindsight](utiliser-hindsight.md).
