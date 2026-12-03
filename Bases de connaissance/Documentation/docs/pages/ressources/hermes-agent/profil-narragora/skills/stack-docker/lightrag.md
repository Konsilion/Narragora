---
title: LightRAG
---

# LightRAG

LightRAG est la consultation de la connaissance documentaire de Narragora, une instance par profil : celle de la Documentation dans la stack du poste, celles des enquêtes en blocs profilés sur des ports attribués. La page descriptive du service vit dans la section Logiciels : [LightRAG](../../../../services-locaux/lightrag.md). Le gestuel de gestion du service vit dans la référence LightRAG de la skill [Gérer la stack](gerer-la-stack.md), cette page l'embarque.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/references/lightrag.md"
`````

Le rôle du professionnel dans la skill : fournir les clés privées de l'instance et valider les étapes. L'agent déploie l'instance de la Documentation et les blocs profilés des enquêtes, attribue les ports et vérifie par probe. Le détail du service vit dans [LightRAG](../../../../services-locaux/lightrag.md).

La page du profil qui déploie cette skill : [SOUL.md du profil narragora](../../soul.md). La skill suivante : [Hindsight](hindsight.md).
