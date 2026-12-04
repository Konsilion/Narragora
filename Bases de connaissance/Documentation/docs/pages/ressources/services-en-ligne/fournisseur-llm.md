---
title: Fournisseur LLM
---

# Fournisseur LLM

Le **fournisseur LLM** sert les modèles qui font tourner le dispositif : l'agent (le modèle principal de Hermes Desktop, voir [Hermes Desktop, §2](../../installation/hermes.md#2-configurer-le-modele)), la consolidation mémoire d'Hindsight, l'extraction et l'embedding des instances LightRAG, et les outils ABox. Le rôle de chaque brique dans Narragora se lit dans [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne).

## Un fichier unique, un script

Tout réglage LLM du dispositif vit dans **`narragora-config.yaml`**, le point d'entrée unique des fournisseurs, endpoints et modèles. Chaque dépôt en porte un, dans son dossier `Hermes Agent/`, à côté des dossiers `profil-narragora/` et `enquete/` : celui du dépôt officiel règle la Documentation, celui du dépôt d'une enquête règle cette enquête. Un dépôt d'enquête est **auto-portant** : ses fournisseurs, ses modèles, ses efforts et son instance LightRAG vivent dans son propre fichier, sans dépendre de celui du poste. Le fichier déclare les fournisseurs, le fournisseur actif, un bloc par application, la liste `profils_hermes` du profil du poste et, en fin de fichier, les instances LightRAG. Aucune clé n'y vit : chaque fournisseur y désigne sa clé par le nom de sa variable d'environnement (`key_env`), jamais par sa valeur.

Le script **`llm-config.py`** (`profil-narragora/tools/`) applique le fichier aux consommateurs du poste, en **dry-run par défaut**. Il vérifie chaque modèle contre le catalogue réel du fournisseur, puis par un appel réel, et affiche le diff des lignes visées sans rien écrire. L'option `--apply` réécrit uniquement les lignes gérées, puis affiche les gestes de suite : recréer les conteneurs concernés, reconstruire les vecteurs si l'embedding a changé, committer le `.env.lightrag` versionné, recharger le profil Hermes.

## Le choix du modèle

Le choix du modèle est **à l'appréciation de chaque utilisateur**. Plusieurs modèles conviennent à un poste et aucun n'est imposé. Le fichier livré reflète l'état du poste qui l'a produit, il ne vaut pas recommandation.

Ce choix se fait dans `narragora-config.yaml`, dans le bloc de chaque consommateur. Le même bloc porte l'effort de raisonnement (`effort_raisonnement`, valeurs `none`, `low`, `high`, `max`), lui aussi libre. Le profil Hermes du poste prend son modèle et son niveau dans son bloc `profils_hermes`, que `llm-config.py` pose par `hermes config set`.

Le modèle retenu doit seulement servir le rôle qu'on lui donne. L'extraction d'une instance LightRAG exige une réponse texte simple, c'est la seule contrainte que le dispositif impose au choix (le piège se lit plus bas).

## Les fournisseurs déclarés

Trois fournisseurs sont déclarés, en API compatible OpenAI, chacun avec son `base_url` dans le fichier :

| Fournisseur | Clé (`key_env`) |
|---|---|
| **Mistral AI** | `MISTRAL_API_KEY` |
| **Ollama Cloud** | `OLLAMA_API_KEY` |
| **OpenRouter** | `OPENROUTER_API_KEY` |

## Un bloc par application

Chaque application consommatrice porte son bloc dans le fichier :

- **Hindsight** : le LLM de la consolidation mémoire, appliqué au `.env` de la stack racine du poste.
- **Outils ABox** : le peuplement par `individu.py` lit le fichier directement à l'exécution, avec repli sur ses constantes propres si le fichier est absent.
- **Profils Hermes** : la liste `profils_hermes` nomme le profil du poste à régler. Le script lui pose le bloc modèle par les commandes `hermes config set` et écrit la clé du fournisseur dans son `.env` (la doctrine du bloc modèle du profil installateur reste celle de [Hermes Desktop, §2](../../installation/hermes.md#2-configurer-le-modele)).

Les instances LightRAG ont leur section à part, en fin de fichier.

## Les instances LightRAG

L'instance LightRAG de chaque dépôt a sa section sous `instances_lightrag`, dans le fichier de ce dépôt, une par conteneur, chacune indépendante : le fournisseur, les modèles, les efforts et l'embedding de l'une ne valent que pour elle. **La clé est le nom du conteneur**, tel que le compose de la stack le nomme (`<projet>-<service>-1`, par exemple `narragora-lightrag-1` pour la Documentation et `narragora-lightrag-<nom-enquete>-1` pour une enquête).

Chaque instance a deux rôles LLM, deux blocs. `extraction` construit le graphe, il exige un modèle à réponse texte simple et un effort bas, c'est le rôle qui fait planter la v1.5.8 sur un modèle à blocs thinking. `chat` répond aux requêtes, il peut prendre un effort haut et un autre modèle, les deux rôles gardent la même clé de conteneur. Le script écrit `LLM_MODEL` et `OPENAI_LLM_REASONING_EFFORT` pour l'extraction, `QUERY_LLM_MODEL` et `QUERY_OPENAI_LLM_REASONING_EFFORT` pour le chat, les variables de rôle que lit LightRAG.

Le script retrouve par cette clé le service du compose, puis les deux fichiers qu'il monte : le `.env` privé (hôtes, clés, `WORKSPACE`) et le `env/.env.lightrag` versionné (identité du corpus). Aucun chemin ne se duplique dans le YAML. Une instance absente de cette section n'est pas réglée par le mécanisme.

La vérification réelle du script refuse un modèle à blocs thinking pour l'extraction (le piège complet vit dans le `README.md` du dossier `Bibliotheque/RAG/`).

Le périmètre d'un fichier est donc celui de son dépôt : celui du dépôt officiel règle la Documentation, celui d'une enquête règle l'instance et les outils de cette enquête. Un dépôt d'enquête porte le fichier entier — fournisseurs, `provider_actif`, blocs des applications, `profils_hermes` et sa propre section sous `instances_lightrag` — et le script s'applique depuis ce dépôt ; une enquête choisit ainsi ses fournisseurs, ses modèles et ses efforts sans rien devoir au fichier du poste.

## Bascule de fournisseur

`provider_actif` est le levier unique de bascule du chat : les blocs qui ne nomment pas leur fournisseur suivent le fournisseur actif. Basculer, c'est éditer le fichier (le fournisseur actif, le bloc d'une application), puis lancer `llm-config.py`, contrôler le diff du dry-run, puis appliquer. L'embedding suit son propre bloc, avec le piège ci-dessous.

## Le piège embedding

Le modèle et la dimension d'embedding sont **l'identité du corpus** : versionnés dans `env/.env.lightrag` du dossier `Bibliotheque/RAG/`, communs à tous les postes. Les changer invalide les vecteurs du Qdrant du poste : la bascule d'embedding exige le **rebuild des vecteurs** (`lightrag-rebuild-vdb`, la recette vit dans le `README.md` du dossier `Bibliotheque/RAG/`), puis le commit du `.env.lightrag` modifié. Le script affiche ces gestes de suite après l'application.

## Brancher les clés

La clé du poste se branche dans le `.env` du profil installé (`~/.hermes/profiles/narragora/.env` sous Linux/macOS, le profil à l'installation du poste), ou en ligne de commande avec `hermes config set` (la commande écrit dans `.env` automatiquement) :

```bash
MISTRAL_API_KEY="votre_cle"
OLLAMA_API_KEY="votre_cle"
OPENROUTER_API_KEY="votre_cle"
```

Une fois les clés branchées, le branchement des autres services en ligne se poursuit avec [Brave Search](brave-search.md).
