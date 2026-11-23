# LightRAG : installation du service

LightRAG est le service de **gestion de la connaissance** du dispositif — le rôle du service et la règle des instances : [LightRAG](lightrag.md). Sa page est la référence conceptuelle ; celle-ci ne couvre que l'installation.

## 1. Rien à installer à la main

Le service tourne en **Docker**, sur le poste : la stack LightRAG (fichier `docker-compose.yml` documenté à partir de l'[image officielle](https://ghcr.io/hkuds/lightrag){: target="_blank"}, à conserver par ex. dans `~/lightrags/`) démarre deux services.

| Service | Image | Rôle |
|---|---|---|
| `lightrag` | `ghcr.io/hkuds/lightrag` | Le serveur LightRAG, API locale |
| `lightrag-postgres` | `pgvector/pgvector:pg18` | La base du corpus : documents, index vectoriels, graphe |

Le dispositif compte **une instance LightRAG par corpus** (voir [LightRAG](lightrag.md)). Seule l'instance de la documentation est déployée à l'installation du poste (`127.0.0.1:9621`) ; les instances d'enquête le sont à l'ouverture de chaque enquête.

La clé API du service, générée au déploiement, prend place dans le `.env` de Hermes :

```bash
LIGHTRAG_API_KEY="cle_generee_au_deploiement"
LIGHTRAG_API_URL="http://127.0.0.1:9621"
```

## 2. Vérifier que le service répond

```bash
docker compose -f ~/lightrags/docker-compose.yml ps
curl -s http://127.0.0.1:9621/health
```

L'installation se poursuit avec [Crawl4ai](crawl4ai.md), qui s'installe à la demande (première vague d'enquête).
