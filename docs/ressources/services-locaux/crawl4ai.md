# Crawl4AI : le crawling du web

Crawl4AI est le serveur de **crawling et de scraping du web** de Narragora. Il ramène à l'étape de collecte le contenu des URLs retenues par la stratégie d'enquête. Le déploiement et le paramétrage de la stack vivent sur [Docker compose](docker-compose.md).

## Présentation

Le crawling et le scraping du web ramènent les inscriptions depuis les URLs identifiées à l'étape de stratégie. Crawl4AI est un serveur **auto-hébergé dans un conteneur Docker**, installé **à la demande** par l'agent, à la première vague d'enquête. C'est le seul service de la stack qui n'existe pas sur le poste après l'installation. Le conteneur est déclaré sous un profil Docker Compose, activé seulement quand le service est demandé. Son usage à l'étape de collecte est détaillé dans la skill [Enquêter](../hermes-agent/profils-enquete/skills/enqueter.md).

## Installation & vérification

Crawl4AI n'est pas déployé à l'installation du poste. Le service est **installé à la demande à la première vague d'enquête**, quand l'agent le propose. Validez le lancement du conteneur à ce moment-là. C'est le comportement attendu. Rien d'autre à faire, l'agent fait le reste. Le gestuel complet de vérification vit sur [Docker compose](docker-compose.md#4-verifier-les-services), la probe propre au service :

```bash
curl -s http://localhost:11235/health
```

## Alternatives potentielles

D'autres outils de crawling (ex. Scrapy, Playwright, Firecrawl) pourraient alimenter l'étape de collecte. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Crawl4AI, seul service testé et intégré.
