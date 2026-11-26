# Narragora

Narragora est un dispositif d'enquête semi-automatique. Il conduit des enquêtes par vagues, met en graphe les récits de l'enquête sur le socle du CIDOC CRM, et rend le social lisible par l'analyse de réseaux (Social Network Analysis, SNA).

Ce dépôt est le **dépôt officiel** de Narragora, son point de convergence. Chaque enquête vit dans un fork de ce dépôt, selon la grammaire Git du protocole d'enquête (voir la [logique système](docs/dispositif/logique-systeme/logique-systeme.md)).

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `docs/` | La documentation complète de Narragora (site Zensical) |
| `docs/assets/narragora-ontologie/` | Le paquet ontologique (voir ci-dessous) |
| `mkdocs.yml`, `includes/` | La configuration du site de documentation |

## Le paquet ontologique

Le paquet vit dans `docs/assets/narragora-ontologie/`.

- `narragora-ontologie.ttl` : le pont, c'est-à-dire la TBox de Narragora. Il importe le CIDOC CRM 7.1.3, ses extensions (CRMsci, CRMinf, CRMgeo, CRMdig), le module narratif NOnt, le module Git et OWL-Time, avec des versions épinglées.
- `1 - Imports locaux/` : les copies locales des ontologies importées. Une seule copie physique du CIDOC CRM sert tout le paquet.
- `2 - Thesaurus/thesaurus-narragora.ttl` : le thésaurus de Narragora, fichier de données. Il se charge à côté du pont dans Protégé, jamais importé par lui.
- `3 - ABox/commits.ttl` : l'ABox d'introspection du dépôt. Le script `git2commits.py` la régénère depuis `git log`.
- `catalog-v001.xml` : le catalog Protégé. Il résout les imports sur les copies locales.

## Documentation

Ce README ne reprend pas le contenu de la documentation. Il renvoie vers ses pages d'entrée.

- [Présentation de Narragora](docs/dispositif/presentation.md)
- [Logique système](docs/dispositif/logique-systeme/logique-systeme.md)
- [Ontologies mobilisées](docs/ressources/ontologies/pont-ontologies.md)
- [Installer Narragora](docs/installation/prerequis.md)
- [Tutoriel, une vague d'enquête de bout en bout](docs/tutoriel/cas-pratique.md)
- [Glossaire](docs/ressources/glossaire.md)

Le site se construit avec `zensical build --strict` et se consulte avec `zensical serve` (127.0.0.1:8111).
