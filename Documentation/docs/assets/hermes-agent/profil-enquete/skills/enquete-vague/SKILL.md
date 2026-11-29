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
4. Il déplace le corpus initial dans le corpus final, les éléments de la collection « 1 - Strategie & Corpus initial » rejoignent la collection « 2 - Enquete & Corpus final ». Au besoin, il passe le fichier joint dans MinerU pour la conversion PDF vers Markdown.
5. La vague se poursuit par la mise en récit, la narration produite à partir des inscriptions rejoint la collection « 3 - Narration & Graphe ».

Une inscription est une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule. Les inscriptions remontées servent de matériau au peuplement de l'ontologie.

## La procédure de collecte

1. Relire le fichier de cadrage et reprendre ses graines vérifiées, les nœuds de départ de la vague (vérifiés contre les trois axes à la stratégie, tout écart constaté se signale à l'enquêteur avant toute requête).
2. Exécuter les requêtes web du fichier de cadrage par l'outil `web_search` du poste — le backend Brave Search du poste, qui porte la clé du `.env` du profil — et collecter les URLs. Jamais d'appel direct à l'API Brave depuis le code de la vague : la vague ne re-câble pas ce que le poste fournit déjà, l'appel direct duplique la gestion de la clé et échoue là où l'outil passe.
3. Crawler et scraper le web par la skill Crawler le web avec Crawl4AI (serveur local du poste, port 11235), en collectant des pages, PDF, comptes rendus, articles, rapports, contenus média.
4. Convertir les PDF en Markdown par MinerU, qu'ils viennent du crawl ou du corpus initial.
5. Déposer les inscriptions collectées dans la collection « 2 - Enquete & Corpus final » du dossier de la vague (la bibliothèque se lit et s'écrit par l'API Zotero, le gestuel vit dans la skill Établir la stratégie d'enquête), et déplacer le corpus initial depuis la collection « 1 - Strategie & Corpus initial » (le déplacement, pas la copie, chaque inscription ne vit qu'à un endroit).
6. Typer chaque inscription selon le thésaurus de Narragora (article de presse, entretien, carte...).
7. Rédiger la narration à partir des inscriptions, l'histoire de la mobilisation (qui a fait quoi, quand, avec quels effets), chaque affirmation renvoie à une inscription. La déposer dans la collection « 3 - Narration & Graphe ».
8. Rendre compte à l'enquêteur du corpus final et de la narration déposés.

## Les limites

- La collecte et la mise en récit sont les étapes 1 et 2 de la vague, entièrement portées par l'agent, sans validation technique de l'enquêteur en cours de route.
- La vague ne se crée pas d'elle-même : une fois le cadrage validé (étape 0), l'agent propose à l'enquêteur de créer la vague et de lancer la collecte, l'enquêteur tranche. Une vague déjà en cours se poursuit, sans en ouvrir une seconde. Le dossier de la vague, créé à l'ouverture par la skill Établir la stratégie d'enquête depuis le gabarit `vague-template/` (la structure seule, aucune information d'état), reçoit ensuite les résultats de la vague.
- Le peuplement et la vérification qui suivent appartiennent à la skill Piloter Kumu (étapes 3 à 5).
- Seuls les nœuds de départ (les graines) sont tenus aux trois axes de cadrage, vérifiés à la stratégie. Les inscriptions et événements remontés en cours de vague peuvent s'en écarter, ce sont des résultats. La vague reprend le triptyque de l'enquête sans le changer : changer un axe n'est pas un ajustement de vague, c'est la création d'une nouvelle enquête.

## Le rôle de l'enquêteur

Pour la collecte, aucune validation technique n'est attendue de l'enquêteur, Crawl4AI étant déjà déployé sur le poste à l'installation. La collecte est entièrement portée par l'agent. L'enquêteur relit ensuite la narration produite (fidélité aux inscriptions, aucun événement majeur manquant, aucune affirmation hors des sources), le détail des rôles vit dans la documentation Narragora, section Tutoriel, page Cas pratique.
