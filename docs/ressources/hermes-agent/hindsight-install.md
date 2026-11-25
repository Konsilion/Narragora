# Hindsight : installation du service

Hindsight est la **mémoire long terme** de l'agent (le rôle du service dans Narragora, voir [Hindsight](hindsight.md)). Sa page est la référence conceptuelle. Celle-ci ne couvre que l'installation.

## 1. Rien à installer à la main

La mémoire tourne en **Docker**, sur le poste. Le fichier `docker-compose.yml` de la stack Hindsight (documentation [Hindsight](hindsight.md), l'agent le rédige en s'appuyant sur le modèle officiel de [docker/docker-compose/external-pg](https://github.com/vectorize-io/hindsight){: target="_blank"}), à conserver par ex. dans `~/hindsight-migration/`, démarre deux services :

| Service | Image | Rôle |
|---|---|---|
| `hindsight-db` | `pgvector/pgvector:pg18` | La base de données des souvenirs (vecteurs et entités) |
| `hindsight-app` | `ghcr.io/vectorize-io/hindsight` | Le serveur mémoire, API locale sur `127.0.0.1:8888` |

Hermes pointe sur ce serveur local (mode `local_external`, API `http://localhost:8888`). La mémoire fonctionne sans autre réglage de votre part (voir la [logique système](../../dispositif/logique-systeme/logique-systeme.md)).

## 2. Vérifier que la mémoire répond

```bash
docker compose -f ~/hindsight-migration/docker-compose.yml ps
curl -s http://localhost:8888/health
```

L'installation se poursuit avec [LightRAG](lightrag-install.md), la gestion de la connaissance.
