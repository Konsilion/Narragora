# Crawl4ai : le crawling du web

Crawl4ai est le serveur de crawling et de scraping du web — le rôle du service dans le dispositif : [Outils & usages](../../installation/outils.md#crawl4ai) ; son usage à l'étape de collecte : la skill [Enquêter](profils-enquete/skills/enqueter.md).

## Rien à installer à la main

L'agent l'installe à la demande lors de la première vague d'enquête, sous forme de serveur **auto-hébergé dans un conteneur Docker** (image officielle `unclecode/crawl4ai`, port `11235`). Le seul prérequis est d'avoir **Docker** et **docker compose** installés sur le poste (voir [les prérequis](../../installation/prerequis.md)).

Validez le lancement du conteneur quand l'agent le propose : c'est le comportement attendu. Rien d'autre à faire, l'agent fait le reste.

??? note "Alternatives possibles"

    D'autres outils de crawling (ex. Scrapy, Playwright, Firecrawl) pourraient alimenter cette étape. Ils ne sont **pas disponibles** dans le dispositif actuel : la preuve de concept (POC) est branchée sur Crawl4ai, seul service testé et intégré.

Votre poste est prêt pour la collecte : les services locaux sont terminés, les clés des services en ligne se branchent dans le `.env` de Hermes (voir [Brave Search](brave-search.md)).
