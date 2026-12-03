---
title: Qdrant
---

# Qdrant

Qdrant est l'index vectoriel des instances LightRAG du poste, un conteneur mutualisé de la stack, joint par les instances par le réseau `narragora_commun`, aucun profil ne l'interroge directement. La page descriptive du service vit dans la section Logiciels : [la section Qdrant de la page LightRAG](../../../../services-locaux/lightrag.md#qdrant-lindex-vectoriel). Le gestuel de gestion du service vit dans la référence Qdrant de la skill [Gérer la stack](gerer-la-stack.md), cette page l'embarque.

<div class="step-tools" markdown>
<span class="tool-tag">Qdrant</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/references/qdrant.md"
`````

Le rôle du professionnel dans la skill : aucune validation n'est attendue de lui, le service se déploie avec le reste de la stack. L'agent démarre Qdrant et vérifie par probe. Le détail du service vit dans [la section Qdrant de la page LightRAG](../../../../services-locaux/lightrag.md#qdrant-lindex-vectoriel).

La page du profil qui déploie cette skill : [SOUL.md du profil narragora](../../soul.md). La skill suivante : [Gérer le dépôt Git de l'enquête](../enquete-git.md).
