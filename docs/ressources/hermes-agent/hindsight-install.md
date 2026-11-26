# Hindsight : installation du service

Hindsight est la **mémoire long terme** de l'agent (le rôle du service dans Narragora, voir [Hindsight](hindsight.md)). Sa page est la référence conceptuelle. Celle-ci ne couvre que l'installation.

## 1. Rien à installer à la main

La mémoire tourne en **Docker**, sur le poste, au sein de la [stack Docker unique de Narragora](docker-compose.md) (conteneurs `hindsight-db` et `hindsight-app`, réglages du compose détaillés sur cette page). Le compose s'appuie sur le modèle officiel de [docker/docker-compose/external-pg](https://github.com/vectorize-io/hindsight){: target="_blank"}.

Hermes pointe sur ce serveur local (mode `local_external`, API `http://localhost:8888`). La mémoire fonctionne sans autre réglage de votre part (voir la [logique système](../../dispositif/logique-systeme/logique-systeme.md)).

## 2. Vérifier que la mémoire répond

```bash
docker compose -f ~/narragora/docker-compose.yml ps
curl -s http://localhost:8888/health
```

L'installation se poursuit avec [LightRAG](lightrag-install.md), la gestion de la connaissance.
