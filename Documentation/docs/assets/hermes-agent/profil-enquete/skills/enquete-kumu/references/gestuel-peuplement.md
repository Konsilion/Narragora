# Le gestuel du peuplement

Gestuel d'appel du script de peuplement `peupler-individus.py` du dossier `tools/` de la distribution. La docstring du script est sa documentation officielle : elle porte le détail mécanique (clés de fusion, gardes, formats de cache), cette référence n'en paraphrase rien, elle donne le geste et renvoie.

## L'appel de base

L'appel complet reçoit la narration en markdown avec ses chips, `--vague` l'ID de la vague, `--fragments` le registre sauvegardé par la vague à la création des fragments. Le double stockage (`individus.ttl` + `import-kumu.xlsx`) et le typage fin des acteurs sont décrits dans le corps de la skill [Piloter Kumu](../SKILL.md).

## Les homonymes ne peuplent plus en double

Deux règles de bon sens, l'une par vague, l'autre entre les vagues :

- **Intra-vague** : deux entités de même label dans la même extraction ne peuplent qu'un individu. Le suffixe « -2 » ne s'applique plus par défaut, il ne tire que sur les collisions résiduelles vraies, chacune avec avertissement.
- **Inter-vagues** : un acteur, lieu ou inscription déjà peuplé par une vague antérieure est **réutilisé** — son IRI existant sert, il n'est pas redéclaré et sa vague d'origine reste la sienne (décision du professionnel : blocs de vagues propres, pas de seconde `nar:deVague`). Son typage stocké gagne : une nature divergente produit un avertissement, jamais un second type. Une note nouvelle est appendée en commentaire, l'addition pure. Les événements ne se réutilisent jamais : un événement est propre à sa vague.

Le bilan du script liste fusions et réutilisations. Un suspect de quasi-doublon (label presque identique) ne fusionne jamais automatiquement : il produit un avertissement « à vérifier dans Kumu », et le contrôle v de `verifier-individus.py` liste les homonymes au vérificateur.

## Les options utiles à l'enquête

- `--sections` : force l'extraction par sections de la narration. Au-delà d'un seuil automatique, le découpage s'active seul — une longue narration se peuplait mal en une seule passe.
- `--gleaning` : une relance unique « qu'as-tu manqué » après l'extraction, pour rattraper l'entité oubliée. Ignoré en mode sections avec avertissement (décision du professionnel : une relance par section coûterait trop cher).
- Cache de l'appel : le JSON brut de l'extraction est conservé à côté du ttl. Un re-run repart du cache, sans réseau ni clé — un peuplement qui échoue à la validation se rejoue sans repayer l'appel. `--force-llm` ignore le cache et rappelle le modèle.

## Le re-run

Une vague déjà enregistrée se relance sans risque : la branche idempotente n'appelle pas l'API et n'append rien, elle régénère l'export Kumu seul. C'est aussi le gestuel de régénération de l'export après une correction manuelle du ttl.
