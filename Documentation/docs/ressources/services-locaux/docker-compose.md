# La stack Docker de Narragora

Les services locaux de Narragora (Hindsight, LightRAG, Crawl4ai) tournent dans **une seule stack Docker**, sur le poste. Elle est déployée par le profil Copilot à l'installation, service après service. Cette page est le point d'entrée unique de la stack et de son paramétrage, chaque service gardant sa page de présentation propre ([Hindsight](hindsight.md), [LightRAG](lightrag.md), [Crawl4ai](crawl4ai.md)).

## 1. Le dossier de la stack

La stack vit dans un dossier unique, `~/.narragora/` :

```text
~/.narragora/
├── docker-compose.yml     # le compose unique des trois services
├── .env                   # variables utilisateur (clés API, réglages LLM), jamais versionné
├── .env.example           # gabarit des variables utilisateur, versionné et complété au déploiement
└── env/                   # variables officielles des services stateful du poste
    ├── .env.hindsight
    └── .env.crawl4ai
```

Le dossier est caché (le point initial du nom), la stack y est à l'abri des manipulations accidentelles, le gestuel de déploiement appartenant au profil Copilot. Le corpus d'une instance LightRAG ne vit pas dans la stack, il vit dans **le dépôt** (le dossier `LightRAG/` du clone local, voir plus bas). La stack y accède par bind mount, le chemin du clone de chaque instance étant porté par une variable du `.env` de la stack (`LIGHTRAG_DOCUMENT`, et son équivalent par enquête à l'ouverture d'un fork).

Le `docker-compose.yml` est rédigé par l'agent à partir des modèles officiels de chaque service (compose `external-pg` de [Hindsight](https://github.com/vectorize-io/hindsight){: target="_blank"}, [image officielle LightRAG](https://ghcr.io/hkuds/lightrag){: target="_blank"}, image officielle `qdrant/qdrant`, image officielle `unclecode/crawl4ai`). Il démarre cinq conteneurs :

| Conteneur | Image | Rôle |
|---|---|---|
| `hindsight-db` | `pgvector/pgvector:pg18` | La base de données des souvenirs (vecteurs et entités) |
| `hindsight-app` | `ghcr.io/vectorize-io/hindsight` | Le serveur mémoire, API locale sur `127.0.0.1:8888` |
| `lightrag` | `ghcr.io/hkuds/lightrag` | Le serveur LightRAG, API locale sur `127.0.0.1:9621`, corpus monté depuis le dépôt |
| `qdrant` | `qdrant/qdrant` (version épinglée `v1.20.2`) | L'index vectoriel de production du poste, API locale sur `127.0.0.1:6333` |
| `crawl4ai` | `unclecode/crawl4ai` | Le serveur de crawling, port `11235`, démarré avec la stack |

Une doctrine de Narragora s'y reflète. LightRAG compte **une instance par corpus** (voir [LightRAG](lightrag.md)). Seul le bloc de l'instance Documentation est présent dans le compose initial, chaque enquête ouverte ajoute son bloc service (même image, même mécanique de montage du dossier `LightRAG/` de son dépôt, port distinct).

Chaque bloc service LightRAG monte le dossier `LightRAG/` du dépôt correspondant :

```text
<clone du dépôt>/LightRAG/
├── data/                  # le corpus mutualisé (documents, graphe d'entités, statut d'indexation), versionné
├── env/.env.lightrag     # variables officielles de l'instance, épinglées, versionnées, zéro secret
├── .env.example           # gabarit des variables privées du poste, copié en .env local, jamais versionné
└── README.md              # le gestuel de mutualisation du corpus
```

Le conteneur charge `env/.env.lightrag` par `env_file` et monte `data/` en bind mount. Le KV, le graphe d'entités et le statut d'indexation y vivent en fichiers JSON versionnés. Les **vecteurs**, eux, ne sont pas mutualisés, ils vivent dans le conteneur Qdrant du poste, chaque instance isolée par son `WORKSPACE` (la variable officielle d'isolation, `documentation` pour ce dépôt, `enquête-<nom>` dans un fork, portée par le `.env` du poste). L'index Qdrant, HNSW persistant, ne charge pas le corpus en RAM comme le stockage natif, c'est le niveau production.

C'est la doctrine de la **mutualisation** : un document importé par un membre du dépôt, une fois committé et poussé, arrive chez tous avec son graphe et ses chunks, sans que personne repaye l'extraction LLM. Seuls les vecteurs se reconstruisent localement, avec l'outil officiel `lightrag-rebuild-vdb` lancé après un pull (le gestuel complet vit dans le `README.md` du dossier `LightRAG/`). Les réglages qui définissent l'identité du corpus (embedding, dimensions, taille de chunk) sont épinglés dans `env/.env.lightrag`, versionné, pour que l'index partagé reste cohérent d'un poste à l'autre.

## 2. Les deux couches de variables

Les variables de la stack se répartissent en deux couches, selon qui les détient.

**Les variables officielles** (celles du service, ports, stockage, réglages propres à l'outil) vivent dans le dossier `env/`, un fichier par service. Chaque service du compose les charge par la clause `env_file`. Ces fichiers sont tenus par l'agent aux valeurs du modèle officiel, ils ne portent aucun secret.

**Les variables utilisateur** (clés API, fournisseur LLM, modèle, tout ce qui dépend du poste et de son titulaire) vivent dans le fichier `.env` à la racine de la stack. Docker Compose le lit automatiquement pour l'interpolation `${...}` dans le compose. Le `.env.example` en est le gabarit, complété au déploiement puis copié en `.env` (droits d'accès restreints). Un même réglage utilisateur sert plusieurs services sans duplication, par exemple la clé du LLM appelé par Hindsight pour la consolidation et par LightRAG pour l'extraction.

Les deux couches se raccordent dans la clause `environment` de chaque service, qui référence les variables utilisateur interpolées depuis `.env`. La priorité officielle de Docker Compose s'applique, la clause `environment` l'emporte sur `env_file`. La valeur utilisateur écrase le défaut officiel, sans rien dupliquer dans les fichiers du dossier `env/`.

Le `.env` de Hermes reçoit à son tour des variables de la stack. La clé API du service LightRAG, générée au déploiement, y prend place avec l'adresse de l'API. Ce sont les variables que les profils lisent pour joindre l'instance Documentation de LightRAG :

```bash
LIGHTRAG_API_KEY="cle_generee_au_deploiement"
LIGHTRAG_API_URL="http://127.0.0.1:9621"
```

Un même réglage relie la clé du LLM appelé par **Hindsight pour la consolidation et par LightRAG pour l'extraction**, portée par la section [Fournisseur LLM](../services-en-ligne/fournisseur-llm.md).

Cette clé est celle de l'instance du **dépôt local**, pas une clé partagée entre membres. Elle n'authentifie que les requêtes du poste, chacun génère la sienne dans son `.env` du dossier `LightRAG/`. La mutualisation porte sur le corpus (`data/` versionné), jamais sur les secrets.

## 3. Qui déploie quoi, dans quel ordre

C'est le profil Copilot qui déploie la stack Docker du poste à l'installation, service après service, en suivant cette documentation (le récap de chaque service, avec son pilote, voir [Outils & usages](../../installation/outils.md)) :

1. Il déploie **la stack Docker unique** de Narragora, avec Hindsight, la mémoire long terme (voir [Hindsight](hindsight.md)).
2. Il y déploie **LightRAG**, la gestion de la connaissance (voir [LightRAG](lightrag.md)).
3. Il déploie **Crawl4ai** avec le reste de la stack, le crawling du web (voir [Crawl4ai](crawl4ai.md)).
4. Il branche les **services en ligne**, les clés API prenant place dans le `.env` de Hermes (voir [Brave Search](../services-en-ligne/brave-search.md), première page du branchement des services).

??? note "Alternatives possibles"

    D'autres configurations de l'agent (un profil vierge, installé et réglé à la main) pourraient piloter l'installation. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur les profils de Narragora, seuls profils fournis et testés.

Le détail de chaque profil (le profil Enquête, qui conduit les vagues d'enquête, le profil Copilot, qui déploie la stack et accompagne le travail autour de Narragora) vit dans [Profils Enquête](../hermes-agent/profils-enquete/soul.md) et [Profil Copilot](../hermes-agent/profil-copilot/soul.md).

Les services locaux peuvent être installés par l'humain. Chaque page de cette section porte ses instructions, rien n'est caché. Il est toutefois recommandé de **confier l'installation au profil Copilot**. On lui donne la consigne, il déploie, vérifie et câble l'ensemble, service après service, en suivant cette documentation. Pour lancer l'installation, suivre le prompt de fin de page [Hermes Desktop, §4](../../installation/hermes.md#4-lancer-linstallation-de-narragora).

## 4. Vérifier les services

Chaque service de la stack expose une probe de santé sur son API locale :

```bash
curl -s http://localhost:8888/health                 # Hindsight
curl -s http://127.0.0.1:9621/health                 # LightRAG
curl -s http://127.0.0.1:6333/readyz                 # Qdrant
curl -s http://localhost:11235/health                # Crawl4ai
```

Pour l'état de la stack elle-même :

```bash
docker compose -f ~/.narragora/docker-compose.yml ps        # état des conteneurs
docker compose -f ~/.narragora/docker-compose.yml up -d     # démarrer les services
docker compose -f ~/.narragora/docker-compose.yml logs -f   # suivre les journaux
```
