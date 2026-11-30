# Mobiliser le corpus pour la narration

Gestuel de préparation de la rédaction (étape 9 de la vague) : rapatrier les sources, en extraire les faits, puis rédiger. S'applique dès que le corpus final dépasse ce qu'une seule lecture en contexte peut couvrir (à partir de ~10 inscriptions longues).

## Rapatrier les pièces jointes Markdown

1. Lister les items top-level de « 2 - Enquete & Corpus final » (`GET /collections/<key>/items/top`), puis leurs enfants (`GET /items/<key>/children`) : chaque inscription porte son `.md` en attachment `imported_file` de type `text/markdown`.
2. Télécharger par `GET /items/<attachmentKey>/file`, un fichier par inscription, nommé `<clé inscription>.md` dans le répertoire temporaire de session — jamais dans le dépôt de l'enquête.
3. Récupérer dans la même passe le CSL JSON de chaque inscription (`GET /items?format=csljson&itemKey=<clés>` par lots de 10) et le stocker en fichier : il servira aux registres des notes.

### Pièges

- Boucler le téléchargement en try/except par fichier : un attachment dont l'upload a échoué sert un 404 sur `GET /items/<key>/file` alors que l'item existe. Ne pas conclure que la pièce jointe est perdue — regarder les autres attachments du même parent : les tentatives d'upload ratées laissent des items attachments résiduels sans fichier, et le bon `.md` est un doublon homonyme (vérifier par le téléchargement réel).
- Le champ `id` du format `csljson` porte un préfixe de bibliothèque interne (`<libId>/<clé>`) distinct de l'ID numérique du groupe : les URI de chips se construisent toujours sur `ZOTERO_GROUP_ID`, jamais sur ce préfixe.

## Extraire les faits à grande échelle

Au-delà d'une vingtaine d'inscriptions longues (SCoT, SDAGE, rapports), la lecture intégrale dépasse le contexte d'une session : déléguer l'extraction à des sous-agents en parallèle.

1. Découper le corpus en lots thématiques alignés sur les requêtes de la stratégie (acteurs/gouvernance, planification, gestion intégrée, prospective…), 4 à 9 documents par lot, en nommant explicitement chaque fichier à lire et son rôle dans l'enquête.
2. Demander à chaque sous-agent des **faits localisés** selon un schéma strict : `inscription_key` (le nom de fichier), `localisation` (page du PDF d'origine si visible dans le Markdown, sinon section), `fait`, `acteurs`, `date` — plus une synthèse par document. La contrainte : rien ne remonte qui n'est pas dans le document.
3. Rapatrier le JSON de chaque lot dès son retour, par le fichier de sortie du sous-agent (le message de restitution peut être tronqué en tête et queue ; le fichier complet est la source). Parser sans présupposer de l'enveloppe : JSON brut ou bloc ```json, l'ouverture se cherche sur `"faits"`, la fermeture par équilibrage des accolades hors chaînes.
4. Conserver les lots en fichiers JSON du répertoire temporaire : la rédaction s'appuie dessus, chaque fait restant rattaché à sa clé d'inscription et à sa localisation pour construire les chips (pages en `locator`).

### Pièges

- Les documents longs convertis par MinerU conservent la pagination d'origine : exiger la localisation par page dès l'extraction, elle alimente directement le `locator` des chips — la retrouver après coup coûte une relecture entière.
- Un lot volumineux (trois documents de plus de 150 Ko) prend plusieurs minutes de plus que les autres : les sous-agents rendent la main un à un, traiter chaque lot à son retour plutôt que d'attendre l'ensemble.
