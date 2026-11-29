# Lire la bibliothèque Zotero de l'enquête

Gestuel de lecture de la bibliothèque Zotero de groupe par l'API web. Sert à localiser le dossier d'une vague, inventorier son contenu, diagnostiquer rempli/gabarit avant une reprise.

## Le branchement

- Clés `ZOTERO_API_KEY` et `ZOTERO_GROUP_ID` dans le `.env` du profil, jamais affichées (le gestuel d'installation vit dans la skill Initialiser l'enquête).
- Base de toutes les requêtes : `https://api.zotero.org/groups/<ZOTERO_GROUP_ID>/`, en-tête `Zotero-API-Key`. Toujours la bibliothèque de groupe, jamais la bibliothèque personnelle.

## Les lectures utiles

- Collections : `GET /collections?format=json&limit=50` — une entrée par collection, `data.key` est l'identifiant stable, `data.name` le nom, `data.parentCollection` la parente (faux pour une racine).
- Items d'une collection : `GET /collections/<key>/items?format=json&limit=50`.
- Note complète d'un item : `GET /items/<key>?format=json`, le texte vit dans `data.note`.
- Les notes sont du HTML (`<h1>`, `<p>`, `<em>`…) : retirer les balises pour lire, les garder intactes pour comparer au gabarit.

## Les pièges

- Ne jamais recopier une clé de collection à la main d'un appel à l'autre : une clé mal retranscrite renvoie un 404 indistinguable d'une collection absente. Construire le dictionnaire nom → clé dans le même programme et piocher dedans.
- Le `zotero.sqlite` local (`~/Zotero/`) n'est qu'un instantané de synchronisation : ses identifiants numériques (`collectionID`) ne sont pas les clés de l'API, et son état peut prendre du retard sur la bibliothèque de groupe. L'API est la source de vérité ; l'instantané ne sert qu'à l'exploration en lecture, jamais à écrire.
- Une section de note encore en italique `<em>` ou entre `<...>` est un placeholder du gabarit, pas du contenu : diagnostiquer rempli/vide section par section avant de reprendre une vague, et le dire à l'enquêteur.

## L'écriture

Les dépôts (cadrage, inscriptions, narrations) passent par la même API en écriture, avec gestion de version par item selon la documentation Zotero. Consigner ici le gestuel de dépôt exact au premier dépôt réel exécuté.
