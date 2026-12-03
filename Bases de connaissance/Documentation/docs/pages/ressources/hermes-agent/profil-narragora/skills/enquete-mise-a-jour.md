---
title: Mettre à jour le profil
---

# Mettre à jour le profil

Skill du domaine maintenance du profil. Elle porte le rafraîchissement du profil depuis sa source officielle, pour charger les évolutions du standard sans toucher aux données de l'enquête.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/enquete-mise-a-jour/SKILL.md"
`````

Un profil déjà installé ne charge pas les évolutions du standard tout seul : la commande officielle `yes | hermes profile update narragora` recharge les fichiers détenus par la distribution en préservant les données de l'enquêteur. Le changement de conduite prend effet à la session suivante.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md).
