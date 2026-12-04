---
title: La stack Narragora
---

# La stack Narragora

La **stack Narragora** est le socle Docker du poste. Elle porte **les services mutualisés du poste** (Hindsight et sa base, Qdrant, Crawl4AI), **l'instance LightRAG de la Documentation** et les **blocs profilés des enquêtes**. Chaque service compte sa page propre dans la sous-section **Services locaux** ([Hindsight](../hindsight.md), [LightRAG](../lightrag.md) (Qdrant y vit en section), [Crawl4AI](../crawl4ai.md)), cette page ne porte que la stack elle-même et son paramétrage. Elle est déployée une fois à l'installation, par le profil (voir [Hermes Desktop, §3](../../../installation/hermes.md#3-lancer-linstallation-de-narragora)).

## 1. Le dossier de la stack

La stack vit dans le dossier caché `~/.narragora/`, l'unique emplacement de tout ce qui est Narragora sur le poste :

```text
~/.narragora/
├── narragora/            # le clone du dépôt officiel (documentation, profil, corpus LightRAG de la Documentation)
├── narragora-enquete/    # le clone permanent du template officiel des enquêtes (Konsilion/narragora-enquete)
├── docker-compose.yml    # la stack racine du poste, services mutualisés et blocs profilés d'enquête
├── .env                  # variables privées du poste (mots de passe, clés API), jamais versionné
├── .env.example          # gabarit des variables privées, versionné et complété au déploiement
└── <nom-enquete>/        # les dépôts Git des enquêtes du poste, directement sous la racine (voir LightRAG)
```

Le dossier est caché (le point initial du nom), la stack y est à l'abri des manipulations accidentelles, le gestuel de déploiement appartenant au profil. La racine est plate (arbitrage du 03/12/26, tout dépôt vit directement sous la racine). Le clone du dépôt officiel vit dans `narragora/`, il porte la documentation, le profil installable et le dossier `Bibliotheque/RAG/` du corpus de la Documentation, monté par la stack. Le template officiel des enquêtes vit dans son clone permanent `narragora-enquete/`, homonyme du dépôt en ligne. Les dépôts Git des enquêtes clonent directement sous la racine, un par enquête ouverte, décrits avec leur instance LightRAG (voir [LightRAG](../lightrag.md)).

## 2. Les quatre conteneurs mutualisés, plus l'instance Documentation

Le `docker-compose.yml` est rédigé par l'agent à partir des modèles officiels de chaque service (compose `external-pg` de [Hindsight](https://github.com/vectorize-io/hindsight){: target="_blank"}, [image officielle LightRAG](https://ghcr.io/hkuds/lightrag){: target="_blank"}, images officielles `qdrant/qdrant` et `unclecode/crawl4ai`), aux versions épinglées. Il démarre cinq conteneurs, aucun ne porte de nom figé, le compose les nomme depuis son projet (`narragora-hindsight-db-1`, `narragora-hindsight-1`, et ainsi de suite) :

| Service | Image | Rôle | Page |
|---|---|---|---|
| `hindsight-db` | `pgvector/pgvector:pg18` | La base des souvenirs (vecteurs et entités) | [Hindsight](../hindsight.md) |
| `hindsight` | `ghcr.io/vectorize-io/hindsight` (épinglé `1.3.0`) | Le serveur mémoire, API locale sur `127.0.0.1:8888` (8888 par défaut, premier port libre suivant si le poste a déjà son Hindsight, voir ci-dessous) | [Hindsight](../hindsight.md) |
| `lightrag` | `ghcr.io/hkuds/lightrag` (épinglé `v1.5.8`) | L'instance LightRAG de la Documentation, API locale sur `127.0.0.1:9621`, corpus monté depuis le dépôt | [LightRAG](../lightrag.md) |
| `qdrant` | `qdrant/qdrant` (épinglé `v1.20.2`) | L'index vectoriel de production du poste, API locale sur `127.0.0.1:6333` | [LightRAG, section Qdrant](../lightrag.md#qdrant-lindex-vectoriel) |
| `crawl4ai` | `unclecode/crawl4ai` (épinglé `0.9.6`) | Le serveur de crawling, port `11235` | [Crawl4AI](../crawl4ai.md) |

Les conteneurs ne portent pas de noms figés, un conteneur homonyme d'un autre projet du poste (un Hindsight déjà installé pour un autre usage, par exemple) ne peut donc pas bloquer le déploiement. Les services restent joignables par leur nom de service sur le réseau du compose (`hindsight-db:5432`, `qdrant:6333`).

Les règles d'accès sont uniformes, toutes les API n'écoutent que sur `127.0.0.1` (poste seul). Hindsight et sa base portent les mémoires du **profil unique** du poste, une seule banque mémoire `hermes-narragora` (voir [Hindsight](../hindsight.md)). Qdrant porte les vecteurs de **toutes les instances LightRAG** du poste, l'instance Documentation de cette stack et celles des enquêtes, chacune isolée par son `WORKSPACE` (voir [LightRAG](../lightrag.md) et sa [section Qdrant](../lightrag.md#qdrant-lindex-vectoriel)).

**Le port de Hindsight suit le poste.** L'API de Hindsight répond par défaut sur `127.0.0.1:8888`. Si un autre Hindsight tourne déjà sur ce port (un poste déjà équipé d'une instance antérieure), le déploiement retient **le premier port libre suivant** (8889, puis 8890, et ainsi de suite), porté par la variable `HINDSIGHT_PORT` du `.env` de la stack, lue par le compose. Son interface web (le Control Plane) suit la même règle, portée par `HINDSIGHT_CP_PORT` (9999 par défaut, premier port libre suivant sinon). Hermes pointe alors sur les ports retenus, et toutes les probes et consignes de la documentation valent pour le port de l'API retenu.

Le réseau Docker `narragora_commun` est créé par cette stack. Les blocs profilés des enquêtes y joignent le Qdrant mutualisé par le nom de service `qdrant`, sans le dupliquer (voir [LightRAG](../lightrag.md)).

L'instance Documentation monte le dossier `Bibliotheque/RAG/` du dépôt officiel par bind mount, le corpus mutualisé ne vit jamais dans la stack, c'est la doctrine du dossier `Bibliotheque/RAG/` du dépôt (voir [LightRAG](../lightrag.md)).

## 3. Les deux couches de variables

**Les variables officielles** (celles du service, ports, stockage, réglages propres à l'outil, sans secret) des services light vivent dans le dossier `env/` du dépôt pour LightRAG, ou directement dans le compose pour les services mutualisés. L'instance Documentation charge `env/.env.lightrag` par la clause `env_file`, versionné dans le dépôt, sans secret.

**Les variables privées du poste** (mots de passe, clés API, `WORKSPACE`, `LIGHTRAG_API_KEY`) vivent dans le `.env` à la racine de la stack et dans le `.env` du dossier `Bibliotheque/RAG/` du dépôt, jamais versionnés. Docker Compose lit le `.env` pour l'interpolation `${...}`. Le `.env.example` en est le gabarit, complété au déploiement puis copié en `.env` (droits d'accès restreints).

Les lignes LLM de ces `.env` (le LLM d'Hindsight, le LLM et l'embedding des instances LightRAG) ne se règlent pas à la main : elles s'appliquent par `llm-config.py` depuis le `narragora-config.yaml` du dépôt concerné — celui du dépôt officiel pour la Documentation, celui de son dépôt pour une enquête ; le mécanisme vit sur [Fournisseur LLM](../../services-en-ligne/fournisseur-llm.md).

## 4. Qui déploie, dans quel ordre

C'est le profil qui déploie cette stack à l'installation, service après service, en suivant cette documentation (le récap de chaque service, avec son pilote, voir [Outils & usages](../../../installation/logiciels.md)) :

1. Il déploie **la stack du poste** avec Hindsight, la mémoire long terme (voir [Hindsight](../hindsight.md)), puis crée la banque mémoire du profil, `hermes-narragora` (voir [Hindsight](../hindsight.md)).
2. Il y déploie **l'instance LightRAG de la Documentation**, la consultation de la connaissance, et son Qdrant (voir [LightRAG](../lightrag.md)).
3. Il y déploie **Crawl4AI**, le crawling du web (voir [Crawl4AI](../crawl4ai.md)).
4. Il branche les **services en ligne**, les clés API prenant place dans le `.env` de Hermes (voir [Fournisseur LLM](../../services-en-ligne/fournisseur-llm.md), première page du branchement des services).

Le gestuel de gestion de la stack vit dans la page [Gérer la stack](../../hermes-agent/profil-narragora/skills/stack-docker/gerer-la-stack.md) de la section Hermes Agent.

??? note "Alternatives potentielles"

    D'autres configurations de l'agent (un profil vierge, installé et réglé à la main) pourraient piloter l'installation. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur le profil de Narragora, seul profil fourni et testé.

Les services locaux peuvent être installés par l'humain. Chaque page de cette section porte ses instructions, rien n'est caché. Il est toutffois recommandé de **confier l'installation au profil**. On lui donne la consigne, il déploie, vérifie et câble l'ensemble, service après service, en suivant cette documentation.

## 5. Vérifier la stack

Chaque service expose une probe de santé sur son API locale. Si le port de Hindsight a été décalé au déploiement (premier port libre suivant 8889, 8890, ...), la probe vaut pour le port retenu :

```bash
curl -s http://localhost:8888/health      # Hindsight (port retenu au déploiement)
curl -s http://127.0.0.1:9621/health     # LightRAG (Documentation)
curl -s http://127.0.0.1:6333/readyz      # Qdrant
curl -s http://localhost:11235/health     # Crawl4AI
```

Pour l'état de la stack elle-même :

```bash
docker compose -f ~/.narragora/docker-compose.yml ps        # état des conteneurs
docker compose -f ~/.narragora/docker-compose.yml up -d     # démarrer les services
docker compose -f ~/.narragora/docker-compose.yml logs -f   # suivre les journaux
```

## 6. Le fichier de la stack

Le fichier complet de la stack vit dans le dépôt, avec le dossier du profil :

```text
Hermes Agent/profil-narragora/narragora-stack/docker-compose.yml
```

C'est lui que le profil déploie à l'installation, adapté à l'API locale du poste. Il porte aussi, en exemple commenté, le bloc service profilé d'une instance d'enquête, que le profil recopie à la création de chaque enquête (voir [LightRAG](../lightrag.md)).

[Fichier de la stack racine](../../../../../Hermes Agent/profil-narragora/narragora-stack/docker-compose.yml){: download="docker-compose.yml" }
