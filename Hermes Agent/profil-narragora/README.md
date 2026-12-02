# Profil Narragora

Le profil Narragora accompagne le professionnel qui construit et maintient Narragora (documentation, ontologies, outillage), jamais les enquêtes elles-mêmes. Il déploie la stack Docker racine du poste dans le dossier caché `~/.narragora/`, pilote le corpus documentaire, ajoute au compose racine le bloc profilé de chaque enquête ouverte, maintient le dépôt officiel et exploite sa mémoire long terme Hindsight (port retenu au déploiement, 8888 par défaut). La stack en place, il invite à ouvrir une enquête par un profil Enquête.

## Installation

Dans un clone du dépôt officiel de Narragora :

```bash
hermes profile install "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora" --alias
```

Le dossier local `Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/` sert de source, le manifest `distribution.yaml` fixe le nom du profil, `narragora`, et son allowlist `distribution_owned` limite l'import aux fichiers de la distribution (les dossiers `tools/` et `narragora-stack/` portés par la documentation restent hors de l'installation).

## Le modèle

À l'installation, le profil Narragora reçoit le bloc modèle du profil qui l'installe (le profil par défaut de Hermes), il tourne dès sa création sur le modèle réglé sur le poste (zai-glm-5-3, servi par l'API Mistral AI dans Narragora), au niveau de raisonnement high (surcharge `agent.reasoning_overrides` appliquée avec le bloc modèle). La clé API du fournisseur vit dans le `.env` du profil, recopié depuis le `.env.example` de la stack. Chacun peut ensuite régler un autre modèle ou un autre niveau à la main (`hermes model`).

## Les clés

Les clés des services (MISTRAL_API_KEY, BRAVE_SEARCH_API_KEY, ZOTERO_API_KEY et ZOTERO_GROUP_ID, MINERU_API_KEY) vivent dans le `.env` du profil, jamais dans le chat. Crawl4AI se règle par le `.env` de la stack dans `~/.narragora/`.
