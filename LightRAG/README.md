# Le corpus LightRAG du dépôt

Ce dossier contient l'instance LightRAG du dépôt (celle de la Documentation dans le dépôt officiel, celle de l'enquête dans chaque dépôt d'enquête). Le corpus mutualisé voyage avec le dépôt. Le KV, le graphe d'entités et le statut des documents vivent dans `data/`, en fichiers JSON versionnés. Les vecteurs ne voyagent pas, ils vivent dans le Qdrant du poste, un conteneur de la stack Docker. C'est la **mutualisation**. Un document importé par un membre, une fois committé et poussé, arrive chez tous avec son graphe et ses chunks, sans que personne repaye l'extraction LLM. Chaque membre reconstruit ses vecteurs localement, un acte quasi gratuit avec `mistral-embed`.

## Contenu

| Chemin | Rôle |
|---|---|
| `data/` | Le corpus mutualisé. Le KV, le graphe d'entités et le statut des documents, en fichiers JSON versionnés dans le dépôt. Jamais les vecteurs, ils vivent dans le Qdrant du poste |
| `env/.env.lightrag` | Les variables officielles de l'instance de ce dépôt (backends de stockage, URL de Qdrant, modèle d'embedding, dimensions, taille de chunk). Versionnées, sans aucun secret |
| `.env.example` | Le gabarit des variables privées du poste, à copier en `.env` (jamais versionné). Porte la valeur `WORKSPACE` de l'instance |
| `.gitignore` local | Exclut le `.env` privé du versionnage |

## Les deux couches de variables

**Les variables officielles** (`env/.env.lightrag`) définissent l'identité du corpus, les réglages qui ne doivent JAMAIS diverger d'un poste à l'autre. Les backends de stockage, le modèle et les dimensions d'embedding, la taille de chunk y sont épinglés. Le choix de backend est figé à la création de l'instance, LightRAG n'offre aucune migration officielle d'un backend à l'autre. Faire diverger un de ces réglages invalide le corpus versionné dans `data/` ou les vecteurs reconstruits depuis lui. `QDRANT_URL` y pointe sur le conteneur Qdrant de la stack, `http://qdrant:6333`, l'adresse vue du conteneur LightRAG sur le réseau du compose. L'URL vécue depuis le poste, pour un outil lancé hors conteneur, se règle dans le `.env` privé.

**Les variables privées** (le `.env` local, copié depuis `.env.example`, droits restrictifs) restent sur le poste de chaque membre, clés API LLM et embedding, clé `LIGHTRAG_API_KEY` de l'instance, comptes de la webui, secret de jeton, et la variable `WORKSPACE`. Rien de sensible ne quitte le poste. La clé API `LIGHTRAG_API_KEY` est propre à chaque poste, elle n'authentifie que la requête locale. Le Qdrant local n'exige pas de clé, une éventuelle `QDRANT_API_KEY` vivrait dans cette couche, elle aussi.

La variable `WORKSPACE` isole cette instance dans le Qdrant du poste. Le conteneur de la stack héberge les vecteurs de toutes les instances du poste, il n'écrit rien dans `data/`, chaque instance y occupe son propre espace de travail. La valeur est propre au dépôt, une par instance, `documentation` pour celui-ci, `enquête-<nom>` dans un dépôt d'enquête. La variable vit dans le `.env` privé et jamais dans `env/.env.lightrag`, parce qu'elle ne régit que les vecteurs, locaux et jamais mutualisés. La régler sur le poste ne touche pas au corpus partagé.

## Gestuel de mutualisation

La discipline est celle du protocole Git du dépôt, application après application, le LLM appelé par les services du poste. La synchronisation avec le dossier Zotero « Corpus LightRAG » reste un acte à la demande.

**Pousser un travail sur le corpus**

```bash
git pull --rebase          # 1. récupérer l'état du dépôt AVANT tout
docker stop lightrag       # 2. si le pull amène du corpus, arrêter le conteneur LightRAG
lightrag-rebuild-vdb       #    puis reconstruire les vecteurs, choix « Rebuild ALL vector storages »
docker start lightrag      #    et relancer le serveur
<import des documents>     # 3. importer dans l'instance locale
git add LightRAG/          # 4. committer l'état du corpus
git commit -m "lightrag : <description du lot importé>"
git push
```

**Rattraper le corpus d'un autre membre**

```bash
git pull --rebase          # récupère l'état du corpus (KV, graphe, statut des documents)
docker stop lightrag       # arrêter le conteneur LightRAG, l'outil l'exige
lightrag-rebuild-vdb       # reconstruire les vecteurs, choix « Rebuild ALL vector storages »
docker start lightrag      # relancer le serveur
```

Les fichiers de `data/` arrivent par le pull, les vecteurs ne voyagent pas, ils se reconstruisent sur le poste. On arrête d'abord le conteneur LightRAG, l'outil officiel `lightrag-rebuild-vdb` exige son arrêt. On le lance, dans son menu on choisit « Rebuild ALL vector storages ». L'outil relit le même `.env` que le serveur, il supprime puis reconstruit les trois index vectoriels (`entities_vdb`, `relationships_vdb`, `chunks_vdb`) depuis le graphe et les chunks, les sources autoritaires. Le re-embedding est local et quasi gratuit, il n'appelle que `mistral-embed`, l'extraction LLM ne se repaye jamais.

En cas de conflit d'ingestion (deux membres ont importé en parallèle), le merge de l'index ne se fait pas proprement, c'est permis. La résolution est simple, l'état qui n'a pas été retenu au merge se réimporte depuis ses sources, le cache LLM du poste fait que la réingestion chez les autres est quasi gratuite. La reconstruction des vecteurs suit le merge, comme après un rattrapage.

## Vérifier l'instance du dépôt

```bash
curl -s http://127.0.0.1:9621/health
```

Le port de l'instance de ce dépôt est `9621`. Dans un dépôt d'enquête, le bloc service ajouté au compose porte son port propre (voir la documentation du dépôt officiel sur la [page Docker compose](https://narragora.local/ressources/services-locaux/docker-compose/)).
