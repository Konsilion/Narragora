---
title: Zotero
---

# Zotero : la mémoire partagée de Narragora

Zotero est la **mémoire partagée de Narragora** : bibliothèque d'inscriptions, fichiers de contexte des agents, résultats d'enquête. Toutes les vagues d'enquête s'y déposent (le rôle du service dans Narragora, voir [Outils & usages](../../installation/outils.md#zotero)).

## 1. Rejoindre le groupe Zotero

Chaque enquête a **sa bibliothèque de groupe Zotero**, créée pour elle (ou existante), jamais une bibliothèque personnelle. Le profil Enquête demande cette bibliothèque à l'ouverture de l'enquête (voir [Ouvrir une enquête](../hermes-agent/profils-enquete/ouvrir-enquete.md)).

1. Créez un compte sur [zotero.org](https://www.zotero.org/user/register/) si nécessaire.
2. Rejoignez le groupe Zotero de votre enquête (un administrateur vous y invitera).
3. Vérifiez que le groupe apparaît dans votre Zotero (client web ou application de bureau).

## 2. Créer une clé API Zotero

La clé API permet à Hermes d'accéder à la bibliothèque partagée sans connexion interactive :

1. Allez sur [zotero.org/settings/keys](https://www.zotero.org/settings/keys).
2. Cliquez sur **Créer une nouvelle clé privée**.
3. Autorisez :

    - **Accès à la bibliothèque** : lecture/écriture sur le groupe de l'enquête.
    - **Autoriser l'accès à la bibliothèque** : coché.

4. Copiez la clé générée, elle ne sera affichée qu'une fois.

## 3. Brancher la clé

Configurez la clé API et l'identifiant du groupe dans votre environnement Hermes (`~/.hermes/.env` sous Linux/macOS, `%LOCALAPPDATA%\hermes\.env` sous Windows) :

```bash
ZOTERO_API_KEY="votre_cle"
ZOTERO_GROUP_ID="id_du_groupe"
```

La bibliothèque partagée s'organise par vague d'enquête. Chaque vague aboutit à un résultat (`individus.ttl` et sa documentation, la copie de référence vivant dans le dépôt git partagé). La bibliothèque comporte aussi des dossiers **« Corpus LightRAG »**. Le détail de la structure vit dans [la logique système](../../dispositif/logique-systeme/logique-systeme.md). Le rôle des dossiers « Corpus LightRAG » vit dans [LightRAG](../services-locaux/lightrag.md).

Le branchement des clés des services en ligne est terminé. La POC est rivée sur ses quatre services (Brave Search, Fournisseur LLM, MinerU, Zotero), les alternatives possibles vivent dans les encadrés de chaque page.
