# Créer les fragments de la narration

Gestuel de création des fragments Zotero de la vague (étape 9, entre l'extraction des faits et la rédaction). La narration ne cite plus les inscriptions directement : chaque affirmation renvoie à un **fragment**, lui-même lié à l'inscription du corpus final. Le script `creer-fragments.py` du dossier `tools/` de la distribution est le pivot déterministe de la chaîne affirmation → fait → fragment → chip.

## Le fragment Zotero

Un fragment est un item Zotero dédié :

- itemType **document**, titre **« Fragment N »** — la numérotation suit la suite des fragments existants de la collection, jamais depuis zéro ;
- déposé dans la sous-collection **« Fragments »** de la vague (sous « Narratives », sous « 1 - Avant Kumu » de « 3 - Narration & Graphe ») ;
- portant les **mêmes métadonnées** que l'inscription citée (créateurs, champ `extra` « Type Narragora », date et éditeur si présents) — le rendu du chip reste celui de l'inscription ;
- lié à l'inscription par la relation **« connexe »** (`dc:relation`, visible des deux côtés) ;
- portant une **note enfant** avec la citation exacte en blockquote et la localisation (« Localisation : p. 12 »).

La chaîne tient d'un bout à l'autre : affirmation → fait extrait → fragment → chip de citation pointant le fragment ; le fragment renvoie à l'inscription, l'inscription vit dans le corpus final.

## Le JSON de faits

Le script consomme une liste plate de faits au schéma strict :

```json
[
  {
    "inscription_key": "ABCD1234",
    "citation": "le texte exact cité, verbatim, ponctuation comprise",
    "localisation": "p. 12",
    "fait": "ce que le passage atteste"
  }
]
```

- `inscription_key` : la clé de l'inscription du corpus final d'où le fait est extrait ;
- `citation` : **obligatoire** — le texte exact cité, copié verbatim du document, jamais reformulé ; c'est lui qui alimente le fragment ;
- `localisation` : **obligatoire** — la page du document d'origine (ou la section à défaut) ;
- `fait` : ce que l'affirmation retiendra du passage.

Un seul fait sans citation ou sans localisation **rejette le lot entier** : aucune création partielle. (L'objet `{"faits": [...]}` est aussi accepté.)

## L'appel du script

```bash
python3 tools/creer-fragments.py faits.json --group <valeur du .env> --collection <clé Fragments de la vague> --corpus <clé du corpus final>
```

- le script s'appelle par son chemin dans le clone d'installation du poste (dossier `tools/` de la distribution, `~/.narragora/officiel/narragora/"Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-enquete/tools/"`), comme les autres outils de vague — il ne s'installe pas dans le dépôt de l'enquête ;
- `--group` : l'identifiant du groupe Zotero, la valeur du `.env` du profil ;
- `--collection` : la clé de la sous-collection « Fragments » de la vague ;
- `--corpus` : la clé de la collection « 2 - Enquete & Corpus final » — chaque inscription y est vérifiée avant toute création ;
- la clé API se lit du `.env` du profil (`ZOTERO_API_KEY`), **jamais affichée**, jamais codée en dur ;
- `--json` en option, pour une sortie structurée avec les clés des fragments.

## Ce que le script garantit

- validation du lot **avant** toute écriture : un fait fautif rejette le lot entier, aucune création partielle ;
- chaque inscription vérifiée contre la collection du corpus final : une inscription introuvable ou hors corpus est une erreur du fait ;
- **déduplication exacte** par couple (inscription, citation identique au texte près) : un fragment déjà posé n'est pas recréé, la sortie est idempotente ;
- **numérotation à la suite** des fragments existants de la collection ;
- copie des métadonnées de l'inscription (créateurs, champ `extra`, date et éditeur si présents) ;
- relation « connexe » (`dc:relation`) **posée des deux côtés**, fragment et inscription ;
- **note enfant** créée sous le fragment : citation exacte en blockquote, localisation en paragraphe ;
- **vérification après création** : le script relit chaque fragment et sa note enfant, tout écart remonte en erreur ;
- codes de sortie : `0` réussite (créations ou idempotent, zéro erreur), `1` échec, `2` erreur d'usage.

## Le contrôle après exécution

1. Relire la sortie : une ligne par fait (créé / déjà ancré / erreur), puis le bilan. **Exit 0 exigé.**
2. Un fait en erreur **bloque la rédaction** : corriger le JSON de faits et relancer — le script est idempotent, les fragments déjà posés ne sont pas dupliqués.
3. Récupérer les clés des fragments créés (sortie `--json` ou relire la collection « Fragments » par l'API) : les chips de citation les citent, leur CSL JSON alimente le registre des notes (gestuel : [citations-narration.md](citations-narration.md)).
4. **Sauvegarder la sortie `--json`** : elle alimente le peuplement (argument `--fragments` du script de peuplement, le raccord vit dans la skill Piloter Kumu). Le gestuel : fichier texte (JSON) déposé avec les autres fichiers de travail de la vague, jamais dans le dépôt git de l'enquête tant que la vague n'est pas clôturée.

## La reprise d'une narration à l'ancienne doctrine

Une narration dont les chips pointent l'inscription directement (doctrine antérieure) se migre vers la chaîne fragments sans réécriture de zéro :

1. **Inventaire des chips** : décoder chaque `data-citation` de chaque note (`unquote` puis JSON, `citationItems[].uris[]`), relever la clé d'inscription visée et le `locator` éventuel. Vérifier chaque clé contre la collection du corpus final : tout chip hors corpus est un écart de doctrine à rendre à l'enquêteur **avant toute écriture**.
2. **Un fait par chip** : l'affirmation que le chip source devient le `fait`, la citation se copie verbatim du `.md` de l'inscription, la localisation se relève dans le document — le `locator` de l'ancien chip n'est qu'un indice de page à vérifier contre la pagination du markdown, jamais une valeur à recopier. Déléguer l'extraction note par note à des sous-agents (gestuel : [narration-corpus.md](narration-corpus.md)), en leur fournissant le relevé chip par chip. Quand le document visé par un chip n'atteste pas l'affirmation (chip pointant la mauvaise inscription), ne pas forcer le fait : re-sourcer sur ce que le document atteste réellement, signaler l'écart à l'enquêteur, et ajuster la phrase de la note à la réécriture pour qu'elle dise ce que le fragment atteste.
3. **Créer les fragments** par le script, puis **réécrire chaque note** : chips remplacés par des chips pointant les fragments, registre CSL repeuplé depuis le CSL JSON des fragments, PUT sur la note existante avec version à jour (gestuel : [citations-narration.md](citations-narration.md)).
4. **Construire le mapping chip → fragment par position** : la sortie `--json` du script suit l'ordre du lot, qui suit l'ordre des chips par note — apparier par position après avoir vérifié par paires que `inscription_key`, `citation` et `localisation` correspondent entre le lot et la sortie, avant de remplacer le moindre chip.

## Le fragment côté « 2 - Apres Kumu »

La consolidation de la v2 peut créer de nouveaux fragments : les faits issus de la mise à jour passent par le même script, vers la collection « Fragments » du côté « 2 - Apres Kumu » (sous « Narratives »). La numérotation et la déduplication y suivent les mêmes règles, chaque fragment restant lié à son inscription du corpus final.

## Le retitrage d'un fragment (correction de numérotation)

Le retrait d'un fragment laisse un trou dans la série (« Fragment 2 » en tête après la perte du « 1 »). La correction privilégiée est **minimale, jamais une renumérotation générale** : décaler le fragment que l'enquêteur désigne dans le trou, tout le reste de la série reste en place. Toujours proposer le retitrage et laisser l'enquêteur arbitrer quel fragment décale.

- relire l'item complet par l'API (GET), modifier uniquement le `title`, puis PUT versionné (`If-Unmodified-Since-Version`) avec le **JSON complet de `data`** — l'API Zotero refuse un PUT partiel (« 'itemType' property not provided ») ; retirer `key` et `version` du corps envoyé ;
- relire l'item après écriture : titre conforme, champ `extra` (Type/Citation Narragora) intact ;
- mettre à jour le registre sauvegardé (la sortie `--json` du script, champ `fragment_titre`) — le peuplement s'y raccorde par la **clé** du fragment, qui ne change pas ;
- rien d'autre ne bouge : les chips de citation des notes pointent la clé du fragment, pas son titre — la narration n'est pas à réécrire.

## Les pièges

- La citation est **verbatim** : une citation reformulée casse la déduplication exacte et fausse le fragment — la copier du document, ponctuation comprise.
- Ne pas confondre les clés dans l'appel : `--collection` reçoit la collection « Fragments » de la vague, `--corpus` la collection du corpus final — l'inversion rejette tous les faits.
- Ne pas créer de fragment à la main quand le script échoue : corriger le JSON et relancer, l'idempotence rend le relancement sûr.
- Un fragment prototype posé à la main (sans ligne « Citation Narragora » dans son `extra`) compte pour la numérotation à la suite mais pas pour la déduplication : la numérotation repart après lui, il ne se recrée ni ne se modifie. Son retrait n'appartient qu'à l'enquêteur ; le retrait propre va dans l'ordre : retirer la relation `dc:relation` côté inscription (GET de l'inscription, retrait de l'URI du fragment de la liste des relations, PUT versionné), puis `DELETE /items/<clé>` versionné de l'item — un DELETE sans retrait préalable de la relation laisse une référence morte côté inscription.
- La ligne « Type Narragora : <libellé> (thsna:<Terme>) » d'une inscription doit rester seule sur sa ligne et close à la parenthèse : tout texte ajouté après (annotation « graine », commentaire) casse le parse du type par le script et rend `inscription_type` null dans la sortie `--json` — le raccord ABox du peuplement s'en trouve amputé pour tous les faits de cette inscription.
- La clé API ne s'affiche jamais dans la sortie, un compte rendu ou un commit — elle vit dans le `.env` du profil.
- Un trou de numérotation ne se comble pas d'office : la renumérotation générale casse le mapping positionnel lot ↔ sortie du gestuel de reprise et ouvre des collisions de déduplication — proposer le retitrage minimal d'un seul fragment (section « Le retitrage d'un fragment ») et laisser l'enquêteur choisir lequel.
