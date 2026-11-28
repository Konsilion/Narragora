# Profil Enquête

Le profil Enquête est le compagnon d'enquête de Narragora. Un profil Enquête correspond à une enquête, son dossier de travail est le dépôt Git de l'enquête, créé depuis le template du dépôt officiel. Il conduit la vague d'enquête de bout en bout, de la stratégie au graphe Kumu, étapes 0 à 6, et exploite sa mémoire long terme Hindsight (port 8888). Il n'agit que dans le périmètre de cette enquête.

## Installation

Un profil par enquête, le profil s'installe donc sous le nom de l'enquête, choisi par l'utilisateur. Dans un clone du dépôt officiel de Narragora :

```bash
hermes profile install Documentation/docs/assets/hermes-agent/profil-enquete --name <nom-de-l-enquete>
```

Le manifest porte le nom générique `enquete`, l'option `--name` installe le profil sous le nom de l'enquête, et son allowlist `distribution_owned` limite l'import aux fichiers de la distribution (les dossiers `tools/`, `kumu/` et `enquete-stack/` portés par la documentation restent hors de l'installation). À l'installation, le profil Enquête reçoit le bloc modèle du profil qui l'installe (le profil Narragora), il tourne dès sa création sur le modèle du poste (zai-glm-5-3, servi par l'API Mistral AI dans Narragora), au niveau de raisonnement high (surcharge `agent.reasoning_overrides` appliquée avec le bloc modèle). La clé API du fournisseur vit dans le `.env` du profil, recopié depuis le `.env.EXAMPLE`. Chacun peut ensuite régler un autre modèle ou un autre niveau à la main (`hermes model`). Le dépôt de l'enquête (créé ou rejoint à l'ouverture) devient le dossier de travail du profil, l'instance LightRAG de l'enquête tourne sur le port attribué à l'ouverture, distinct de 9621.

## Les clés

Les clés des services (MISTRAL_API_KEY, BRAVE_API_KEY, ZOTERO_API_KEY et ZOTERO_LIBRARY_ID, MINERU_API_KEY) vivent dans le `.env` du profil, jamais dans le chat.
