---
title: Gestion stack RAG
---

# Gestion stack RAG

Skill du domaine LightRAG du profil Narragora, propre au profil Narragora. Elle porte le déploiement et la gestion de la stack Docker racine du poste. Le déploiement et la gestion de Hindsight sont portés par la skill [Gestion Hindsight](narragora-hindsight.md), l'interrogation du corpus et sa synchronisation par les skills communes [Interroger RAG](../../skills-mutualisees/interroger-rag.md) et [Synchronisation RAG](../../skills-mutualisees/synchronisation-rag.md).

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/narragora-lightrag/SKILL.md"
```

Le rôle du professionnel dans la skill : fournir les clés API. L'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit et valide chaque étape dont l'agent rend compte. Le dossier de travail du profil Narragora reste le dossier standard d'un profil Hermes, la stack racine vit dans `~/.narragora/`. Le gestuel de déploiement et de vérification vit dans [Docker compose – Narragora](../../../services-locaux/docker-compose/narragora.md), la procédure d'ouverture d'une enquête dans [Ouvrir une enquête](../../profils-enquete/ouvrir-enquete.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Interroger RAG](../../skills-mutualisees/interroger-rag.md).
