# LightRAG : la gestion de la connaissance

LightRAG est la **gestion de la connaissance documentaire** de Narragora. Le service indexe les corpus et répond aux questions en citant les documents sources. [Hindsight](hindsight.md) est la mémoire long terme de l'agent. Le déploiement et le paramétrage de la stack vivent sur [Docker compose](docker-compose.md).

## Présentation

LightRAG est un moteur de *retrieval-augmented generation* (RAG). Chaque document ingéré est découpé, indexé et relié dans un graphe d'entités et de relations. À chaque requête, le service retrouve les passages pertinents du corpus et génère une réponse qui cite ses sources. Le corpus ingéré fait foi. LightRAG ne répond que depuis les documents réellement ingérés. Un texte absent du corpus ne peut être ni retrouvé ni cité.

Narragora compte **une instance LightRAG par corpus**, déployée sur le poste :

| Instance | Corpus |
|---|---|
| Documentation | la documentation de Narragora |
| Enquête | le dossier « Corpus LightRAG » de chaque enquête |

L'instance de la Documentation gère la connaissance de Narragora lui-même, le corpus documentaire de Narragora, ses pages et sa littérature. L'instance d'une enquête est déployée à l'ouverture de cette enquête. Elle gère le corpus qui lui est propre.

Les fichiers à indexer ne se déposent pas dans LightRAG. Ils se déposent dans [Zotero](../services-en-ligne/zotero.md), dans un dossier **« Corpus LightRAG »**, un par instance (celui de la Documentation, ceux de chaque enquête). Chaque fiche porte son texte en pièce jointe. La pièce jointe fait foi. C'est le **fichier réellement ingéré** (`.md`), jamais le PDF binaire (un PDF passe d'abord par la conversion [MinerU](../services-en-ligne/mineru.md)). La nomenclature des fichiers suit le gabarit `Auteur(s) Année - Titre.md`.

La synchronisation entre Zotero et une instance est un acte **à la demande**. On demande au profil de synchroniser son corpus avec son instance. L'agent compare le dossier Zotero et le contenu de l'instance, ingère les nouveaux fichiers, retire ceux qui ont été retirés, et rend compte. Aucune synchronisation automatique. Le corpus ingéré ne change que sur commande. La place de LightRAG dans l'architecture complète de Narragora se lit dans la [logique système](../../dispositif/logique-systeme/logique-systeme.md).

## Installation & vérification

Rien à installer à la main. Les instances LightRAG, à commencer par celle de la documentation, tournent en Docker, sur le poste, dans la [stack Docker unique de Narragora](docker-compose.md) déployée par le profil Enquête à l'installation. Le gestuel complet de vérification vit sur [Docker compose](docker-compose.md#4-verifier-les-services), la probe propre au service :

```bash
curl -s http://127.0.0.1:9621/health
```

## Alternatives potentielles

D'autres moteurs RAG à graphe de connaissances (ex. Microsoft GraphRAG, LlamaIndex) pourraient indexer les corpus. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur LightRAG, seul service testé et intégré.
