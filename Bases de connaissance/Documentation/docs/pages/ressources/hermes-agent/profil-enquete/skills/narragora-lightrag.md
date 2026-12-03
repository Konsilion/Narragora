---
title: Gestion stack RAG
---

# Gestion stack RAG

Skill du domaine LightRAG, exemple d'appropriation du dépôt officiel. Elle porte le déploiement et la gestion de la stack Docker du poste. Le déploiement et la gestion de Hindsight sont portés par la skill [Gestion Hindsight](narragora-hindsight.md), l'interrogation du corpus et sa synchronisation par les skills communes [Interroger RAG](../../profil-narragora/skills/interroger-rag.md) et [Synchronisation RAG](../../profil-narragora/skills/synchronisation-rag.md).

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/enquete/skills/narragora-lightrag/SKILL.md"
`````

Le rôle du professionnel dans la skill : fournir les clés API. L'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit et valide chaque étape dont l'agent rend compte. Le dossier de travail du profil reste le dossier standard d'un profil Hermes, la stack vit dans `~/.narragora/`. Le gestuel de déploiement et de vérification vit dans [La stack Narragora](../../../services-locaux/docker-compose/narragora.md), la gestion des profils d'enquête dans [Gérer les profils](../../profil-narragora/skills/gerer-les-profils.md).

Les pages du profil commun qui portent la conduite : [SOUL.md](../../profil-narragora/soul.md), [MEMORY.md](../../profil-narragora/memory.md), [USER.md](../../profil-narragora/user.md). La skill suivante : [Gestion Hindsight](narragora-hindsight.md).
