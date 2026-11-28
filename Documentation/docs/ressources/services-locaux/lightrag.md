# LightRAG : la gestion de la connaissance

LightRAG est la **gestion de la connaissance documentaire** de Narragora. Le service indexe les corpus et répond aux questions en citant les documents sources. [Hindsight](hindsight.md) est la mémoire long terme de l'agent. Le déploiement et le paramétrage de la stack racine vivent sur [Docker compose – Narragora](docker-compose/narragora.md), le bloc profilé d'une instance d'enquête sur [Docker compose – Enquêteur](docker-compose/enqueteur.md).

## Présentation

LightRAG est un moteur de *retrieval-augmented generation* (RAG). Chaque document ingéré est découpé, indexé et relié dans un graphe d'entités et de relations. À chaque requête, le service retrouve les passages pertinents du corpus et génère une réponse qui cite ses sources. Le corpus ingéré fait foi. LightRAG ne répond que depuis les documents réellement ingérés. Un texte absent du corpus ne peut être ni retrouvé ni cité.

Narragora compte une **instance LightRAG par profil**, et le corpus de chaque instance vit dans **le dépôt** correspondant :

| Instance | Profil | Corpus | Dépôt |
|---|---|---|---|
| Documentation | le profil Narragora | la documentation de Narragora | le dépôt officiel, dossier `RAG/` |
| Enquête | un profil Enquête | le dossier « Corpus LightRAG » de l'enquête | le dépôt de l'enquête, dossier `RAG/` |

L'instance de la Documentation gère la connaissance de Narragora lui-même, le corpus documentaire de Narragora, ses pages et sa littérature. L'instance d'une enquête est déployée à l'ouverture de cette enquête (voir [Ouvrir une enquête](../hermes-agent/profils-enquete/ouvrir-enquete.md)). Elle gère le corpus qui lui est propre.

C'est la doctrine de la **mutualisation**. Le dossier `RAG/` du dépôt porte le corpus mutualisé (dans `data/`, le KV, le graphe et le statut des documents en fichiers JSON versionnés), les variables officielles épinglées (`env/.env.lightrag`) et le gabarit des variables privées (`.env.example`, les clés API du poste ne quittent jamais le poste). Les **vecteurs** ne sont pas mutualisés. Ils vivent dans le Qdrant du poste, un conteneur de la [stack du profil Narragora](docker-compose/narragora.md), chaque corpus isolé par son `WORKSPACE`. Qdrant apporte l'index vectoriel de production, un HNSW persistant. Le stockage natif de LightRAG, NanoVectorDB, tiendrait tout en RAM. Un document importé par un membre, une fois committé et poussé, arrive chez tous déjà indexé, sans que personne repaye l'extraction LLM. Seuls les vecteurs se reconstruisent localement après un pull. Le gestuel complet (pull, reconstruction des vecteurs, import, commit, push, résolution d'un conflit d'ingestion) vit dans le `README.md` du dossier `RAG/` du dépôt.

Les fichiers à indexer ne se déposent pas dans LightRAG. Ils se déposent dans [Zotero](../services-en-ligne/zotero.md), dans un dossier **« Corpus LightRAG »**, un par instance (celui de la Documentation, ceux de chaque enquête). Chaque fiche porte son texte en pièce jointe. La pièce jointe fait foi. C'est le **fichier réellement ingéré** (`.md`), jamais le PDF binaire (un PDF passe d'abord par la conversion [MinerU](../services-en-ligne/mineru.md)). La nomenclature des fichiers suit le gabarit `Auteur(s) Année - Titre.md`.

La synchronisation entre Zotero et une instance est un acte **à la demande**. On demande au profil de synchroniser son corpus avec son instance. L'agent compare le dossier Zotero et le contenu de l'instance, ingère les nouveaux fichiers, retire ceux qui ont été retirés, et rend compte. Aucune synchronisation automatique. Le corpus ingéré ne change que sur commande. La place de LightRAG dans l'architecture complète de Narragora se lit dans la [logique système](../../dispositif/logique-systeme/logique-systeme.md).

## Installation & vérification

Rien à installer à la main. Les instances LightRAG, à commencer par celle de la documentation, tournent en Docker, sur le poste, dans la [stack racine du profil Narragora](docker-compose/narragora.md) déployée à l'installation, les instances d'enquête comme blocs profilés de cette même stack, déployés à l'ouverture (voir [Enquêteur](docker-compose/enqueteur.md)). Le gestuel complet de vérification vit sur [Docker compose – Narragora](docker-compose/narragora.md#5-verifier-la-stack), la probe propre au service :

```bash
curl -s http://127.0.0.1:9621/health
```

## Alternatives potentielles

D'autres moteurs RAG à graphe de connaissances (ex. Microsoft GraphRAG, LlamaIndex) pourraient indexer les corpus. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur LightRAG, seul service testé et intégré.
