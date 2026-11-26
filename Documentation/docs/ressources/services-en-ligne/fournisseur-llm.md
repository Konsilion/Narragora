---
title: Fournisseur LLM
---

# Fournisseur LLM : Mistral AI

Le **fournisseur LLM** sert le modèle qui fait tourner l'agent (le modèle principal de Hermes Desktop, voir [Hermes Desktop, §2](../../installation/hermes.md#2-configurer-le-modele)) et, via la même API, l'extraction de LightRAG et la consolidation d'Hindsight (le rôle dans Narragora, voir [Outils & usages](../../installation/outils.md#fournisseur-llm)).

## Le fournisseur actuel

Narragora utilise **Mistral AI** (l'instance **CNRS Emmy** du projet, accessible par une API compatible OpenAI). Le modèle principal est **zai-glm-5-3**, l'embedding **mistral-embed**.

La clé du poste se branche dans l'environnement Hermes (`~/.hermes/.env` sous Linux/macOS, `%LOCALAPPDATA%\hermes\.env` sous Windows), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
MISTRAL_API_KEY="votre_cle"
```

Les requêtes LLM sont majoritairement facturées au dépôt CNRS du projet, les données en production transitent par ce fournisseur.

??? note "Alternatives potentielles"

    D'autres fournisseurs d'API compatible OpenAI (ex. OpenAI, Anthropic, DeepSeek, xAI) pourraient alimenter cette brique, un serveur local (ex. Ollama) écartant même la sortie des données du poste. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Mistral AI, seul fournisseur testé et intégré.

Une fois la clé branchée, le branchement des autres services en ligne se poursuit avec [Brave Search](brave-search.md).
