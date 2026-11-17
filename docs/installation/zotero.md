# Se connecter à la base Zotero commune

Zotero est la **mémoire partagée du dispositif** : bibliothèque d'inscriptions, fichiers de contexte des agents, résultats d'enquête. Toutes les vagues d'enquête s'y déposent.

## 1. Rejoindre le groupe Zotero

1. Créez un compte sur [zotero.org](https://www.zotero.org/user/register/) si nécessaire.
2. Demandez l'accès au groupe **kNOW-HOW +4°C** auprès de l'équipe (un administrateur vous y invitera).
3. Vérifiez que le groupe apparaît dans votre Zotero (client web ou application de bureau).

## 2. Créer une clé API Zotero

La clé API permet à Hermes d'accéder à la bibliothèque partagée sans connexion interactive :

1. Allez sur [zotero.org/settings/keys](https://www.zotero.org/settings/keys).
2. Cliquez sur **Créer une nouvelle clé privée**.
3. Autorisez :

    - **Accès à la bibliothèque** : lecture/écriture sur le groupe kNOW-HOW +4°C ;
    - **Autoriser l'accès à la bibliothèque** : coché.

4. Copiez la clé générée — elle ne sera affichée qu'une fois.

## 3. Configurer la clé dans votre environnement

La clé API et l'identifiant du groupe sont à configurer dans votre environnement Hermes (variable d'environnement ou fichier de configuration du profil), comme fournis par l'équipe :

```bash
export ZOTERO_API_KEY="votre_cle"
export ZOTERO_GROUP_ID="id_du_groupe"
```

## 4. Structure de la bibliothèque

La bibliothèque partagée s'organise par vague d'enquête :

```
Groupe kNOW-HOW +4°C
└── Vague <Evenement>            # un dossier par vague d'enquête
    ├── Prompts de base          # les prompts Hermes de référence
    ├── Inscriptions             # les documents remontés par la vague
    │   ├── (pages web, PDF, comptes rendus, articles, rapports, médias...)
    └── Contexte agents          # fichiers de contexte des agents LLM
        ├── KVcache
        ├── Entry
        └── Output
```

Chaque vague aboutit à un **résultat** : le fichier `individus.ttl` (les individus de l'ontologie), accompagné de sa **documentation** — les récits qui justifient les assertions faites dans le fichier.

!!! tip "Zotero, pivot du dispositif"

    Zotero alimente aussi bien **Hindsight** (actualisation du contexte de l'agent) que **Kumu** (visualisation du graphe). Une inscription bien rangée dans Zotero est une inscription exploitable partout.

Une fois Zotero connecté, branchez les [services web externes](services.md).
