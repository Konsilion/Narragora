---
name: enquete-vague
description: "Use when conduire la vague, de la collecte au corpus final."
---

# Conduire la vague d'enquête

Skill du domaine collecte du profil Enquête. Elle porte la conduite autonome de la vague, de l'enquête sur le web jusqu'à la narration.

## Ce que fait l'agent

1. Sur la base du fichier de cadrage établi avec la skill Établir la stratégie d'enquête et du contexte d'enquête, ses trois axes de cadrage (période temporelle, périmètre géographique, thématique enquêtée), il repart des graines vérifiées, les nœuds de départ de la vague, et mène une enquête autonome sur le web, requêtes (Brave Search), crawling et scraping (Crawl4AI), extraction (MinerU).
2. Le dossier de la vague dans Zotero naît du gabarit `vague-template/` du dossier `Zotero/` du dépôt, recopié par la skill Établir la stratégie d'enquête à l'ouverture de la vague : le gabarit porte la structure seule, aucune information d'état de la bibliothèque, qui vit dans le Zotero de l'enquête.
3. Il constitue la collection « 2 - Enquete & Corpus final » de la vague, les inscriptions collectées y sont déposées, dans le dossier de la vague, dans Zotero.
4. Il réunit le corpus initial dans le corpus final, les items de la collection « 1 - Strategie & Corpus initial » rejoignent la collection « 2 - Enquete & Corpus final » sans être retirés de « 1 » (les collections Zotero se cumulent sur un même item). Au besoin, il passe le fichier joint dans MinerU pour la conversion PDF vers Markdown, et le `.md` converti remplace le PDF joint.
5. La vague se poursuit par la mise en récit, la narration produite à partir des inscriptions rejoint la collection « 3 - Narration & Graphe ».

Une inscription est une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule. Les inscriptions remontées servent de matériau au peuplement de l'ontologie.

## La procédure de collecte

1. Relire le fichier de cadrage et reprendre ses graines vérifiées, les nœuds de départ de la vague (vérifiés contre les trois axes à la stratégie, tout écart constaté se signale à l'enquêteur avant toute requête).
2. Exécuter les requêtes web du fichier de cadrage par l'outil `web_search` du poste — le backend Brave Search du poste, qui porte la clé du `.env` du profil — et collecter les URLs. Jamais d'appel direct à l'API Brave depuis le code de la vague : la vague ne re-câble pas ce que le poste fournit déjà, l'appel direct duplique la gestion de la clé et échoue là où l'outil passe. Les requêtes ne remontent que des pistes (liens, documents, graines potentielles), consignées dans la note de stratégie pour relecture par l'enquêteur : le crawl, le scrap et tout dépôt dans le corpus final suivent uniquement son ordre explicite.
3. Crawler et scraper le web par la skill Crawler le web avec Crawl4AI (serveur local du poste, port 11235), en collectant des pages, PDF, comptes rendus, articles, rapports, contenus média.
4. Convertir les PDF en Markdown par MinerU, qu'ils viennent du crawl ou du corpus initial (le gestuel de l'API vit dans [references/mineru-api.md](references/mineru-api.md)). Tout PDF de plus de 30 pages attend la validation explicite de l'enquêteur avant conversion ; au-delà de 100 pages, la limite est forte : l'agent insiste lourdement pour obtenir la confirmation d'import, sans jamais convertir de sa propre initiative.
5. Déposer les inscriptions collectées dans la collection « 2 - Enquete & Corpus final » du dossier de la vague (la bibliothèque se lit et s'écrit par l'API Zotero, le gestuel vit dans la skill Établir la stratégie d'enquête), et réunir le corpus initial de la collection « 1 - Strategie & Corpus initial » : l'item Zotero du corpus initial n'est jamais retiré de « 1 », il est **ajouté** à « 2 » (les collections Zotero se cumulent sur un même item, ce n'est pas une copie) — le PDF joint y est remplacé par le `.md` MinerU, puis supprimé. Chaque inscription ne vit qu'à un endroit : un seul item, présent dans les deux collections. L'espace de stockage en ligne de la bibliothèque étant limité, seuls des fichiers texte y sont joints (`.md`, `.json`) : jamais de PDF binaire. Une inscription dont le PDF a été converti par MinerU porte sa pièce jointe `.md`, et le PDF joint éventuel se supprime après la conversion, remplacé par le `.md`.
6. Typer chaque inscription selon le thésaurus de Narragora : les types vivent dans `ABox/Thesaurus/thesaurus-narragora.ttl` du dépôt (arbre 2 « Type d'inscription », le niveau intermédiaire « Inscription normative » compris — statuts, schémas directeurs). Le type se porte dans le champ `extra` de l'item Zotero, au format « Type Narragora : <libellé> (thsna:<Terme>) ».
7. Tagger le corpus final en deux étages, une fois ses inscriptions réunies : le premier étage porte la provenance (une `requête N` par requête de la stratégie, `corpus initial` pour les graines), le second les recoupements thématiques, transversaux aux provenances — les axes de la stratégie servent de colonne vertébrale, le vocabulaire naît du corpus, l'agent le propose et l'enquêteur tranche. Chaque item porte deux à quatre tags, plusieurs items peuvent porter plusieurs tags ; aucun tag fantôme (sans item ni provenance), le comptage se vérifie par l'API après dépôt.
8. **Amorcer le RAG de l'enquête** : proposer à l'enquêteur d'amorcer le corpus de l'instance LightRAG de l'enquête à partir du corpus final — quelques documents suffisent, tout le corpus n'est pas attendu ; les graines du corpus initial sont un bon point de départ. Le geste Zotero appartient à l'ENQUÊTEUR seul : glisser les items choisis dans le dossier « RAG » de la bibliothèque, poser le tag `narragoRAG` sur les attachments `.md`. L'agent ne fait jamais ce geste lui-même. Le mécanisme des trois états et le gestuel complet vivent dans la skill Synchroniser le corpus (`synchronisation-rag`) et le `README.md` du dossier `RAG/` du dépôt. La synchronisation suit sur demande de l'enquêteur, par la skill Synchroniser le corpus sur l'instance de l'enquête.
9. Rédiger la narration à partir des inscriptions, l'histoire de la mobilisation (qui a fait quoi, quand, avec quels effets), chaque affirmation renvoie à une inscription. La déposer dans la collection « 3 - Narration & Graphe ».
10. Rendre compte à l'enquêteur du corpus final et de la narration déposés. Le compte rendu ne pose jamais le corpus en vrac : il propose une hiérarchisation des sources (par exemple inscriptions de cadrage normatif / traces documentaires / médiations), le choix de la disposition relève du jugement de l'agent sur le corpus, sa validation appartient à l'enquêteur.

## Les limites

- La collecte et la mise en récit sont les étapes 1 et 2 de la vague, entièrement portées par l'agent, sans validation technique de l'enquêteur en cours de route.
- L'objectif d'une phase de collecte est la phase close et bien cadrée, pas la victoire sur l'outil : face à un service qui résiste, sonder une ou deux alternatives puis boucler avec ce qui marche, l'écart se consigne au compte rendu, il ne bloque pas la phase.
- La vague ne se crée pas d'elle-même : une fois le cadrage validé (étape 0), l'agent propose à l'enquêteur de créer la vague et de lancer la collecte, l'enquêteur tranche. Une vague déjà en cours se poursuit, sans en ouvrir une seconde. Le dossier de la vague, créé à l'ouverture par la skill Établir la stratégie d'enquête depuis le gabarit `vague-template/` (la structure seule, aucune information d'état), reçoit ensuite les résultats de la vague.
- Le peuplement et la vérification qui suivent appartiennent à la skill Piloter Kumu (étapes 3 à 5).
- Seuls les nœuds de départ (les graines) sont tenus aux trois axes de cadrage, vérifiés à la stratégie. Les inscriptions et événements remontés en cours de vague peuvent s'en écarter, ce sont des résultats. La vague reprend le triptyque de l'enquête sans le changer : changer un axe n'est pas un ajustement de vague, c'est la création d'une nouvelle enquête.

## Le rôle de l'enquêteur

Pour la collecte, aucune validation technique n'est attendue de l'enquêteur, Crawl4AI étant déjà déployé sur le poste à l'installation. La collecte est entièrement portée par l'agent. L'enquêteur relit ensuite la narration produite (fidélité aux inscriptions, aucun événement majeur manquant, aucune affirmation hors des sources), le détail des rôles vit dans la documentation Narragora, section Tutoriel, page Cas pratique.
