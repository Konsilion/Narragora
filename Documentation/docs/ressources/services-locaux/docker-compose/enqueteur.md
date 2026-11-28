---
title: Docker compose – Enquêteur
---

# Docker compose : la stack d'un profil Enquête

Chaque profil Enquête porte **sa propre stack Docker**, réduite à son instance LightRAG. Elle est déployée à l'ouverture de l'enquête par le profil Enquête (voir [Ouvrir une enquête](../../hermes-agent/profils-enquete/ouvrir-enquete.md)). Le reste des services du poste (Hindsight, Crawl4AI, le Qdrant mutualisé) appartient à la stack du profil Narragora, déployée une fois à l'installation (voir [Narragora](narragora.md)).

## 1. Le dossier de la stack

La stack d'un profil Enquête vit dans le sous-dossier caché `~/.narragora/enquetes/<profil>/`, sous la racine commune de tout ce qui est Narragora sur le poste :

```text
~/.narragora/enquetes/<profil>/
├── docker-compose.yml     # la stack de l'instance LightRAG de l'enquête
└── .env                   # variables privées de l'instance, jamais versionné
```

Le dossier `enquetes/` regroupe, sous la même racine cachée que la stack mutualisée du poste et le clone du dépôt officiel, les stacks d'enquête du poste, une par profil Enquête ouvert. Les secrets ne vivent jamais dans le dépôt de l'enquête, le `.env` reste sur le poste.

## 2. Un conteneur, monté sur le dépôt de l'enquête

| Conteneur | Image | Rôle |
|---|---|---|
| `enquete-<profil>-lightrag-1` | `ghcr.io/hkuds/lightrag` (épinglé `v1.5.8`) | L'instance LightRAG de l'enquête, API locale sur le port attribué à l'ouverture |

Le conteneur ne porte pas de nom figé, le compose le nomme depuis son projet (`enquete-<profil>-lightrag-1`), un conteneur homonyme d'un autre projet du poste ne peut donc pas bloquer l'ouverture de l'enquête.

Le conteneur monte le dossier `LightRAG/` du clone du dépôt de l'enquête par bind mount, le corpus mutualisé ne vit jamais dans la stack. Le KV, le graphe et le statut des documents voyagent dans `data/`, versionnés dans le dépôt. Les vecteurs, eux, vivent dans le Qdrant mutualisé du poste (`qdrant/qdrant`, épinglé `v1.20.2`, voir [Narragora](narragora.md)). Le conteneur joint le Qdrant par le réseau externe `narragora_commun`, créé par la stack du profil Narragora, l'URL `http://qdrant:6333` vue du conteneur étant épinglée dans `env/.env.lightrag` du dépôt.

L'architecture complète de la mutualisation (l'extraction LLM jamais repayée, la reconstruction des vecteurs après un pull) se lit dans [LightRAG](../lightrag.md) et dans le `README.md` du dossier `LightRAG/` du dépôt de l'enquête.

## 3. Les variables de la stack

**Les variables officielles** de l'instance (backends de stockage, URL de Qdrant, embedding épinglé) vivent dans `LightRAG/env/.env.lightrag` du dépôt de l'enquête, versionnées, sans secret. Le conteneur les charge par `env_file`.

**Les variables privées du poste** vivent dans le `.env` du dossier de la stack (le nom du profil `PROFIL_ENQUETE`, le port attribué `PORT_LIGHTRAG`, le chemin du clone `CHEMIN_CLONE`) et dans le `.env` du dossier `LightRAG/` du dépôt (le `WORKSPACE` propre à l'enquête, `LIGHTRAG_API_KEY`, les clés du LLM et de l'embedding). Aucune n'est versionnée. Le port attribué est distinct de `9621`, celui de l'instance de la Documentation, et des ports des autres enquêtes du poste.

## 4. Qui déploie

C'est le profil Enquête qui déploie sa stack à l'ouverture de l'enquête, juste après avoir créé ou rejoint le dépôt (voir [Ouvrir une enquête](../../hermes-agent/profils-enquete/ouvrir-enquete.md)). La stack du profil Narragora est alors déjà en place, le Qdrant mutualisé et le réseau `narragora_commun` existent. La stack d'enquête n'installe rien d'autre que son instance LightRAG.

## 5. Vérifier la stack

L'instance expose sa probe de santé sur son port attribué :

```bash
curl -s http://127.0.0.1:<port attribué>/health          # LightRAG (enquête)
```

Pour l'état de la stack elle-même :

```bash
docker compose -f ~/.narragora/enquetes/<profil>/docker-compose.yml ps        # état du conteneur
docker compose -f ~/.narragora/enquetes/<profil>/docker-compose.yml up -d     # démarrer l'instance
docker compose -f ~/.narragora/enquetes/<profil>/docker-compose.yml logs -f   # suivre les journaux
```

## 6. Le fichier de la stack

Le fichier complet de la stack vit dans le dépôt, avec les dossiers profils :

```text
Documentation/docs/assets/hermes-agent/profil-enquete/enquete-stack/docker-compose.yml
```

C'est lui que le profil Enquête déploie à l'ouverture de l'enquête.

??? note "Alternatives potentielles"

    D'autres compositions de la stack d'enquête (une instance installée et réglée à la main par l'humain) pourraient porter l'instance LightRAG de l'enquête. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur le fichier de la stack profil Enquête, seul déploiement fourni et testé.

[Fichier de la stack profil Enquête](../../../assets/hermes-agent/profil-enquete/enquete-stack/docker-compose.yml){: download="docker-compose.yml" }
