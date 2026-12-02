---
title: Synchronisation RAG
---

# Synchronisation RAG

Skill du domaine LightRAG, portée par le profil commun. Elle porte la synchronisation entre le dossier « RAG » de la bibliothèque Zotero de groupe et le corpus de l'instance LightRAG du profil qui l'appelle, un acte à la demande, jamais automatique. Elle est appelée par la skill [Interroger RAG](interroger-rag.md), qui conduit l'interrogation.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans la distribution du profil commun, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/synchronisation-rag/SKILL.md"
`````

Le rôle du professionnel ou de l'enquêteur dans la skill : demander les synchronisations et décider des moments de commit et de push. Le miroir relit l'état réel de Zotero et de l'instance, rejoue les écarts, l'agent rend compte de chaque action jouée. Le détail du service vit dans [LightRAG](../../services-locaux/lightrag.md).

La page du profil qui déploie cette skill : [SOUL.md du profil narragora](../profil-narragora/soul.md). La skill mutualisée suivante : [Utiliser Hindsight](utiliser-hindsight.md).
