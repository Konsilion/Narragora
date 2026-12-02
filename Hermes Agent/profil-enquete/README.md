# Profil Enquête

Le profil Enquête est le compagnon d'enquête de Narragora. Un profil Enquête correspond à une enquête, son dossier de travail est le dépôt Git de l'enquête, créé depuis le template officiel des enquêtes et cloné dans `~/.narragora/enquetes/<nom-enquete>/`. Il conduit la vague d'enquête de bout en bout, de la stratégie au graphe Kumu, étapes 0 à 6, et exploite sa mémoire long terme Hindsight (port retenu au déploiement, 8888 par défaut). Il n'agit que dans le périmètre de cette enquête, il ne touche jamais à Docker.

## Installation

Un profil par enquête, le profil s'installe donc sous le nom de l'enquête, choisi par l'utilisateur. Dans un clone du dépôt officiel de Narragora :

```bash
hermes profile install "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-enquete" --name <nom-enquete>
```

Le manifest porte le nom générique `enquete`, l'option `--name` installe le profil sous le nom de l'enquête, et son allowlist `distribution_owned` limite l'import aux fichiers de la distribution (les dossiers `tools/` et `kumu/` portés par la documentation restent hors de l'installation). À l'installation, le profil Enquête reçoit le bloc modèle du profil qui l'installe (le profil Narragora), il tourne dès sa création sur le modèle du poste (zai-glm-5-3, servi par l'API Mistral AI dans Narragora), au niveau de raisonnement high (surcharge `agent.reasoning_overrides` appliquée avec le bloc modèle). La clé API du fournisseur vit dans le `.env` du profil, assemblé à la création depuis le `.env` du profil Narragora. Chacun peut ensuite régler un autre modèle ou un autre niveau à la main (`hermes model`). Le dépôt de l'enquête (créé ou rejoint à la création) devient le dossier de travail du profil, fixé par la clé officielle `terminal.cwd` sur le clone `~/.narragora/enquetes/<nom-enquete>/`, l'instance LightRAG de l'enquête tourne sur le port attribué à la création, distinct de 9621, dans la stack racine du poste (déploiement par le profil Narragora).

## Les clés

Les clés des services (MISTRAL_API_KEY, BRAVE_SEARCH_API_KEY, ZOTERO_API_KEY et ZOTERO_GROUP_ID, MINERU_API_KEY, CRAWL4AI_API_TOKEN) vivent dans le `.env` du profil, jamais dans le chat.
