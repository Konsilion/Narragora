---
title: Déployer les services et le corpus
---

# Déployer les services et le corpus

Skill du domaine LightRAG du profil Narragora. Elle porte le déploiement de la stack Docker racine du poste, l'interrogation du corpus de la documentation et le pilotage du corpus documentaire.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

```text
--8<-- "docs/assets/hermes-agent/profil-narragora/skills/narragora-lightrag/SKILL.md"
```

Le rôle du professionnel dans la skill : fournir les clés API et demander les interrogations. L'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit et valide chaque étape dont l'agent rend compte. Il formule ses questions sur le corpus de la documentation, l'agent interroge l'instance et restitue les résultats sourcés. Le dossier de travail du profil Narragora reste le dossier standard d'un profil Hermes, la stack racine vit dans `~/.narragora/`. Le gestuel de déploiement et de vérification vit dans [Docker compose – Narragora](../../../services-locaux/docker-compose/narragora.md), la procédure d'ouverture d'une enquête dans [Ouvrir une enquête](../../profils-enquete/ouvrir-enquete.md), le détail du service dans [LightRAG](../../../services-locaux/lightrag.md).

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Synchronisation RAG](synchronisation-rag.md).
