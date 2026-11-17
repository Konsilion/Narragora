# Brancher les services web et créer un compte Kumu

Trois services externes alimentent le dispositif : **Brave Search** (recherche web), **MinerU** (conversion PDF) et **Kumu** (visualisation). Brave et MinerU demandent une clé API à brancher dans Hermes ; Kumu demande simplement un compte.

## 1. Brave Search

### À quoi ça sert ?

Brave Search est le moteur de recherche de l'agent : c'est lui qui permet les stratégies d'enquête (identifier les événements du territoire qui ont traité les sujets de l'enquête).

### Obtenir une clé API

1. Créez un compte sur [brave.com/search/api](https://brave.com/search/api/).
2. Choisissez le plan **Free** (suffisant pour démarrer : 2 000 requêtes/mois).
3. Générez votre clé API depuis le tableau de bord.

### La brancher

Configurez la clé dans votre environnement Hermes :

```bash
export BRAVE_API_KEY="votre_cle"
```

## 2. MinerU

### À quoi ça sert ?

MinerU convertit les **PDF en Markdown** : rapports, comptes rendus, articles, tout document PDF remonté par le crawl devient exploitable par l'agent.

### Obtenir une clé API

1. Créez un compte sur [mineru.net](https://mineru.net).
2. Générez une clé API depuis votre espace.

### La brancher

```bash
export MINERU_API_KEY="votre_cle"
```

## 3. Kumu

### À quoi ça sert ?

Kumu est la plateforme de **visualisation du graphe** Social Network Analysis : c'est là que la base de connaissance devient lisible (cartes de réseau, position des acteurs, visualisation des clusters).

### Créer un compte

1. Allez sur [kumu.io](https://kumu.io/) et cliquez sur **Sign up** (le compte gratuit convient).
2. Demandez à l'équipe l'accès au projet kNOW-HOW +4°C (l'invitation se fait par courriel depuis Kumu).

### Quand l'utiliser ?

Kumu intervient **en fin de flux** : une fois la base peuplée (`individus.ttl`), l'export vers Kumu permet de visualiser le réseau et d'explorer les positions des acteurs. Voir le [tutoriel](../tutoriel/outils.md#kumu).

---

## Récapitulatif des clés

| Service | Variable | Où obtenir la clé |
|---|---|---|
| Zotero | `ZOTERO_API_KEY` | [zotero.org/settings/keys](https://www.zotero.org/settings/keys) |
| Brave Search | `BRAVE_API_KEY` | [brave.com/search/api](https://brave.com/search/api/) |
| MinerU | `MINERU_API_KEY` | [mineru.net](https://mineru.net) |
| Kumu | *(pas de clé : compte)* | [kumu.io](https://kumu.io/) |

!!! success "Installation terminée"

    Une fois toutes les clés branchées et les comptes créés, votre poste est prêt. Passez au [tutoriel](../tutoriel/cas-pratique.md) pour une première vague d'enquête complète.
