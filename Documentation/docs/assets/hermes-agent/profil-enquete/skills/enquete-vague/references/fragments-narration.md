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

- le script s'appelle par son chemin dans le clone d'installation du poste (dossier `tools/` de la distribution, `~/.narragora/officiel/narragora/Documentation/docs/assets/hermes-agent/profil-enquete/tools/`), comme les autres outils de vague — il ne s'installe pas dans le dépôt de l'enquête ;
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

## Le fragment côté « 2 - Apres Kumu »

La consolidation de la v2 peut créer de nouveaux fragments : les faits issus de la mise à jour passent par le même script, vers la collection « Fragments » du côté « 2 - Apres Kumu » (sous « Narratives »). La numérotation et la déduplication y suivent les mêmes règles, chaque fragment restant lié à son inscription du corpus final.

## Les pièges

- La citation est **verbatim** : une citation reformulée casse la déduplication exacte et fausse le fragment — la copier du document, ponctuation comprise.
- Ne pas confondre les clés dans l'appel : `--collection` reçoit la collection « Fragments » de la vague, `--corpus` la collection du corpus final — l'inversion rejette tous les faits.
- Ne pas créer de fragment à la main quand le script échoue : corriger le JSON et relancer, l'idempotence rend le relancement sûr.
- La clé API ne s'affiche jamais dans la sortie, un compte rendu ou un commit — elle vit dans le `.env` du profil.
