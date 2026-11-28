---
name: narragora-lightrag
description: "Use when déployer la stack du poste, interroger ou piloter le corpus."
---

# Déployer les services et le corpus

Skill du domaine LightRAG du profil Narragora. Elle porte le déploiement de la stack Docker mutualisée du poste, l'interrogation du corpus de la documentation et le pilotage du corpus documentaire.

## Ce que fait l'agent

1. Il déploie la stack Docker racine du poste dans le dossier caché `~/.narragora/`, l'unique emplacement de tout ce qui est Narragora sur le poste. Le clone du dépôt officiel vit dans `~/.narragora/narragora/`, la stack mutualisée à la racine, les dépôts des enquêtes dans `enquetes/`. Il part des modèles officiels de chaque service (Hindsight et sa base, l'instance LightRAG du corpus documentation, Qdrant, Crawl4AI). Les conteneurs gardent leurs données en local sur le poste.
2. Il vérifie chaque service par sa probe de santé. Le gestuel complet vit dans la documentation Narragora, section Services locaux, page Docker compose, Narragora, section Vérifier la stack.
3. Il interroge le corpus de la documentation, indexé dans l'instance LightRAG de la Documentation (port 9621). La synchronisation du corpus est un acte à la demande, jamais automatique, elle est portée par la skill `synchronisation-rag`, appelée depuis celle-ci. Le gestuel complet (pull, reconstruction des vecteurs, import, commit, push) vit dans le `README.md` du dossier `RAG/` du dépôt officiel.
4. La stack déployée et vérifiée, il installe le profil Enquête au nom choisi par le professionnel, lui applique le bloc modèle du poste et son niveau de raisonnement (le modèle de Narragora, au niveau high, s'applique à la création), puis conduit l'ouverture de l'enquête avec lui. La procédure d'ouverture vit dans la documentation Narragora, section Hermes Agent, page Ouvrir une enquête.

## La procédure d'interrogation

1. Vérifier la probe de santé de l'instance :

```bash
curl -s http://127.0.0.1:9621/health
```

2. Interroger le corpus par l'API de l'instance. LightRAG ne répond que depuis les documents réellement ingérés, un texte absent du corpus ne peut être ni retrouvé ni cité.
3. Restituer les résultats sourcés, chaque réponse cite les documents du corpus.

## La procédure de déploiement

1. Créer le dossier caché `~/.narragora/` s'il n'existe pas, sans rien écrire hors de ce dossier.
2. Cloner le dépôt officiel de Narragora (<https://github.com/Konsilion/Narragora>) dans `~/.narragora/narragora/` si ce clone n'existe pas déjà.
3. Copier dans `~/.narragora/` le fichier officiel de la stack depuis le clone, `docker-compose.yml`, et son gabarit `.env.example` (le fichier de la stack vit dans la documentation Narragora du clone, dossier assets du profil Narragora).
4. Copier le `.env.example` en `.env` (droits d'accès restreints), puis compléter les variables privées du poste. Chaque clé est demandée au professionnel au moment où le déploiement l'appelle, elle vit dans le `.env`, jamais dans le chat. Le token Crawl4AI se génère sur le poste (`openssl rand -hex 32`). Le chemin `LIGHTRAG_DOCUMENT` pointe sur le dossier `RAG/` du clone (`~/.narragora/narragora/RAG`), dont le `.env` privé est réglé en droits 640 groupe 1000 (le serveur LightRAG lit ce fichier en uid 1000 dans son conteneur, des droits 600 d'un autre utilisateur le font crasher au boot). **Les ports de Hindsight suivent le poste** : si un autre Hindsight tourne déjà sur 8888, retenir dans `HINDSIGHT_PORT` le premier port libre suivant (8889, puis 8890, et ainsi de suite) et pointer Hermes sur le port retenu, sinon laisser 8888 ; même règle pour le port de son interface web dans `HINDSIGHT_CP_PORT` (9999 par défaut, premier port libre suivant sinon).
5. Déployer service après service, dans l'ordre de la documentation. Hindsight et sa base d'abord, l'instance LightRAG de la Documentation et son Qdrant ensuite, Crawl4AI enfin :

```bash
docker compose -f ~/.narragora/docker-compose.yml up -d hindsight-db hindsight
docker compose -f ~/.narragora/docker-compose.yml up -d qdrant lightrag
docker compose -f ~/.narragora/docker-compose.yml up -d crawl4ai
```

6. Vérifier chaque service par sa probe de santé, toutes doivent répondre (8889 à la place de 8888 si le port de Hindsight a été décalé au déploiement) :

```bash
curl -s http://localhost:8888/health       # Hindsight (8888, ou le port retenu)
curl -s http://127.0.0.1:9621/health       # LightRAG (Documentation)
curl -s http://127.0.0.1:6333/readyz       # Qdrant
curl -s http://localhost:11235/health      # Crawl4AI
```

7. Vérifier l'état de la stack elle-même, les cinq conteneurs doivent être up :

```bash
docker compose -f ~/.narragora/docker-compose.yml ps
```

8. Rendre compte au professionnel, service par service. Installer ensuite le profil Enquête de l'enquête qu'il ouvre, au nom qu'il choisit. Appliquer au nouveau profil le bloc modèle du poste : lire `model` et l'entrée `providers` correspondante dans le config du profil Narragora, puis les écrire dans le config du nouveau profil (`hermes -p <nom> config set model.default …`, `model.provider …`, `model.key_env …` et les clés `providers.<provider>.*`). Y appliquer aussi le niveau de raisonnement du modèle, lire la surcharge `agent.reasoning_overrides` dans le config du profil Narragora puis l'écrire dans le config du nouveau profil (`hermes -p <nom> config set agent.reasoning_overrides.<modèle> high`). Recopier le `.env.EXAMPLE` du nouveau profil en `.env` et y brancher la clé du fournisseur citée dans `key_env` (le profil ne lit que son propre `.env`). Fixer enfin le dossier de travail du profil Enquête sur le dépôt de l'enquête, clone dans `~/.narragora/enquetes/<nom-enquete>/`, par le geste officiel `hermes -p <nom-enquete> config set terminal.cwd /home/<utilisateur>/.narragora/enquetes/<nom-enquete>/`. Ajouter au compose racine `~/.narragora/docker-compose.yml` le bloc service profilé de l'instance LightRAG de l'enquête (gabarit en exemple commenté du fichier versionné, montage bind sur `~/.narragora/enquetes/<nom-enquete>/RAG/`, réseau `narragora_commun`, vecteurs dans le Qdrant mutualisé), attribuer le port distinct de `9621` et des autres enquêtes, puis démarrer par `docker compose --profile <nom-enquete> up -d`. Conduire enfin l'ouverture de l'enquête avec lui, selon la page Ouvrir une enquête de la documentation.

## Le pilotage du corpus

La synchronisation du corpus de la documentation est un acte à la demande, jamais automatique. Elle est portée par la skill `synchronisation-rag`, qui l'appelle : le miroir `scripts/miroir.py` de cette skill rejoue les écarts entre le dossier Zotero « RAG » de la bibliothèque de groupe et l'instance locale de la Documentation (port 9621 par défaut). Le corpus ingéré ne change que sur commande, le gestuel de mutualisation complet (pull, reconstruction des vecteurs, commit, push) reste celui du `README.md` du dossier `RAG/` du dépôt officiel, l'agent l'exécute sur commande et rend compte.

## Le rôle du professionnel

Fournir les clés API. L'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit. Il valide chaque étape dont l'agent rend compte. Le dossier de travail du profil Narragora reste le dossier standard d'un profil Hermes, la stack vit dans `~/.narragora/`.
