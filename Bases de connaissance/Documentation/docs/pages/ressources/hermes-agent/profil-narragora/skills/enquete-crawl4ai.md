---
title: Crawler le web avec Crawl4AI
---

# Crawler le web avec Crawl4AI

Skill du domaine collecte du profil. Elle porte l'usage du serveur Crawl4AI du poste pour ramener les inscriptions depuis les URLs identifiées à la stratégie, appelée par la skill Conduire la vague d'enquête à l'étape de collecte.

<div class="step-tools" markdown>
<span class="tool-tag">Crawl4AI</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/enquete-crawl4ai/SKILL.md"
`````

La skill est appelée par la [Conduire la vague d'enquête](enquete-vague.md) à l'étape de collecte, elle ne se substitue pas à elle. Le détail du service (déploiement, jeton, réglage de profondeur) vit dans [Crawl4AI](../../../services-locaux/crawl4ai.md), le service appartient à la stack du poste, créée par le profil à l'initialisation si elle est absente.

Le rôle de l'enquêteur dans la skill : aucun, la collecte est entièrement portée par l'agent, le service est déjà déployé à l'installation.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Accompagner la documentation](enquete-documentation.md).
