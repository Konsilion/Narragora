# Profil Copilot

Le profil Copilot accompagne le professionnel qui construit et maintient Narragora (documentation, ontologies, outillage), jamais les enquêtes elles-mêmes. Il déploie la stack Docker mutualisée du poste dans le dossier caché `~/.narragora/`, pilote le corpus documentaire, maintient le dépôt officiel et exploite sa mémoire long terme Hindsight (port 8888). La stack en place, il invite à ouvrir une enquête par un profil Enquête.

## Installation

Dans un clone du dépôt officiel de Narragora :

```bash
hermes profile install profils/copilot --alias
```

Le dossier local `profils/copilot/` sert de source, le manifest `distribution.yaml` fixe le nom du profil, `copilot`.

## Les clés

Les clés des services (MISTRAL_API_KEY, BRAVE_API_KEY, ZOTERO_API_KEY et ZOTERO_LIBRARY_ID, MINERU_API_KEY) vivent dans le `.env` du profil, jamais dans le chat. Crawl4AI se règle par le `.env` de la stack dans `~/.narragora/`.
