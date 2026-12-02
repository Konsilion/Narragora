---
title: Recherche Web
---

# Recherche Web : Brave Search

**Brave Search** est le moteur de recherche web de l'agent (le rôle du service dans Narragora, voir [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne)).

## Créer la clé API

1. Créez un compte sur [brave.com/search/api](https://brave.com/search/api/) et choisissez le plan **Free** (2 000 requêtes/mois, suffisant pour démarrer).
2. Générez la clé API depuis le tableau de bord. Une clé Brave commence par `BSA`.
3. Branchez-la dans le `.env` du profil installé (`~/.hermes/profiles/<nom-du-profil>/.env` sous Linux/macOS, le profil Narragora à l'installation du poste, le profil Enquête à l'initialisation de l'enquête), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
BRAVE_SEARCH_API_KEY="votre_cle"
```

4. Vérifiez la clé contre le service vivant, jamais sur sa seule présence dans le fichier. Une valeur refusée (`SUBSCRIPTION_TOKEN_INVALID`) est un branchement en échec, pas une clé branchée : il la remplace, le point remonte à l'enquêteur avant toute vague. Le test le plus simple est une requête de recherche par l'agent lui-même (`web_search`), qui échoue ou déclenche le repli dès que la clé est refusée.

??? note "Alternatives potentielles"

    D'autres moteurs de recherche disposant d'une API (ex. Tavily, DuckDuckGo) pourraient alimenter cette étape. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Brave Search, seul service testé et intégré.
