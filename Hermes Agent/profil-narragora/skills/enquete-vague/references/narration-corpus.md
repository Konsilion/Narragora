# Mobiliser le corpus pour la narration

Gestuel de préparation de la rédaction (étape 9 de la vague) : rapatrier les sources, en extraire les assertions, en tirer les chunks, puis rédiger. S'applique dès que le corpus final dépasse ce qu'une seule lecture en contexte peut couvrir (à partir de ~10 inscriptions longues).

## Rapatrier les pièces jointes Markdown

1. Lister les items top-level de « 2 - Enquete & Corpus final » (`GET /collections/<key>/items/top`), puis leurs enfants (`GET /items/<key>/children`) : chaque inscription porte son `.md` en attachment `imported_file` de type `text/markdown`.
2. Télécharger par `GET /items/<attachmentKey>/file`, un fichier par inscription, nommé `<clé inscription>.md` dans le répertoire temporaire de session — jamais dans le dépôt de l'enquête.
3. Récupérer dans la même passe le CSL JSON de chaque inscription (`GET /items?format=csljson&itemKey=<clés>` par lots de 10) et le stocker en fichier. Le registre d'une note narrative cite les **assertions**, celui de la note enfant d'une assertion cite les **chunks** : le CSL JSON se récupère de la même façon, par lots de 10, sur les clés des items cités — les assertions une fois enregistrées, les chunks une fois créés (le gestuel de création vit dans [chunks-narration.md](chunks-narration.md)).

### Pièges

- Boucler le téléchargement en try/except par fichier : un attachment dont l'upload a échoué sert un 404 sur `GET /items/<key>/file` alors que l'item existe. Ne pas conclure que la pièce jointe est perdue — regarder les autres attachments du même parent : les tentatives d'upload ratées laissent des items attachments résiduels sans fichier, et le bon `.md` est un doublon homonyme (vérifier par le téléchargement réel).
- Le champ `id` du format `csljson` porte un préfixe de bibliothèque interne (`<libId>/<clé>`) distinct de l'ID numérique du groupe : les URI de chips se construisent toujours sur `ZOTERO_GROUP_ID`, jamais sur ce préfixe.

## Extraire les assertions à grande échelle

Au-delà d'une vingtaine d'inscriptions longues (SCoT, SDAGE, rapports), la lecture intégrale dépasse le contexte d'une session : déléguer l'extraction à des sous-agents en parallèle.

1. Découper le corpus en lots thématiques alignés sur les requêtes de la stratégie (acteurs/gouvernance, planification, gestion intégrée, prospective…), 4 à 9 documents par lot, en nommant explicitement chaque fichier à lire et son rôle dans l'enquête.
2. Demander à chaque sous-agent des **assertions localisées** selon un schéma strict : `inscription_key` — le **slug** de l'inscription, nom de fichier de sa pièce `.md` sans extension, que l'écriture résout en clé d'item Zotero —, `localisation` (page du PDF d'origine si visible dans le Markdown, sinon section), `citation` (**obligatoire** — le texte exact cité, copié verbatim du document, ponctuation comprise ; elle n'est jamais reformulée, c'est elle qui alimentera le chunk), `assertion`, `acteurs`, `date` — plus une synthèse par document. La contrainte : rien ne remonte qui n'est pas dans le document.
3. Rapatrier le JSON de chaque lot dès son retour, par le fichier de sortie du sous-agent (le message de restitution peut être tronqué en tête et queue ; le fichier complet est la source). Parser sans présupposer de l'enveloppe : JSON brut ou bloc ```json, l'ouverture se cherche sur `"assertions"`, la fermeture par équilibrage des accolades hors chaînes.
4. Conserver les lots en fichiers JSON du répertoire temporaire : chaque assertion restant rattachée à son inscription, à sa citation exacte et à sa localisation — la citation et la localisation alimentent le chunk, la localisation du chunk devient le `locator` du chip d'assertion, celle de l'assertion le `locator` du chip de narration.

Le JSON obtenu est la **semence du cache d'alimentation**, jamais la source de vérité et jamais un objet final : l'assertion est un item « Assertion N » de la collection `Assertions`, enregistré après les chunks qu'elle cite, et `assertion.py extraction` reconstruit `assertion.json` depuis Zotero après enregistrement. Le cache garde la trace d'idempotence — `assertion_key`, `chunk_keys`, citation d'origine — jamais l'état, qui vit dans Zotero (tags `non-sourcée`, `inutilisée`).

### Piloter l'extraction par sous-agents

- Un rôle par sous-agent, jamais cumulés : préparateur (téléchargement des pièces jointes), réalisateur (extraction), auditeur (contrôle du verbatim contre le `.md`), correcteur (reprise des seules entrées fautives). Le pilote ne lit aucun document : il découpe, contrôle des comptes, fusionne par script, et ne garde en contexte que des chemins, des comptes et des verdicts — coller un document ou un JSON de lot dans sa conversation le fait déborder.
- Avant de découper, dresser la carte du corpus par script (`scripts/plan-tranches.py` : caractères et lignes par fichier, plages de tranches) ; c'est elle qui fixe les tranches et les regroupements, jamais une impression de lecture. Un document de plus de 120 000 caractères se découpe sur ses titres markdown en tranches de 70 à 85 k : viser 2 ou 3 tranches, jamais une tranche qui reste au-dessus du seuil. Les documents courts se regroupent en tâches de 50 à 90 k caractères.
- La tranche se transmet en plage de lignes (`read_file` avec `offset`/`limit`), pas en extrait recopié : le sous-agent lit le fichier. Autorise-le à lire quelques dizaines de lignes au-delà des bornes pour retrouver le titre de section englobant — la localisation l'exige —, en lui interdisant explicitement d'extraire hors de sa plage.
- Chaque tâche écrit SON fichier (`lots/A1.json`, `lots/B2.json`…) : plusieurs réalisateurs d'un même lot écraseraient le `lot-X.json` commun. Le regroupement par lot se fait au script après coup, et l'auditeur reçoit la liste explicite des fichiers de son lot plutôt qu'un nom de lot.
- Lancer les sous-agents — réalisateurs comme auditeurs — par vagues de cinq, jamais dix d'un coup : au-delà, le fournisseur rend des 429 « too many concurrent requests » sur une partie des tâches, parfois au milieu d'une extraction déjà commencée. Un 429 n'est pas un échec de contenu — relancer la tâche telle quelle à effectif réduit, sans réécrire la consigne ; réécrire la consigne sur un échec de transport fait perdre la seule chose qui marchait. Avant de relancer, lire le fichier de sortie : une tâche peut avoir écrit son verdict avant d'échouer sur la réponse finale. Compléter au retour des premières ; les tâches d'un même lot se poursuivent sans attendre les autres lots.
- Le slug ne s'invente pas : le filename de l'attachment `text/markdown` de chaque inscription EST le slug. Le préparateur rend un tableau slug | octets et le pilote exige le compte d'inscriptions attendu, des tailles non nulles et des slugs conformes ; un item note sans attachment dans la collection n'est pas une inscription et ne compte pas dans l'écart.

### Auditer, corriger, fusionner

- Chaque réalisateur vérifie ses propres citations par sous-chaîne avant de rendre, écrit son JSON par `json.dump(..., ensure_ascii=False, indent=1)` — jamais de JSON à la main : les citations portent guillemets typographiques, LaTeX, chevrons et espaces fines — et ne rend que chemin, total, `slug:compte` et les documents dont il n'a rien pu tirer avec la raison. Aucun extrait dans la restitution : un extrait recopié dans la réponse du sous-agent revient dans le contexte du pilote.
- L'auditeur est toujours un agent différent du réalisateur. Il rejoue `scripts/audit-assertions.py` — `--selftest` **avant** application : un témoin sain doit passer et le même témoin altéré d'un caractère doit être signalé ; un vérificateur qui signale une citation saine se corrige, il ne se contourne pas — puis rend un rapport indexé `{"fautes": [{"fichier", "index", "slug", "champ", "motif", "detail"}], "total", "assertions_controlees", "temoin_ok"}`, `index` étant la position dans la liste du fichier : sans index stable, le correcteur ne sait pas quelle entrée rouvrir. Le dédoublonnage se fait entre tous les fichiers d'un même lot, jamais fichier par fichier.
- Le correcteur ne rouvre que les entrées signalées et re-copie la citation depuis le `.md` : une citation fautive ne se rafistole pas. Un `DOUBLON` d'extraction — la même entrée rendue deux fois — se retire : deux assertions **distinctes** appuyées sur le même passage restent légitimes, elles partageront un chunk à la création. Il ne s'auto-valide pas : l'auditeur repasse. Boucle audit → correction bornée à trois tours par lot, au-delà les fautes résiduelles se remontent telles quelles.
- La fusion est un script court : concaténation des fichiers de tranches, dédoublonnage exact sur (inscription_key, citation), tri par inscription_key. Le contrôle final est structurel — JSON valide, champs non vides, clés toutes dans les slugs du corpus, aucun doublon — et ne relit pas les contenus.

### Du JSON d'assertions aux chunks

Après l'extraction, le JSON d'assertions alimente le flux `chunk.py` **avant l'enregistrement des assertions et avant toute rédaction** (localisation, extraction, registration autour du cache `chunk.json`) : un chunk par citation exacte distincte, mutualisé entre les assertions qui citent le même passage — le compte des chunks suit les passages, non les affirmations. Les chunks créés sont ce que les chips de la note d'assertion citent ; les items Assertion sont enregistrés ensuite, puis la narration les cite par chip. La chaîne court alors en quatre étages et trois liens : narration → chip → Assertion → chip → Chunk → connexe → inscription. Le gestuel complet vit dans [chunks-narration.md](chunks-narration.md).

## Rédiger les narratives par tranches

Quand la rédaction se délègue, le pilote ne lit aucun document et n'écrit aucun contenu : il prépare des tranches par script, lance les rédacteurs, contrôle des comptes, assemble les chips par script, dépose et rend compte. Son contexte ne contient que des chemins, des comptes et des verdicts ; un brouillon entier ou un JSON de tranche collé dans la conversation le fait déborder.

### Préparer les tranches

- Le cache d'assertions ne porte pas d'`assertion_id` : la jointure avec le registre est **positionnelle** (même ordre de liste) et se vérifie avant tout usage — `registre[i].slug == assertions[i].inscription_key` et `sha1(assertions[i].assertion)[:12] == registre[i].phrase_sha1`. Un seul écart signale des caches désynchronisés : on s'arrête, on ne répare pas par déduction.
- La clé Zotero d'une inscription se lit dans le cache des chunks (`inscription_key` → `inscription_key_zotero`), jamais devinée du slug. Les métadonnées d'affichage (titre, éditeur, date) se récupèrent par l'API sur ces clés.
- Une tranche par narrative : périmètre de slugs figé, total d'assertions attendu contrôlé par narrative et par slug, aucune assertion présente dans deux tranches, aucune entrée sans citation ni localisation, chaque inscription du périmètre présente. Une tranche fait 50 à 160 Ko : elle se lit par script et par lots, jamais d'un bloc.
- Un rédacteur par narrative, tous en parallèle. Chacun reçoit le chemin de SA tranche et d'elle seule, son fil éditorial, les règles de matière et son chemin de sortie.

### Règles de matière du rédacteur

- Écrire à partir des seules assertions de la tranche ; les champs de métadonnées servent à s'orienter, jamais à introduire un fait absent.
- Noms, dates, chiffres et seuils recopiés tels quels : aucune correction, aucun arrondi, aucune conversion.
- Aucune déduction, causalité ou intention prêtée à un acteur que l'assertion n'énonce pas. Une lecture d'ensemble est permise, un fait nouveau non.
- Chaque phrase porte au moins une assertion ; pas de phrase orpheline, pas de transition non sourcée, pas de commentaire sur les sources.
- Guillemets seulement sur une sous-chaîne exacte du champ `citation` de l'assertion citée ; sinon pas de guillemets.
- h2 seul, pas de tableau, pas de liste sauf si la liste est l'objet ; prose suivie, registre sobre, aucun méta-discours.
- Sortie JSON par blocs et par phrases avec la liste des `assertions` de chaque phrase, écrite par `json.dump(ensure_ascii=False, indent=1)` : aucun HTML, aucun chip, c'est le pilote qui les pose.

### Contrôle de forme puis audit

- Le contrôle de forme est un script, avant tout audit : identifiants existants et appartenant à la tranche, 100 % des phrases sourcées, aucune phrase vide, aucun doublon, bornes de longueur, h2 de tête si la narrative en compte, aucun HTML. Donner au contrôle une borne un peu plus large que la consigne du rédacteur, pour laisser une marge de correction sans repasser par la rédaction. Le verdict liste (narrative, bloc, phrase, motif), jamais le texte fautif.
- L'auditeur est toujours un agent différent du rédacteur, un par narrative : il reçoit la tranche et le brouillon, rend des fautes indexées (bloc, phrase) avec un motif — `NON_ATTESTEE`, `FAIT_HORS_SOURCE`, `CITATION_REFORMULEE`, `ASSERTION_HORS_TRANCHE`, `PHRASE_NON_SOURCEE`, `DOUBLON`, `STYLE` — et ne réécrit rien. Il valide d'abord son contrôle sur une phrase qu'il a vérifiée saine ; un contrôle qui signale une phrase juste se corrige.
- Reprise des seules phrases signalées, confiée à un correcteur distinct de l'auditeur : il ne rouvre que les phrases fautives, peut changer la citation plutôt que le texte quand la phrase est juste, et vérifie par comparaison que le reste du fichier est inchangé. Deux tours maximum par narrative ; au-delà, les fautes résiduelles remontent telles quelles. L'auditeur repasse ensuite sur l'ensemble du brouillon — une correction peut introduire une régression — et réécrit son verdict. Le compte rendu final est un tableau de comptes (mots, phrases, assertions citées, assertions inutilisées, fautes corrigées), jamais un extrait.

### Pièges

- La pagination MinerU n'est pas garantie dans le `.md` : sonder le corpus par script avant de l'exiger (marqueurs `p. N`, `<!-- page`, ligne de chiffre isolée). Si elle manque, la localisation est le **titre de section exact, recopié tel quel** — niveau 1 comme niveau 2, certains documents n'ayant aucun `##` — et jamais vide. Exiger « p. N » sans ce sondage fait rendre des localisations inventées par les sous-agents ; l'auditeur, lui, accepte un titre présent n'importe où dans le document, préfixe `#` retiré.
- La citation se copie **exactement** du document (verbatim, ponctuation comprise), elle n'est jamais reformulée : une citation reformulée casse la déduplication du script et fausse le chunk.
- **Vérifier programmatiquement chaque citation livrée par un sous-agent contre le `.md` source avant de consommer le lot** : même sous contrainte explicite, un sous-agent rend des citations réassemblées — séparateurs inventés entre items de liste, reformulations légères, intertitres omis. Le test : découper la citation sur la chaîne `[…]` puis sur les sauts de ligne, chaque segment doit se retrouver dans le document à la comparaison près des espaces. Une citation discontinue se répare en collation de segments exacts du document joints par `[…]`, intertitres compris — le `.md` est le document, ses `##` compris. L'outil de référence est `scripts/audit-assertions.py`.
- **Valider le vérificateur sur une citation connue verbatim avant de croire ses négatifs** : une erreur dans son découpage (classe de caractères au lieu de la chaîne littérale `[…]`) produit des faux écarts qui font réparer des citations saines.
- Un lot volumineux (trois documents de plus de 150 Ko) prend plusieurs minutes de plus que les autres : les sous-agents rendent la main un à un, traiter chaque lot à son retour plutôt que d'attendre l'ensemble.
