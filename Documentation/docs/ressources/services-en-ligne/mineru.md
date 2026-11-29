---
title: Parsing PDF
---

# Parsing PDF : MinerU

**MinerU** est le service de conversion PDF → Markdown (le rôle du service dans Narragora, voir [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne)).

## Créer la clé API

1. Créez un compte sur [mineru.net](https://mineru.net) et générez une clé API depuis votre espace.
2. Branchez-la dans le `.env` du profil installé (`~/.hermes/profiles/<nom-du-profil>/.env` sous Linux/macOS, le profil Narragora à l'installation du poste, le profil Enquête à l'initialisation de l'enquête), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
MINERU_API_KEY="votre_cle"
```

??? note "Alternatives potentielles"

    D'autres services de conversion PDF (ex. Marker, Nougat, Docling) pourraient alimenter cette étape. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur MinerU, seul service testé et intégré.
