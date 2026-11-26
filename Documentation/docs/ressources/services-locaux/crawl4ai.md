# Crawl4AI : le crawling du web

Crawl4AI est le serveur de **crawling et de scraping du web** de Narragora. Il ramène à l'étape de collecte le contenu des URLs retenues par la stratégie d'enquête. Le déploiement et le paramétrage de la stack vivent sur [Docker compose – Copilot](docker-compose/copilot.md).

## Présentation

Le crawling et le scraping du web ramènent les inscriptions depuis les URLs identifiées à l'étape de stratégie. Crawl4AI est un serveur **auto-hébergé dans un conteneur Docker**, déployé **avec le reste de la stack à l'installation du poste**. La première vague d'enquête le mobilise tel quel, sans déploiement supplémentaire. Son usage est détaillé dans la skill [Conduire la vague d'enquête](../hermes-agent/profils-enquete/skills/enquete-vague.md).

## Installation & vérification

Rien à installer à la main. Crawl4AI est déployé **avec le reste de la stack** à l'installation du poste, service après service. Une fois la stack démarrée, le service est prêt, aucune validation n'est attendue de votre part. Le gestuel complet de vérification vit sur [Docker compose – Copilot](docker-compose/copilot.md#5-verifier-la-stack), la probe propre au service :

```bash
curl -s http://localhost:11235/health
```

## Alternatives potentielles

D'autres outils de crawling (ex. Scrapy, Playwright, Firecrawl) pourraient alimenter l'étape de collecte. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Crawl4AI, seul service testé et intégré.
