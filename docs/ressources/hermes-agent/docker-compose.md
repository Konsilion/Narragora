# La stack Docker de Narragora

Les services locaux de Narragora (Hindsight, LightRAG, Crawl4ai) tournent dans **une seule stack Docker**, sur le poste. Elle est déployée par le profil Enquête à l'installation (voir [Profils & services](profils-install.md)), chaque service gardant sa page d'installation propre ([Hindsight](hindsight-install.md), [LightRAG](lightrag-install.md), [Crawl4ai](crawl4ai.md)). Celle-ci est la référence unique de la structure de la stack et de la gestion des variables.

## 1. Le dossier de la stack

La stack vit dans un dossier unique, `~/narragora/` :

```text
~/narragora/
├── docker-compose.yml     # le compose unique des trois services
├── .env                   # variables utilisateur (clés API, réglages LLM), jamais versionné
├── .env.example           # gabarit des variables utilisateur, versionné et complété au déploiement
└── env/                   # variables officielles de chaque service
    ├── .env.hindsight
    ├── .env.lightrag
    └── .env.crawl4ai
```

Le `docker-compose.yml` est rédigé par l'agent à partir des modèles officiels de chaque service (compose `external-pg` de [Hindsight](https://github.com/vectorize-io/hindsight){: target="_blank"}, [image officielle LightRAG](https://ghcr.io/hkuds/lightrag){: target="_blank"}, image officielle `unclecode/crawl4ai`). Il démarre cinq conteneurs :

| Conteneur | Image | Rôle |
|---|---|---|
| `hindsight-db` | `pgvector/pgvector:pg18` | La base de données des souvenirs (vecteurs et entités) |
| `hindsight-app` | `ghcr.io/vectorize-io/hindsight` | Le serveur mémoire, API locale sur `127.0.0.1:8888` |
| `lightrag` | `ghcr.io/hkuds/lightrag` | Le serveur LightRAG, API locale sur `127.0.0.1:9621` |
| `lightrag-postgres` | `pgvector/pgvector:pg18` | La base du corpus (documents, index vectoriels, graphe) |
| `crawl4ai` | `unclecode/crawl4ai` | Le serveur de crawling, port `11235`, démarré à la demande |

Deux doctrines de Narragora s'y reflètent. Crawl4ai est déclaré sous un **profil Docker Compose** (`crawl4ai`) : le conteneur n'existe pas tant que le profil n'est pas invoqué, ce qui tient la doctrine de l'installation à la demande (première vague d'enquête). LightRAG compte **une instance par corpus** (voir [LightRAG](lightrag.md)) : seul le bloc de l'instance Documentation est présent dans le compose initial, chaque enquête ouverte ajoute son bloc service (même image, même dossier `env/`, port et base distincts).

## 2. Les deux couches de variables

Les variables de la stack se répartissent en deux couches, selon qui les détient.

**Les variables officielles** (celles du service, ports, stockage, réglages propres à l'outil) vivent dans le dossier `env/`, un fichier par service. Chaque service du compose les charge par la clause `env_file`. Ces fichiers sont tenus par l'agent aux valeurs du modèle officiel, ils ne portent aucun secret.

**Les variables utilisateur** (clés API, fournisseur LLM, modèle, tout ce qui dépend du poste et de son titulaire) vivent dans le fichier `.env` à la racine de la stack. Docker Compose le lit automatiquement pour l'interpolation `${...}` dans le compose. Le `.env.example` en est le gabarit, complété au déploiement puis copié en `.env` (droits d'accès restreints). Un même réglage utilisateur sert plusieurs services sans duplication, par exemple la clé du LLM appelé par Hindsight pour la consolidation et par LightRAG pour l'extraction.

Les deux couches se raccordent dans la clause `environment` de chaque service, qui référence les variables utilisateur interpolées depuis `.env`. La priorité officielle de Docker Compose s'applique, la clause `environment` l'emporte sur `env_file` : la valeur utilisateur écrase le défaut officiel, sans rien dupliquer dans les fichiers du dossier `env/`.

## 3. Piloter la stack

```bash
docker compose -f ~/narragora/docker-compose.yml ps        # état des conteneurs
docker compose -f ~/narragora/docker-compose.yml up -d     # démarrer les services
docker compose -f ~/narragora/docker-compose.yml logs -f   # suivre les journaux
docker compose --profile crawl4ai up -d                    # démarrer Crawl4ai à la demande
```

Les vérifications propres à chaque service (probe `/health`, branchement dans Hermes) restent dans chaque page d'installation ([Hindsight](hindsight-install.md), [LightRAG](lightrag-install.md), [Crawl4ai](crawl4ai.md)).
