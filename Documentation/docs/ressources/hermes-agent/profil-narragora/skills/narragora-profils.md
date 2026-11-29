---
title: Gérer les profils Enquête
---

# Gérer les profils Enquête

Skill du domaine profils du profil Narragora. Elle porte le cycle de vie des profils Enquête du poste : création (ouverture), mise à jour, renommage, fermeture. La procédure d'ouverture détaillée vit dans la skill [Gestion stack RAG](narragora-lightrag.md) ; la présente skill porte la vue d'ensemble du cycle et les gestes qui n'y figurent pas.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/narragora-profils/SKILL.md"
`````

Le rôle du professionnel dans la skill : décider de l'ouverture, du renommage et de la fermeture. L'agent exécute les gestes et rend compte ; la fermeture d'une enquête ne s'improvise pas en conversation, elle se décide, le dépôt en jeu n'appartient pas au dispositif.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Gérer le dépôt Git de Narragora](narragora-git.md).
