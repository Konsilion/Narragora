---
name: enquete-lightrag
description: "Use when interroger ou synchroniser le corpus de l'enquête."
---

# Interroger le corpus de l'enquête

Skill du domaine connaissance du profil Enquête. Elle porte l'interrogation du corpus de l'enquête, indexé dans son instance LightRAG. Son périmètre précis se définit à l'usage de la première enquête.

## Ce que fait l'agent

1. Il interroge l'instance LightRAG de l'enquête, sur le port attribué à l'ouverture de l'enquête (le détail du service vit dans la documentation Narragora, section Services locaux, page LightRAG).
2. La synchronisation du corpus est un acte à la demande, jamais automatique. Elle est portée par la skill `synchronisation-rag`, appelée depuis celle-ci : le miroir `scripts/miroir.py` de cette skill rejoue les écarts entre le dossier Zotero « RAG » de la bibliothèque de l'enquête et l'instance LightRAG de l'enquête. On demande au profil de synchroniser son instance, l'agent rend compte. Le gestuel complet de mutualisation vit dans le `README.md` du dossier `RAG/` du dépôt de l'enquête.

## La procédure d'interrogation

1. Vérifier la probe de santé de l'instance, sur le port attribué à l'ouverture, distinct de 9621 (instance de la Documentation) et des ports des autres enquêtes du poste :

```bash
curl -s http://127.0.0.1:<port attribué>/health
```

2. Interroger le corpus par l'API de l'instance LightRAG de l'enquête (le service tourne en Docker, comme bloc profilé de la stack racine, déploiement porté par le profil Narragora). LightRAG ne répond que depuis les documents réellement ingérés, un texte absent du corpus ne peut être ni retrouvé ni cité.
3. Restituer les résultats sourcés, chaque réponse cite les documents du corpus.

## La procédure de synchronisation

La synchronisation entre Zotero et l'instance est un acte à la demande, jamais automatique. Sur commande, l'agent suit le gestuel de mutualisation du `README.md` du dossier `RAG/` du dépôt de l'enquête, la synchronisation elle-même est portée par la skill `synchronisation-rag` (miroir `scripts/miroir.py`, dry-run puis sync sur le port attribué à l'ouverture de l'enquête) :

1. `git pull --rebase`, récupérer l'état du dépôt avant tout.
2. Si le pull amène du corpus, demander au profil Narragora d'arrêter le service LightRAG de l'enquête (bloc profilé de la stack racine, `docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> stop`), puis reconstruire les vecteurs par l'outil officiel `lightrag-rebuild-vdb`, lancé en conteneur jetable sur le réseau `narragora_commun`, puis demander la relance (`docker compose -f ~/.narragora/docker-compose.yml --profile <nom-enquete> start`). Le profil Enquête ne pilote jamais Docker, l'arrêt et la relance passent par le profil Narragora.
3. Committer l'état du corpus (`git add RAG/`), puis pousser, l'enquêteur décide des moments de commit et de push.
4. En cas de conflit d'ingestion (deux membres ont importé en parallèle), le merge de l'index ne se fait pas proprement, c'est permis. L'état qui n'a pas été retenu au merge se réimporte depuis ses sources, la reconstruction des vecteurs suit le merge, comme après un rattrapage.

## Le rôle de l'enquêteur

Demander les interrogations. L'enquêteur formule ses questions sur le corpus, l'agent interroge l'instance et restitue les résultats sourcés.
