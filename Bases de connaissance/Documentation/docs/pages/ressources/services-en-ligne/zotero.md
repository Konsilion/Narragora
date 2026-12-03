---
title: Zotero
---

# Zotero : la mémoire partagée de Narragora

Zotero est la **mémoire partagée de Narragora** : bibliothèque d'inscriptions, fichiers de contexte des agents, narrations et corpus des vagues. Chaque vague d'enquête s'y déroule de bout en bout, avec l'humain, avant d'être ramenée sur Git par le merge de sa branche (le rôle du service dans Narragora, voir [la logique logicielle](../../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne)).

## 1. Rejoindre le groupe Zotero

Chaque enquête a **sa bibliothèque de groupe Zotero**, créée pour elle (ou existante), jamais une bibliothèque personnelle. Le profil branche cette bibliothèque à l'initialisation de l'enquête (voir [Initialiser l'enquête](../../ressources/hermes-agent/profil-narragora/skills/enquete-initialisation.md)).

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

Configurez la clé API dans le `.env` du profil installé (`~/.hermes/profiles/narragora/.env` sous Linux/macOS, le profil à l'installation du poste) :

```bash
ZOTERO_API_KEY="votre_cle"
```

L'identifiant du groupe appartient à l'enquête, pas au profil. Il se pose dans le `.env` privé du `Bibliotheque/RAG/` du dépôt de l'enquête, à côté de `WORKSPACE`, une bibliothèque de groupe par enquête :

```bash
ZOTERO_GROUP_ID="id_du_groupe"
```

Le profil exporte cette valeur avant tout appel Zotero, le miroir de synchronisation et les outils de peuplement la lisent dans l'environnement.

La bibliothèque partagée compte un dossier « en cours » (les vagues en construction, un dossier par vague avec ses collections de phase « 1 - Strategie & Corpus initial », « 2 - Enquete & Corpus final », « 3 - Narration & Graphe ») et un dossier « terminées » (les vagues mergées, qui ne peuvent plus être négociées). Le détail de la structure vit dans [la logique système](../../dispositif/logique-systeme/logique-systeme.md).

Ces informations d'état vivent dans la bibliothèque Zotero de l'enquête, jamais dans le dépôt Git. Le dépôt porte le lien seul : le dossier `Bases de connaissance/Bibliotheque/` du template officiel des enquêtes est la base « Bibliotheque/ » de la doctrine, il décrit la logique et le gabarit `vague-template/` que le profil recopie à l'ouverture de chaque vague, il ne porte aucune racine « en cours » ni « terminées » — c'est un template, pas une bibliothèque.

Le branchement des clés est terminé. Reste la forge des dépôts Git, qui ne branche aucune clé, documentée dans [Forge Git](forge-git.md). La preuve de concept (POC) est rivée sur ses services en ligne (Brave Search, Fournisseur LLM, MinerU, Zotero, Kumu, GitHub), l'outillage actuel de la base « Bibliotheque/ » est Zotero, seul outil testé dans le PoC. Les alternatives possibles vivent dans les encadrés de chaque page.
