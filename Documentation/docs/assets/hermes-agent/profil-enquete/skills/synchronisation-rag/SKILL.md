---
name: synchronisation-rag
description: "Use when synchroniser le corpus de l'instance LightRAG avec le dossier Zotero RAG."
---

# Synchroniser le corpus

Skill du domaine LightRAG, appelée par les skills narragora-lightrag et enquete-lightrag. Elle porte la synchronisation entre le dossier « RAG » de la bibliothèque Zotero du profil et le corpus de son instance LightRAG locale. L'instance visée est celle du profil qui l'appelle, l'instance de la Documentation pour le profil Narragora (port 9621), celle de l'enquête pour un profil Enquête (port attribué à l'ouverture de l'enquête).

## Ce que fait l'agent

1. Il rejoue les écarts entre Zotero et LightRAG, un acte à la demande, jamais automatique. Le dossier Zotero « RAG » de la bibliothèque de groupe est la télécommande du corpus, la PRÉSENCE d'une pièce jointe `.md` dans le dossier active le document, la retirer le désactive. Une pièce jointe `.md` fait un document, la pièce jointe fait foi, jamais le PDF binaire (un PDF passe d'abord par la conversion MinerU).
2. Le miroir relit l'état réel des deux côtés puis rejoue les écarts, il est idempotent. À froid, quand les deux côtés sont d'accord, il ne fait rien. Le dossier « RAG » est résolu par nom à chaque exécution, sa clé change d'une bibliothèque à l'autre.
3. La désactivation préserve la source et le cache d'extraction LLM (`delete_file` et `delete_llm_cache` faux), réactiver est quasi gratuit. Le DELETE et la réactivation sont asynchrones, le script poller jusqu'à purge ou réapparition réelle, ne pas couper ce polling.

## La procédure de synchronisation

1. Relire l'état du dépôt avant tout, `git pull --rebase` depuis sa racine (le gestuel de mutualisation complet vit dans le `README.md` du dossier `RAG/` du dépôt).

2. Lancer le miroir de cette skill, à sec puis en sync, sur le port de l'instance (le défaut est 9621, l'instance de la Documentation) :

```bash
python3 skills/synchronisation-rag/scripts/miroir.py --port <port>   # dry-run, rien n'est écrit
python3 skills/synchronisation-rag/scripts/miroir.py sync --port <port>
```

3. Le script lit la bibliothèque dans l'environnement du profil (`ZOTERO_GROUP_ID`, `ZOTERO_API_KEY`), la clé de l'instance dans `RAG/.env` du dépôt (`LIGHTRAG_API_KEY`), et résout le dossier « RAG » par nom à chaque exécution.

4. Committer l'état du corpus (`git add RAG/`), puis pousser. Le corpus versionné est la base partagée, la communauté hérite de l'index sans repayer l'extraction LLM. Le professionnel décide des moments de commit et de push, l'agent rend compte.

5. Si le pull a amené du corpus, les vecteurs du poste sont à reconstruire par l'outil officiel `lightrag-rebuild-vdb` (service LightRAG arrêté, le gestuel vit dans le `README.md` du dossier `RAG/`). Le profil Enquête ne pilote jamais Docker, l'arrêt et la relance du service passent par le profil Narragora.

6. En cas de conflit d'ingestion (deux membres ont importé en parallèle), le merge de l'index ne se fait pas proprement, c'est permis. L'état qui n'a pas été retenu au merge se réimporte depuis ses sources, la reconstruction des vecteurs suit le merge.

## La surveillance de l'instance

Pour une surveillance de l'instance, un job cron Hermes `no_agent` (zéro token) peut lancer `scripts/miroir_cron.py` (verrou flock, un seul sync à la fois, sortie vide si l'état est sain, exit 1 et journal si échec ou écarts restants), `failure-deliver: all`, on n'est alerté que sur l'écart. La synchronisation reste un acte à la demande, le professionnel la demande, l'agent rend compte.

## Le rôle du professionnel

Demander les synchronisations et décider des moments de commit et de push. L'agent rejoue les écarts et rend compte de chaque action jouée.
