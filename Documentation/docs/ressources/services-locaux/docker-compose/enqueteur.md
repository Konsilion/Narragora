---
title: Docker compose – Enquêteur
---

# Docker compose : l'instance LightRAG d'une enquête

Chaque enquête compte **une instance LightRAG**, sur un port distinct de `9621`, celui de l'instance de la Documentation. L'instance vit dans la **stack racine du poste** (`~/.narragora/docker-compose.yml`, voir [Narragora](narragora.md)), comme un bloc service profilé au nom de l'enquête (attribut officiel `profiles`). C'est le profil Narragora qui ajoute le bloc, attribue le port et démarre l'instance à l'ouverture de l'enquête (voir [Ouvrir une enquête](../../hermes-agent/profils-enquete/ouvrir-enquete.md)). Il n'existe plus de compose ni de dossier de stack par enquête.

Le profil Enquête ne touche jamais à Docker. Il interroge l'API locale de son instance, `http://127.0.0.1:<port attribué>`, c'est tout. Son périmètre est verrouillé sur son dépôt `~/.narragora/enquetes/<nom-enquete>/`.

## 1. Le dossier de l'enquête

Le dépôt de l'enquête vit dans le sous-dossier caché `~/.narragora/enquetes/<nom-enquete>/`, sous la racine commune de tout ce qui est Narragora sur le poste :

```text
~/.narragora/enquetes/<nom-enquete>/    # la racine du dépôt Git de l'enquête
```

Le dossier `enquetes/` regroupe, sous la même racine cachée que la stack mutualisée du poste et le clone du dépôt officiel, les dépôts des enquêtes du poste, un par profil Enquête ouvert. Le dossier porte le dépôt Git et le corpus, il ne porte plus aucune stack. Les secrets de l'enquête restent hors du dépôt GitHub, le `.env` privé vit dans le dossier `RAG/` du dépôt, couvert par le `.gitignore` du template.

## 2. Un bloc service profilé, monté sur le dépôt de l'enquête

| Service | Image | Rôle |
|---|---|---|
| `lightrag-<nom-enquete>` | `ghcr.io/hkuds/lightrag` (épinglé `v1.5.8`) | L'instance LightRAG de l'enquête, API locale sur le port attribué à l'ouverture, démarrée par `docker compose --profile <nom-enquete> up -d` |

Le bloc vit dans le compose racine, étiqueté `profiles: [<nom-enquete>]`. Un `docker compose down` nu ne touche pas les services profilés, les services mutualisés du poste ne s'arrêtent jamais avec une enquête. Le service ne porte pas de nom de conteneur figé, le compose le nomme depuis son projet.

Le service monte le dossier `RAG/` du dépôt de l'enquête par bind mount, le corpus mutualisé ne vit jamais dans la stack. Le KV, le graphe et le statut des documents voyagent dans `data/`, versionnés dans le dépôt. Les vecteurs, eux, vivent dans le Qdrant mutualisé du poste (`qdrant/qdrant`, épinglé `v1.20.2`, voir [Narragora](narragora.md)). Le service joint le Qdrant par le réseau `narragora_commun` de la stack racine, l'URL `http://qdrant:6333` vue du conteneur étant épinglée dans `env/.env.lightrag` du dépôt.

L'architecture complète de la mutualisation (l'extraction LLM jamais repayée, la reconstruction des vecteurs après un pull) se lit dans [LightRAG](../lightrag.md) et dans le `README.md` du dossier `RAG/` du dépôt de l'enquête.

## 3. Les variables de l'instance

**Les variables officielles** de l'instance (backends de stockage, URL de Qdrant, embedding épinglé) vivent dans `RAG/env/.env.lightrag` du dépôt de l'enquête, versionnées, sans secret. Le service les charge par `env_file`.

**Les variables privées du poste** vivent dans le `.env` du dossier `RAG/` du dépôt (le `WORKSPACE` propre à l'enquête, `LIGHTRAG_API_KEY`, les clés du LLM et de l'embedding), couvert par le `.gitignore` du template du dépôt. Aucune n'est versionnée. Le port attribué est distinct de `9621`, celui de l'instance de la Documentation, et des ports des autres enquêtes du poste, il vit littéralement dans le bloc service du compose racine.

## 4. Qui déploie

C'est le profil Narragora qui déploie l'instance à l'ouverture de l'enquête, juste après la création ou le ralliement du dépôt (voir [Ouvrir une enquête](../../hermes-agent/profils-enquete/ouvrir-enquete.md)). Il ajoute le bloc service profilé au compose racine, attribue le port, puis démarre par `docker compose --profile <nom-enquete> up -d`. La stack racine est alors déjà en place, le Qdrant mutualisé et le réseau `narragora_commun` existent. Le profil Enquête, lui, ne pilote jamais Docker, il interroge son API locale.

## 5. Vérifier l'instance

L'instance expose sa probe de santé sur son port attribué :

```bash
curl -s http://127.0.0.1:<port attribué>/health          # LightRAG (enquête)
```

Pour l'état du service dans la stack racine, depuis le profil Narragora :

```bash
docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> ps        # état du service
docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> logs -f   # suivre les journaux
```

## 6. Le gabarit du bloc service

Le bloc service profilé vit en exemple commenté dans le fichier de la stack racine, versionné dans le dépôt :

```text
Documentation/docs/assets/hermes-agent/profil-narragora/narragora-stack/docker-compose.yml
```

C'est lui que le profil Narragora recopie et adapte à l'ouverture de l'enquête, le compose déployé divergeant du gabarit à chaque ouverture (état assumé, l'audit du poste vérifie les blocs attendus par enquête ouverte, pas la comparaison au gabarit).

??? note "Alternatives potentielles"

    D'autres compositions (une instance installée et réglée à la main par l'humain) pourraient porter l'instance LightRAG de l'enquête. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur le bloc profilé de la stack racine, seul déploiement fourni et testé.

[Fichier de la stack racine](../../../assets/hermes-agent/profil-narragora/narragora-stack/docker-compose.yml){: download="docker-compose.yml" }
