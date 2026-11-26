# Le corpus LightRAG du dépôt

Ce dossier contient l'instance LightRAG du dépôt (celle de la Documentation dans le dépôt officiel, celle de l'enquête dans chaque fork). Tout ce qui vit ici voyage avec le dépôt, l'index du corpus compris. C'est la **mutualisation** : un document importé par un membre, une fois committé et poussé, est disponible pour tous, sans que quiconque repaye l'extraction LLM.

## Contenu

| Chemin | Rôle |
|---|---|
| `data/` | Le corpus indexé (documents, graphe d'entités, index vectoriels). Stockage fichiers natif de LightRAG, versionné dans le dépôt |
| `env/.env.lightrag` | Les variables officielles de l'instance de ce dépôt (stockage, modèle d'embedding, dimensions, taille de chunk). Versionnées, sans aucun secret |
| `.env.example` | Le gabarit des variables privées du poste, à copier en `.env` (jamais versionné) |
| `.gitignore` local | Exclut le `.env` privé du versionnage |

## Les deux couches de variables

**Les variables officielles** (`env/.env.lightrag`) définissent l'identité du corpus, les réglages qui ne doivent JAMAIS diverger d'un poste à l'autre. Le modèle et les dimensions d'embedding, la taille de chunk, le mode de stockage y sont épinglés. Changer un de ces réglages invalide l'index partagé.

**Les variables privées** (le `.env` local, copié depuis `.env.example`, droits restrictifs) restent sur le poste de chaque membre, clés API LLM et embedding, clé `LIGHTRAG_API_KEY` de l'instance, comptes de la webui, secret de jeton. Rien de sensible ne quitte le poste. La clé API `LIGHTRAG_API_KEY` est propre à chaque poste, elle n'authentifie que la requête locale.

## Gestuel de mutualisation

La discipline est celle du protocole Git du dépôt, application après application, le LLM appelé par les services du poste. La synchronisation avec le dossier Zotero « Corpus LightRAG » reste un acte à la demande.

Pousser un travail sur le corpus :

```bash
git pull --rebase          # 1. récupérer l'état du dépôt AVANT tout
<import des documents>     # 2. importer dans l'instance locale
git add LightRAG/          # 3. committer l'état du corpus
git commit -m "lightrag : <description du lot importé>"
git push
```

Rattraper le corpus d'un autre membre :

```bash
git pull --rebase          # récupère l'état du corpus
```

Conflit d'ingestion (deux membres ont importé en parallèle) : le merge de l'index ne se fait pas proprement, c'est permis. La résolution est simple, l'état qui n'a pas été retenu au merge se réimporte depuis ses sources, le cache LLM du poste fait que la réingestion chez les autres est quasi gratuite.

## Vérifier l'instance du dépôt

```bash
curl -s http://127.0.0.1:9621/health
```

Le port de l'instance de ce dépôt est `9621`. Dans un fork d'enquête, le bloc service ajouté au compose porte son port propre (voir la documentation du dépôt officiel sur la [page Docker compose](https://narragora.local/ressources/services-locaux/docker-compose/)).
