# Narragora

Narragora est un **assistant IA de cartographie des controverses**. Il conduit des enquêtes par vagues, met en graphe les récits de l'enquête sur le socle du CIDOC CRM, et rend les controverses lisibles par l'analyse de réseaux (Social Network Analysis, SNA).

Ce dépôt est le **dépôt officiel** de Narragora, son point de convergence. Il porte la documentation du dispositif, chaque enquête vit dans un dépôt créé depuis le template officiel des enquêtes (<https://github.com/Konsilion/narragora-enquete>), qui embarque une documentation Zensical vierge, propre à l'enquête, selon la grammaire Git du protocole d'enquête (voir la [logique système](Bases%20de%20connaissance/Documentation/docs/pages/dispositif/logique-systeme/logique-systeme.md)).

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `TBox/`, `ABox/` | Le paquet ontologique, à la racine du dépôt (voir ci-dessous) |
| `Bases de connaissance/` | La catégorie de la doctrine, que tout dépôt Narragora ou enquête porte |
| `Bases de connaissance/Documentation/` | La documentation complète de Narragora (site Zensical) |
| `Hermes Agent/` | Les éléments Hermes du dépôt (la distribution installable du profil Narragora, sa stack et ses outils, le miroir de maintenance `enquete/`) |
| `Bases de connaissance/Documentation/mkdocs.yml`, `Bases de connaissance/Documentation/docs/includes/` | La configuration du site de documentation |
| `Bases de connaissance/Bibliotheque/` | La base « Bibliotheque/ » de la doctrine, le lien Zotero du dépôt officiel (groupe « narragora ») et le gabarit `vague-template/` |
| `Bases de connaissance/Bibliotheque/RAG/` | L'instance LightRAG du dépôt, corpus de la Documentation (les dépôts d'enquête y logent leur corpus), mutualisée entre les membres (voir son [README](Bases%20de%20connaissance/Bibliotheque/RAG/README.md)) |
| `Hermes Agent/profil-narragora/`, `Hermes Agent/enquete/` | Les dossiers Hermes Agent du dépôt, précisions propres au dépôt sur les skills du profil (add-ons dans `Hermes Agent/profil-narragora/`, miroirs de nom des skills officielles) et documents libres de l'équipe (`Hermes Agent/enquete/`) |

## Le paquet ontologique

Le paquet vit à la racine du dépôt, en deux dossiers.

- `TBox/narragora-ontologie.ttl` : le pont, c'est-à-dire la TBox de Narragora. Il importe le CIDOC CRM 7.1.3, ses extensions (CRMsci, CRMinf, CRMgeo, CRMdig), le module narratif NOnt, le module Git et OWL-Time, avec des versions épinglées. Le catalog Protégé (`catalog-v001.xml`) vit à côté, Protégé le résout depuis le dossier du fichier chargé.
- `TBox/Imports/` : les copies locales des ontologies importées, gelées. Une seule copie physique du CIDOC CRM sert tout le paquet.
- `TBox/Imports/Imports_Locaux/` : les modules maison de Narragora, les imports vivants, le module narratif NOnt et le module Git.
- `ABox/commits.ttl` : l'ABox d'introspection du dépôt. Le script `recenser-commits.py` (outils de maintenance du miroir `enquete/`) la régénère depuis `git log`.
- `ABox/individus.ttl` : le vocabulaire et les individus des vagues d'enquête.
- `ABox/Thesaurus/thesaurus-narragora.ttl` : le thésaurus de Narragora, fichier de données. Il se charge à côté du pont dans Protégé, jamais importé par lui.

## Documentation

Ce README ne reprend pas le contenu de la documentation. Il renvoie vers ses pages d'entrée.

- [Présentation de Narragora](Bases%20de%20connaissance/Documentation/docs/pages/dispositif/presentation.md)
- [Logique système](Bases%20de%20connaissance/Documentation/docs/pages/dispositif/logique-systeme/logique-systeme.md)
- [Ontologies mobilisées](Bases%20de%20connaissance/Documentation/docs/pages/ressources/ontologies/pont-ontologies.md)
- [Installer Narragora](Bases%20de%20connaissance/Documentation/docs/pages/installation/prerequis.md)
- [Tutoriel, une vague d'enquête de bout en bout](Bases%20de%20connaissance/Documentation/docs/pages/tutoriel/mener-vague-enquete.md)
- [Glossaire](Bases%20de%20connaissance/Documentation/docs/pages/ressources/glossaire.md)

Le site se construit avec `zensical build --strict` et se consulte avec `zensical serve`.
