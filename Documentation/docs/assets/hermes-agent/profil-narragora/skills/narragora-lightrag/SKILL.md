---
name: narragora-lightrag
description: "Use when déployer ou gérer la stack Docker du poste et le service LightRAG."
---

# Gestion stack RAG

Skill du domaine LightRAG du profil Narragora, propre au profil Narragora. Elle porte le déploiement et la gestion de la stack Docker racine du poste. Le déploiement et la gestion de Hindsight sont portés par la skill `narragora-hindsight`, l'interrogation du corpus et sa synchronisation par les skills communes `interroger-rag` et `synchronisation-rag`.

## Ce que fait l'agent

1. Il déploie la stack Docker racine du poste dans le dossier caché `~/.narragora/`, l'unique emplacement de tout ce qui est Narragora sur le poste. Le clone du dépôt officiel vit dans `~/.narragora/officiel/narragora/`, la stack mutualisée à la racine, les dépôts des enquêtes dans `enquetes/`. Il part des modèles officiels de chaque service (l'instance LightRAG du corpus documentation, Qdrant, Crawl4AI, et Hindsight et sa base, portés par la skill `narragora-hindsight`). Les conteneurs gardent leurs données en local sur le poste.
2. Il vérifie chaque service par sa probe de santé. Le gestuel complet vit dans la documentation Narragora, section Services locaux, page La stack Narragora, section Vérifier la stack.
3. La stack déployée et vérifiée, il installe le profil Enquête au nom choisi par le professionnel, lui applique le bloc modèle du poste et son niveau de raisonnement (le modèle de Narragora, au niveau high, s'applique à la création), puis conduit l'ouverture de l'enquête avec lui. La procédure d'ouverture vit dans la documentation Narragora, section Hermes Agent, page Ouvrir une enquête.

## La procédure de déploiement

1. Créer le dossier caché `~/.narragora/` s'il n'existe pas, sans rien écrire hors de ce dossier.
2. Cloner le dépôt officiel de Narragora (<https://github.com/Konsilion/Narragora>) dans `~/.narragora/officiel/narragora/` si ce clone n'existe pas déjà.
3. Copier dans `~/.narragora/` le fichier officiel de la stack depuis le clone, `docker-compose.yml`, et son gabarit `.env.example` (le fichier de la stack vit dans la documentation Narragora du clone, dossier assets du profil Narragora).
4. Copier le `.env.example` en `.env` (droits d'accès restreints), puis compléter les variables privées du poste. Chaque clé est demandée au professionnel au moment où le déploiement l'appelle, elle vit dans le `.env`, jamais dans le chat. Le token Crawl4AI se génère sur le poste (`openssl rand -hex 32`). Le chemin `LIGHTRAG_DOCUMENT` pointe sur le dossier `RAG/` du clone (`~/.narragora/officiel/narragora/RAG`), dont le `.env` privé est réglé en droits 640 groupe 1000 (le serveur LightRAG lit ce fichier en uid 1000 dans son conteneur, des droits 600 d'un autre utilisateur le font crasher au boot).
5. Déployer service après service, dans l'ordre de la documentation. Hindsight et sa base d'abord, par la skill `narragora-hindsight`, l'instance LightRAG de la Documentation et son Qdrant ensuite, Crawl4AI enfin :

```bash
docker compose -f ~/.narragora/docker-compose.yml up -d qdrant lightrag
docker compose -f ~/.narragora/docker-compose.yml up -d crawl4ai
```

6. Vérifier chaque service par sa probe de santé, toutes doivent répondre :

```bash
curl -s http://127.0.0.1:9621/health       # LightRAG (Documentation)
curl -s http://127.0.0.1:6333/readyz       # Qdrant
curl -s http://localhost:11235/health      # Crawl4AI
```

7. Vérifier l'état de la stack elle-même, les cinq conteneurs doivent être up :

```bash
docker compose -f ~/.narragora/docker-compose.yml ps
```

8. Rendre compte au professionnel, service par service. Installer ensuite le profil Enquête de l'enquête qu'il ouvre, au nom qu'il choisit. Appliquer au nouveau profil le bloc modèle du poste : lire `model` et l'entrée `providers` correspondante dans le config du profil Narragora, puis les écrire dans le config du nouveau profil (`hermes -p <nom> config set model.default …`, `model.provider …`, `model.key_env …` et les clés `providers.<provider>.*`). Y appliquer aussi le niveau de raisonnement du modèle, lire la surcharge `agent.reasoning_overrides` dans le config du profil Narragora puis l'écrire dans le config du nouveau profil (`hermes -p <nom> config set agent.reasoning_overrides.<modèle> high`). Y poser enfin le temps d'attente des questions à illimité (`hermes -p <nom> config set agent.clarify_timeout 0`, vérifié par `hermes config get agent.clarify_timeout --profile <nom>`) : un config de profil ne hérite pas du config racine, chaque clé se pose explicitement sur chaque profil, et la clé ne se propage pas non plus à l'installation d'un profil. Recopier le `.env.EXAMPLE` du nouveau profil en `.env` et y brancher la clé du fournisseur citée dans `key_env` (le profil ne lit que son propre `.env`). Fixer enfin le dossier de travail du profil Enquête sur le dépôt de l'enquête, clone dans `~/.narragora/enquetes/<nom-enquete>/`, par le geste officiel `hermes -p <nom-enquete> config set terminal.cwd /home/<utilisateur>/.narragora/enquetes/<nom-enquete>/`. Ajouter au compose racine `~/.narragora/docker-compose.yml` le bloc service profilé de l'instance LightRAG de l'enquête (gabarit en exemple commenté du fichier versionné, montage bind sur `~/.narragora/enquetes/<nom-enquete>/RAG/`, réseau `narragora_commun`, vecteurs dans le Qdrant mutualisé), attribuer le port distinct de `9621` et des autres enquêtes, puis démarrer par `docker compose --profile <nom-enquete> up -d`. Conduire enfin l'ouverture de l'enquête avec lui, selon la page Ouvrir une enquête de la documentation.

## L'ouverture d'une enquête

La procédure d'ouverture complète, geste par geste avec les commandes, vit dans [references/ouvrir-enquete.md](references/ouvrir-enquete.md). Règles permanentes :

- Le nom de l'enquête et son statut (nouvelle ou existante) se demandent au professionnel avant tout geste.
- Aucune valeur de clé ne s'affiche jamais : les clés se branchent par grep et copie, la sortie ne montre que des présences ou des longueurs de valeur.
- Le ✓ de l'installateur de profil ne certifie qu'une ligne présente dans l'environnement, pas une valeur : après assemblage du `.env` du nouveau profil, vérifier chaque clé non vide par grep, une clé vide partout devient un placeholder signalé au professionnel.
- `hermes profile install` exige les variables d'environnement à l'installation et une confirmation interactive : exporter `CRAWL4AI_API_TOKEN` lu depuis le `.env` de la stack et passer `-y`.
- Le `.env` privé du `RAG/` du dépôt d'enquête se règle en 640 groupe 1000 ; si le `chgrp` échoue (le compte n'appartient pas au groupe 1000 et sudo demande son mot de passe), poser une ACL `setfacl -m u:1000:r` — équivalent fonctionnel, l'uid 1000 du conteneur lit le fichier.
- Le port de l'instance se choisit distinct de `9621` et des autres enquêtes du poste, vérifié contre les ports en écoute (`ss -tlnp`), puis l'instance se valide par sa probe de santé.
- La banque mémoire Hindsight du profil Enquête naît à l'ouverture, créée et branchée par le profil Narragora comme l'instance LightRAG — les trois gestes du branchement mémoire (plugin installé dans le profil, `plugins.enabled`, `hindsight/config.json`) sont distincts et tous obligatoires, le détail vit dans la référence d'ouverture et la skill `narragora-hindsight`. Le profil Enquête ne crée rien, il consomme sa banque déjà en place.
- Les clés manquantes du poste se donnent par script, jamais dans le chat : gabarit `templates/brancher-cles.sh` de la skill, le gestuel vit dans la référence d'ouverture.
- L'authentification d'une instance suit une règle à trois postures : ni clé ni comptes = accès invité (webui sans login, API sans en-tête) ; clé `LIGHTRAG_API_KEY` sans `AUTH_ACCOUNTS` = la webui refuse l'invité (écran « Configuration des comptes requise ») ; comptes = login JWT. Changer de posture se fait dans le `.env` du `RAG/` puis par `docker compose restart <service>` — un `up -d` ne recrée pas le conteneur quand seul le `.env` monté en bind a changé. La probe `/health` non authentifiée ne fait pas foi sur la posture : son `auth_mode` ne reflète que les comptes JWT, pas la clé, une instance à clé seule s'y affiche `disabled` alors que la webui est verrouillée. Vérifier la posture réelle dans un navigateur ou par une requête API sans en-tête.
- Retirer la clé d'une instance pour l'accès invité coupe l'accès programmatique qui la porte : avant de retirer une `LIGHTRAG_API_KEY`, vérifier qui la lit (la synchro `miroir.py` par en-tête `X-API-Key`, au premier chef) et s'assurer que le lecteur tolère l'absence de clé.

## Retrouver une clé sur le poste

Une question du professionnel sur l'existence ou l'origine d'une clé (« tu as défini X ») ne s'accepte pas et ne se récuse pas de mémoire : elle se tranche par lecture exhaustive du poste, puis se rend comme constat lu — rien à corriger, ou l'écart et son emplacement exact.

- Grepper le préfixe large, insensible à la casse (`CRAWL`, pas la forme supposée) dans tous les porteurs : `.env` de la stack (`~/.narragora/.env`), `.env` de chaque profil (`~/.hermes/profiles/<profil>/.env`), `.env` racine de Hermes, `distribution.yaml` des sources officielles et des profils installés, compose racine, `hermes vault list` — en masquant toute valeur (`sed 's/=.*/=***/'`), une recherche de clé ne fait jamais remonter une valeur.
- `search_files` omet les fichiers porteurs de secrets (`.env`) : une recherche de clé passe par le terminal, sinon l'absence constatée peut être un artéfact de l'outil, pas du poste.
- Une ligne commentée du `.env` racine de Hermes (`# FIRECRAWL_API_KEY=…`) est une ligne standard de l'installateur, désactivée : elle ne se rapporte ni comme clé du poste ni comme geste du profil.
- Une clé exigée se lit dans le `env_requires` du `distribution.yaml` de la distribution du profil visé, jamais dans celui d'un autre profil : le manifest narragora omet `CRAWL4AI_API_TOKEN` à dessein (le profil maintient le dispositif, il n'interroge pas Crawl4AI), le manifest profil-enquete l'exige — un « ne matche aucun manifest » se vérifie d'abord contre le bon manifest.

## Le rôle du professionnel

Fournir les clés API. L'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit. Il valide chaque étape dont l'agent rend compte. Le dossier de travail du profil Narragora reste le dossier standard d'un profil Hermes, la stack vit dans `~/.narragora/`.
