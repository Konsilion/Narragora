---
title: Recherche Web
---

# Recherche Web : Brave Search

**Brave Search** est le moteur de recherche web de l'agent — le rôle du service dans le dispositif : [Outils & usages](../../installation/outils.md#brave-search).

## Créer la clé API

1. Créez un compte sur [brave.com/search/api](https://brave.com/search/api/) et choisissez le plan **Free** (2 000 requêtes/mois, suffisant pour démarrer).
2. Générez la clé API depuis le tableau de bord.
3. Branchez-la dans votre environnement Hermes (`~/.hermes/.env` sous Linux/macOS, `%LOCALAPPDATA%\hermes\.env` sous Windows), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
BRAVE_API_KEY="votre_cle"
```

??? note "Alternatives possibles"

    D'autres moteurs de recherche disposant d'une API (ex. Tavily, DuckDuckGo) pourraient alimenter cette étape. Ils ne sont **pas disponibles** dans le dispositif actuel : la preuve de concept (POC) est branchée sur Brave Search, seul service testé et intégré.
