---
title: Gestion Hindsight
---

# Gestion Hindsight

Skill du domaine mémoire du profil Narragora, propre au profil Narragora. Elle porte le déploiement et la gestion du service Hindsight du poste, son serveur et sa base, et la création des banques mémoire des profils. L'usage de la mémoire par les profils est porté par la skill commune [Utiliser Hindsight](../../skills-mutualisees/utiliser-hindsight.md).

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/narragora-hindsight/SKILL.md"
```

Le rôle du professionnel dans la skill : fournir la clé du LLM qui sert Hindsight. L'agent demande la clé au moment où le déploiement l'appelle, le professionnel la fournit et valide chaque étape dont l'agent rend compte. Le fonctionnement du service vit dans [Hindsight](../../../services-locaux/hindsight.md), le gestuel de la stack dans [Docker compose – Narragora](../../../services-locaux/docker-compose/narragora.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Utiliser Hindsight](../../skills-mutualisees/utiliser-hindsight.md).
