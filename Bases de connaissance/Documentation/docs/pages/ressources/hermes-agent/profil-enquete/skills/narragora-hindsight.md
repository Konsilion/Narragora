---
title: Gestion Hindsight
---

# Gestion Hindsight

Skill du domaine mémoire, exemple d'appropriation du dépôt officiel. Elle porte le déploiement et la gestion du service Hindsight du poste, son serveur et sa base, et la création des banques mémoire des profils. L'usage de la mémoire par les profils est porté par la skill commune [Utiliser Hindsight](../../profil-narragora/skills/utiliser-hindsight.md).

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/enquete/skills/narragora-hindsight/SKILL.md"
`````

Le rôle du professionnel dans la skill : la section embarquée ci-dessus le porte. Le fonctionnement du service vit dans [Hindsight](../../../services-locaux/hindsight.md), le gestuel de la stack dans [La stack Narragora](../../../services-locaux/docker-compose/narragora.md).

Les pages du profil commun qui portent la conduite : [SOUL.md](../../profil-narragora/soul.md), [MEMORY.md](../../profil-narragora/memory.md), [USER.md](../../profil-narragora/user.md). La skill suivante : [Gestion stack RAG](narragora-lightrag.md).
