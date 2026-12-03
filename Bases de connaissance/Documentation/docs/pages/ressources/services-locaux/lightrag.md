# LightRAG : la consultation de la connaissance

LightRAG est la **consultation de la connaissance documentaire** de Narragora. Le service indexe les corpus et répond aux questions en citant les documents sources. [Hindsight](hindsight.md) est la mémoire long terme de l'agent, [Qdrant](#qdrant-lindex-vectoriel) l'index vectoriel de ses instances. Le déploiement et le paramétrage de la stack vivent sur [La stack Narragora](docker-compose/narragora.md), le gestuel de gestion du service dans [LightRAG](../hermes-agent/profil-narragora/skills/stack-docker/lightrag.md) de la section Stack docker.

## Présentation

LightRAG est un moteur de *retrieval-augmented generation* (RAG). Chaque document ingéré est découpé, indexé et relié dans un graphe d'entités et de relations. À chaque requête, le service retrouve les passages pertinents du corpus et génère une réponse qui cite ses sources. Le corpus ingéré fait foi. LightRAG ne répond que depuis les documents réellement ingérés. Un texte absent du corpus ne peut être ni retrouvé ni cité.

Narragora compte **une instance LightRAG par enquête**, celle de la Documentation comprise, et le corpus de chaque instance vit dans **le dépôt** correspondant :

| Instance | Usage | Corpus | Dépôt |
|---|---|---|---|
| Documentation | la connaissance de Narragora | la documentation de Narragora | le dépôt officiel, dossier `Bibliotheque/RAG/` |
| Enquête | le corpus de l'enquête | le dossier « RAG » de l'enquête | le dépôt de l'enquête, dossier `Bibliotheque/RAG/` |

L'instance de la Documentation gère la connaissance de Narragora lui-même, le corpus documentaire de Narragora, ses pages et sa littérature. L'instance d'une enquête est déployée à la création de cette enquête (voir [Gérer le profil et les enquêtes](../../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md)). Elle gère le corpus qui lui est propre.

C'est la doctrine de la **mutualisation**. Le dossier `Bibliotheque/RAG/` du dépôt porte le corpus mutualisé (dans `data/`, le KV, le graphe et le statut des documents en fichiers JSON versionnés), les variables officielles épinglées (`env/.env.lightrag`) et le gabarit des variables privées (`.env.example`, les clés API du poste ne quittent jamais le poste). Les **vecteurs** ne sont pas mutualisés. Ils vivent dans le [Qdrant](#qdrant-lindex-vectoriel) du poste, un conteneur de la [stack Narragora](docker-compose/narragora.md), chaque corpus isolé par son `WORKSPACE`. Qdrant apporte l'index vectoriel de production, un HNSW persistant. Le stockage natif de LightRAG, NanoVectorDB, tiendrait tout en RAM. Un document importé par un membre, une fois committé et poussé, arrive chez tous déjà indexé, sans que personne repaye l'extraction LLM. Seuls les vecteurs se reconstruisent localement après un pull. Le gestuel complet (pull, reconstruction des vecteurs, import, commit, push, résolution d'un conflit d'ingestion) vit dans le `README.md` du dossier `Bibliotheque/RAG/` du dépôt.

Le dossier vit sous la base « Bibliotheque/ » de la catégorie « Bases de connaissance/ », le moteur n'indexe que les éléments traités par la base, il vit donc dans la base.

Les fichiers du corpus ne se déposent pas dans LightRAG. Ils se déposent dans [Zotero](../services-en-ligne/zotero.md), dans un dossier **« RAG »** de la bibliothèque de groupe, un par instance (celui de la Documentation, ceux de chaque enquête). Chaque fiche porte son texte en pièce jointe. La pièce jointe fait foi. C'est le **fichier réellement ingéré** (`.md`), jamais le PDF binaire (un PDF passe d'abord par la conversion [MinerU](../services-en-ligne/mineru.md)). La nomenclature des fichiers suit le gabarit `Auteur(s) Année - Titre.md`.

Le dossier « RAG » est la **télécommande** du corpus : chaque document y compte **trois états**, pilotés par la présence de l'item dans le dossier et par le tag `narragoRAG` posé sur l'attachment `.md` (jamais sur l'item parent) :

| État | Signal Zotero | Effet dans LightRAG |
|---|---|---|
| **Indexé** | Item présent dans le dossier + tag `narragoRAG` sur l'attachment `.md` | Importé ET indexé, servi dans les requêtes |
| **Importé, non indexé** | Item présent dans le dossier, sans le tag | Désindexation cache-préservé, réactivation quasi gratuite |
| **Désactivé** | Item absent du dossier | Même désindexation cache-préservé, jamais de purge totale |

Le miroir de la synchronisation tient le registre `registre_narragoRAG.json` (un par instance, versionné dans le dépôt), qui mémorise les slugs déjà importés — LightRAG ne conserve pas la source des ingesta texte. Le gestuel complet des trois états vit dans le `README.md` du dossier `Bibliotheque/RAG/` du dépôt.

La synchronisation entre Zotero et une instance est un acte **à la demande**. On demande au profil de synchroniser le corpus de l'enquête avec son instance. Le miroir relit l'état réel du dossier Zotero et de l'instance, importe les nouveaux fichiers, indexe ou désindexe selon le tag `narragoRAG`, désactive ceux qui ont quitté le dossier — toujours en préservant la source et le cache d'extraction LLM — et rend compte. Aucune synchronisation automatique. Le corpus servi ne change que sur commande. La place de LightRAG dans l'architecture complète de Narragora se lit dans la [logique système](../../dispositif/logique-systeme/logique-systeme.md).

## L'instance d'une enquête

Chaque enquête compte **une instance LightRAG**, sur le premier port libre à partir de `9621`, attribué à sa création, aucun port n'étant réservé d'avance, la Documentation comprise. L'instance vit dans la **stack racine du poste** (`~/.narragora/docker-compose.yml`, voir [La stack Narragora](docker-compose/narragora.md)), comme un bloc service profilé au nom de l'enquête (attribut officiel `profiles`). Il n'existe plus de compose ni de dossier de stack par enquête.

Le profil interroge l'API locale de l'instance de l'enquête, `http://127.0.0.1:<port attribué>`, c'est tout. Le périmètre de la session est verrouillé sur le dépôt de l'enquête, `~/.narragora/<nom-enquete>/`.

### Le dépôt de l'enquête

Le dépôt de l'enquête vit directement sous la racine cachée commune, `~/.narragora/<nom-enquete>/`, l'unique emplacement de tout ce qui est Narragora sur le poste :

```text
~/.narragora/<nom-enquete>/    # la racine du dépôt Git de l'enquête
```

Chaque dépôt d'enquête vit directement sous la racine cachée `~/.narragora/`, à côté du clone du dépôt officiel et du clone du template, un par enquête ouverte (arbitrage du 03/12/26, la racine est plate). Le dossier porte le dépôt Git et le corpus, il ne porte plus aucune stack. Les secrets de l'enquête restent hors du dépôt GitHub, le `.env` privé vit dans le dossier `Bibliotheque/RAG/` du dépôt, couvert par le `.gitignore` du template.

La doctrine n'est pas rétroactive, les enquêtes ouvertes avant la passe gardent leur arborescence de corpus d'origine. Le dépôt know-how-4c garde son corpus dans le dossier `RAG/` à la racine de son clone.

### Le bloc service profilé

| Service | Image | Rôle |
|---|---|---|
| `lightrag-<nom-enquete>` | `ghcr.io/hkuds/lightrag` (épinglé `v1.5.8`) | L'instance LightRAG de l'enquête, API locale sur le port attribué à la création, démarrée par `docker compose --profile <nom-enquete> up -d` |

Le bloc vit dans le compose racine, étiqueté `profiles: [<nom-enquete>]`. Un `docker compose down` nu ne touche pas les services profilés, les services mutualisés du poste ne s'arrêtent jamais avec une enquête. Le service ne porte pas de nom de conteneur figé, le compose le nomme depuis son projet.

Le service monte le dossier `Bibliotheque/RAG/` du dépôt de l'enquête par bind mount, le corpus mutualisé ne vit jamais dans la stack. Le KV, le graphe et le statut des documents voyagent dans `data/`, versionnés dans le dépôt. Les vecteurs, eux, vivent dans le [Qdrant](#qdrant-lindex-vectoriel) mutualisé du poste (`qdrant/qdrant`, épinglé `v1.20.2`, voir [La stack Narragora](docker-compose/narragora.md)). Le service joint le Qdrant par le réseau `narragora_commun` de la stack racine, l'URL `http://qdrant:6333` vue du conteneur étant épinglée dans `env/.env.lightrag` du dépôt.

### Les variables de l'instance

**Les variables officielles** de l'instance (backends de stockage, URL de Qdrant, embedding épinglé) vivent dans `Bibliotheque/RAG/env/.env.lightrag` du dépôt de l'enquête, versionnées, sans secret. Le service les charge par `env_file`.

**Les variables privées du poste** vivent dans le `.env` du dossier `Bibliotheque/RAG/` du dépôt (le `WORKSPACE` propre à l'enquête, l'identifiant `ZOTERO_GROUP_ID` de sa bibliothèque de groupe, la clé `LIGHTRAG_API_KEY` — facultative, une instance sans clé ni comptes tourne en accès invité, sa webui s'ouvre sans login —, les clés du LLM et de l'embedding), couvert par le `.gitignore` du template du dépôt. Aucune n'est versionnée. Le port attribué est le premier libre à partir de `9621`, attribué à la création, aucun port n'est réservé d'avance, il vit littéralement dans le bloc service du compose racine.

### Qui déploie

C'est le profil qui déploie l'instance à la création de l'enquête, juste après la création ou le ralliement du dépôt (voir [Gérer le profil et les enquêtes](../../ressources/hermes-agent/profil-narragora/skills/gerer-les-profils.md)). Il ajoute le bloc service profilé au compose, attribue le port, puis démarre par `docker compose --profile <nom-enquete> up -d`. La stack du poste est alors déjà en place, le Qdrant mutualisé et le réseau `narragora_commun` existent.

### Vérifier l'instance

L'instance expose sa probe de santé sur son port attribué :

```bash
curl -s http://127.0.0.1:<port attribué>/health          # LightRAG (enquête)
```

Pour l'état du service dans la stack du poste, depuis le profil :

```bash
docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> ps        # état du service
docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> logs -f   # suivre les journaux
```

### Le gabarit du bloc service

Le bloc service profilé vit en exemple commenté dans le fichier de la stack racine, versionné dans le dépôt :

```text
Hermes Agent/profil-narragora/narragora-stack/docker-compose.yml
```

C'est lui que le profil recopie et adapte à la création de l'enquête, le compose déployé divergeant du gabarit à chaque création (état assumé, l'audit du poste vérifie les blocs attendus par enquête ouverte, pas la comparaison au gabarit). Le lien de téléchargement du fichier vit sur [La stack Narragora](docker-compose/narragora.md).

??? note "Alternatives potentielles"

    D'autres compositions (une instance installée et réglée à la main par l'humain) pourraient porter l'instance LightRAG de l'enquête. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur le bloc profilé de la stack racine, seul déploiement fourni et testé.

## Le paramétrage du RAG

Les paramètres se lisent en deux temps. **L'ingestion** est épinglée dans `env/.env.lightrag` du dépôt, versionnée, commune à tous les postes (voir [Les variables de l'instance](#les-variables-de-linstance)). **Le retrieval** suit les défauts du serveur (image `v1.5.8`), aucun paramètre de requête n'est surchargé — les valeurs ci-dessous sont les valeurs effectives.

### Ingestion

Les valeurs d'ingestion sont épinglées dans `env/.env.lightrag` : chaque paramètre, sa valeur et son rôle se lisent dans [Les variables de l'instance](#les-variables-de-linstance), l'information y vit une seule fois.

### Retrieval

| Paramètre | Valeur (défaut serveur `v1.5.8`) | Rôle |
|---|---|---|
| `mode` | `mix` | Requête combinant recherche locale, globale et naïve du corpus |
| `top_k` | `40` | Entités retenues (mode local) ou relations (mode global) |
| `chunk_top_k` | `20` | Chunks de texte servis par la requête |
| `max_entity_tokens` | `6000` | Budget de tokens alloué au contexte des entités |
| `max_relation_tokens` | `8000` | Budget de tokens alloué au contexte des relations |
| `max_total_tokens` | `30000` | Budget total de la requête (entités + relations + chunks + prompt système) |
| Reranker | **aucun** | `enable_rerank` vaut `true` par défaut mais aucun modèle de rerank n'est configuré, le reranking n'a pas lieu |
| Mots-clés `hl`/`ll` | générés par le LLM | Sauf à passer des listes explicites dans la requête |
| `conversation_history` | contexte LLM seul | L'historique nourrit la réponse, jamais le retrieval |
| LLM de réponse | le même que l'extraction (`LLM_MODEL` du poste) | La réponse générée cite le corpus retrouvé |

Les valeurs de retrieval se vérifient à la source : elles sont les défauts du serveur `v1.5.8` (constantes `DEFAULT_TOP_K`, `DEFAULT_MAX_TOTAL_TOKENS`, etc. du code source), et aucun fichier `env` du dépôt ne les surcharge.

## Installation & vérification

Rien à installer à la main. Les instances LightRAG, à commencer par celle de la documentation, tournent en Docker, sur le poste, dans la [stack racine du poste](docker-compose/narragora.md) déployée à l'installation, les instances d'enquête comme blocs profilés de cette même stack, déployés à la création. Le gestuel complet de vérification vit sur [La stack Narragora](docker-compose/narragora.md#5-verifier-la-stack), la probe propre au service :

```bash
curl -s http://127.0.0.1:9621/health
```

## Alternatives potentielles

D'autres moteurs RAG à graphe de connaissances (ex. Microsoft GraphRAG, LlamaIndex) pourraient indexer les corpus. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur LightRAG, seul service testé et intégré.

## Qdrant : l'index vectoriel

Qdrant est l'**index vectoriel** des instances LightRAG. Le service stocke et retrouve les vecteurs d'embedding des corpus, pour le compte des instances décrites plus haut.

### Présentation

Qdrant est une base de données vectorielle auto-hébergée, un conteneur de la [stack Narragora](docker-compose/narragora.md) (`qdrant/qdrant`, épinglé `v1.20.2`), déployé à l'installation du poste. Il apporte l'index vectoriel de production, un HNSW persistant sur disque. Le stockage natif de LightRAG, NanoVectorDB, tiendrait tout en RAM, Qdrant le remplace.

Aucun profil n'interroge Qdrant directement. Le service est un outil interne de la stack, joint par les instances LightRAG du poste, l'instance Documentation comme les blocs profilés des enquêtes, par le nom de service `qdrant` sur le réseau `narragora_commun` (l'URL `http://qdrant:6333` vue du conteneur). Son API locale répond sur `127.0.0.1:6333`, pour la probe et l'inspection du poste.

Chaque instance isole ses vecteurs par son `WORKSPACE`. Qdrant porte les vecteurs de **toutes les instances** du poste, les corpus ne se mélangent pas, et les vecteurs ne sont pas mutualisés. Seuls le KV, le graphe et le statut des documents voyagent dans le dépôt, la reconstruction des vecteurs se fait localement après un pull.

### Installation & vérification

Rien à installer à la main. Qdrant est déployé **avec le reste de la stack** à l'installation du poste, service après service. Une fois la stack démarrée, le service est prêt, aucune validation n'est attendue de votre part. Le gestuel complet de vérification vit sur [La stack Narragora](docker-compose/narragora.md#5-verifier-la-stack), la probe propre au service :

```bash
curl -s http://127.0.0.1:6333/readyz
```

??? note "Alternatives potentielles"

    D'autres bases vectorielles (ex. Milvus, Weaviate, pgvector seul) pourraient porter les vecteurs. Elles ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Qdrant, seul service testé et intégré.
