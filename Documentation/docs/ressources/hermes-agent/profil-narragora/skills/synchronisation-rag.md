---
title: Synchronisation RAG
---

# Synchronisation RAG

Skill du domaine LightRAG du profil Narragora. Elle porte la synchronisation entre le dossier « RAG » de la bibliothèque Zotero de groupe et le corpus de l'instance LightRAG de la Documentation (port 9621), un acte à la demande, jamais automatique. Elle est appelée par la skill [Déployer les services et le corpus](narragora-lightrag.md), qui conduit le pilotage du corpus.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/synchronisation-rag/SKILL.md"
```

Le rôle du professionnel dans la skill : demander les synchronisations et décider des moments de commit et de push. Le miroir relit l'état réel de Zotero et de l'instance, rejoue les écarts, l'agent rend compte de chaque action jouée. Le gestuel de mutualisation (pull, reconstruction des vecteurs, import, commit, push) vit dans le `README.md` du dossier `RAG/` du dépôt officiel.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Gérer le dépôt Git de Narragora](narragora-git.md).
