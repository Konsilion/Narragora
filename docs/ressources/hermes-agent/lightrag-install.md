# LightRAG : installation du service

LightRAG est le service de **gestion de la connaissance** de Narragora (le rôle du service et la règle des instances, voir [LightRAG](lightrag.md)). Sa page est la référence conceptuelle. Celle-ci ne couvre que l'installation.

## 1. Rien à installer à la main

Le service tourne en **Docker**, sur le poste, au sein de la [stack Docker unique de Narragora](docker-compose.md) (conteneurs `lightrag` et `lightrag-postgres`, réglages du compose détaillés sur cette page). Le compose s'appuie sur l'[image officielle](https://ghcr.io/hkuds/lightrag){: target="_blank"}.

Narragora compte **une instance LightRAG par corpus** (voir [LightRAG](lightrag.md)). Seule l'instance de la documentation est déployée à l'installation du poste (`127.0.0.1:9621`). Les instances d'enquête le sont à l'ouverture de chaque enquête.

La clé API du service, générée au déploiement, prend place dans le `.env` de Hermes :

```bash
LIGHTRAG_API_KEY="cle_generee_au_deploiement"
LIGHTRAG_API_URL="http://127.0.0.1:9621"
```

## 2. Vérifier que le service répond

```bash
docker compose -f ~/narragora/docker-compose.yml ps
curl -s http://127.0.0.1:9621/health
```

L'installation se poursuit avec [Crawl4ai](crawl4ai.md), qui s'installe à la demande (première vague d'enquête).
