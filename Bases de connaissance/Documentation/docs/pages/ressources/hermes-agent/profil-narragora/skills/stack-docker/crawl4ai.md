---
title: Crawl4AI
---

# Crawl4AI

Crawl4AI est le serveur de crawling et de scraping du web de Narragora, un conteneur mutualisé de la stack du poste, mobilisé à l'étape de collecte des vagues d'enquête. La page descriptive du service vit dans la section Logiciels : [Crawl4AI](../../../../services-locaux/crawl4ai.md). Le gestuel de gestion du service vit dans la référence Crawl4AI de la skill [Gérer la stack](gerer-la-stack.md), cette page l'embarque.

<div class="step-tools" markdown>
<span class="tool-tag">Crawl4AI</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/references/crawl4ai.md"
`````

Le rôle du professionnel dans la skill : valider les étapes du déploiement, le jeton du service étant une valeur privée générée au déploiement. L'agent démarre le service et vérifie par probe. Le détail du service vit dans [Crawl4AI](../../../../services-locaux/crawl4ai.md).

La page du profil qui déploie cette skill : [SOUL.md du profil Narragora](../../soul.md). La skill suivante : [Qdrant](qdrant.md).
