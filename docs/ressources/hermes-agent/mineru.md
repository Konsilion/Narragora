---
title: Parsing PDF
---

# Parsing PDF : MinerU

**MinerU** est le service de conversion PDF → Markdown — le rôle du service dans le dispositif : [Outils & usages](../../installation/outils.md#mineru).

## Créer la clé API

1. Créez un compte sur [mineru.net](https://mineru.net) et générez une clé API depuis votre espace.
2. Branchez-la dans votre environnement Hermes (`~/.hermes/.env` sous Linux/macOS, `%LOCALAPPDATA%\hermes\.env` sous Windows), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
MINERU_API_KEY="votre_cle"
```

??? note "Alternatives possibles"

    D'autres services de conversion PDF (ex. Marker, Nougat, Docling) pourraient alimenter cette étape. Ils ne sont **pas disponibles** dans le dispositif actuel : la preuve de concept (POC) est branchée sur MinerU, seul service testé et intégré.
