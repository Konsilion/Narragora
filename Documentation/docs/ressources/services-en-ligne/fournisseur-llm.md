---
title: Fournisseur LLM
---

# Fournisseur LLM : Mistral AI

Le **fournisseur LLM** sert le modèle qui fait tourner l'agent (le modèle principal de Hermes Desktop, voir [Hermes Desktop, §2](../../installation/hermes.md#2-configurer-le-modele)) et, via la même API, l'extraction de LightRAG et la consolidation d'Hindsight (le rôle dans Narragora, voir [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne)).

## Le fournisseur actuel

Narragora utilise **Mistral AI** (l'instance **CNRS Emmy** du projet, accessible par une API compatible OpenAI). Le modèle principal est **zai-glm-5-3**, l'embedding **mistral-embed**. Le modèle principal tourne au niveau de raisonnement **high** (la surcharge `agent.reasoning_overrides.zai-glm-5-3` du config du profil, appliquée à la création comme le bloc modèle).

Les **profils de Narragora** (le profil Narragora et le profil Enquête) reçoivent ce réglage à leur création : le profil installateur (le profil par défaut de Hermes pour le profil Narragora, le profil Narragora pour le profil Enquête) applique au nouveau profil le bloc modèle du poste, qui tourne dès sa création sur le modèle de Narragora. Le niveau de raisonnement du modèle suit le même gestuel, la surcharge `agent.reasoning_overrides.<modèle>` est lue dans le config du profil installateur puis écrite dans le config du nouveau profil (`hermes -p <nom-du-profil> config set agent.reasoning_overrides.<modèle> high`). La clé API, elle, reste locale au poste (le branchement ci-dessous). Chaque installateur peut ensuite régler un autre modèle ou un autre niveau à la main (`hermes model`), le bloc appliqué ne contraint que la création.

La clé du poste se branche dans le `.env` du profil installé (`~/.hermes/profiles/<nom-du-profil>/.env` sous Linux/macOS, le profil Narragora à l'installation du poste, le profil Enquête à l'initialisation de l'enquête), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
MISTRAL_API_KEY="votre_cle"
```

Les requêtes LLM sont majoritairement facturées au dépôt CNRS du projet, les données en production transitent par ce fournisseur.

??? note "Alternatives potentielles"

    D'autres fournisseurs d'API compatible OpenAI (ex. OpenAI, Anthropic, DeepSeek, xAI) pourraient alimenter cette brique, un serveur local (ex. Ollama) écartant même la sortie des données du poste. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Mistral AI, seul fournisseur testé et intégré.

Une fois la clé branchée, le branchement des autres services en ligne se poursuit avec [Brave Search](brave-search.md).
