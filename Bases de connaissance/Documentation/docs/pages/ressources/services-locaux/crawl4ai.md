# Crawl4AI : le crawling du web

Crawl4AI est le serveur de **crawling et de scraping du web** de Narragora. Il ramène à l'étape de collecte le contenu des URLs retenues par la stratégie d'enquête. Le déploiement et le paramétrage de la stack vivent sur [La stack Narragora](docker-compose/narragora.md), le gestuel de gestion du service dans [Crawl4AI](../hermes-agent/profil-narragora/skills/stack-docker/crawl4ai.md) de la section Stack docker.

## Présentation

Le crawling et le scraping du web ramènent les inscriptions depuis les URLs identifiées à l'étape de stratégie. Crawl4AI est un serveur **auto-hébergé dans un conteneur Docker**, déployé **avec le reste de la stack à l'installation du poste**. La première vague d'enquête le mobilise tel quel, sans déploiement supplémentaire. Son usage est détaillé dans la skill [Conduire la vague d'enquête](../hermes-agent/profil-narragora/skills/enquete-vague.md).

## Installation & vérification

Rien à installer à la main. Crawl4AI est déployé **avec le reste de la stack** à l'installation du poste, service après service. Une fois la stack démarrée, le service est prêt, aucune validation n'est attendue de votre part. Le gestuel complet de vérification vit sur [La stack Narragora](docker-compose/narragora.md#5-verifier-la-stack), la probe propre au service :

```bash
curl -s http://localhost:11235/health
```

Le serveur exige un jeton depuis sa version 0.9. Sans jeton configuré, il écoute uniquement à l'intérieur de son conteneur et le port publié reste muet (« connection reset »), bien que le conteneur paraisse sain. Le jeton est une valeur privée du poste, générée au déploiement dans le `.env` de la stack (`CRAWL4AI_API_TOKEN`). Toute requête au-delà de la probe de santé le porte en en-tête `Authorization: Bearer <jeton>`.

## Le réglage max_depth=2

La profondeur de crawl se règle **dans la requête**, par la stratégie de deep-crawling. Le paramètre vit dans `deep_crawl_strategy`, la page de départ compte pour la profondeur 0 (avec `max_depth: 2`, le crawl ramène la page de départ plus deux niveaux de liens).

Le deep-crawling est **désactivé par défaut** sur le serveur Docker, une requête avec `deep_crawl_strategy` renvoie HTTP 400. L'activation se fait par la variable `CRAWL4AI_ALLOW_DEEP_CRAWL=true`, fixée par le compose de la stack dès l'installation (le compose officiel fixe la variable lui-même, une valeur posée dans le `.env` serait ignorée sur ce point). La doc officielle du [self-hosting](https://docs.crawl4ai.com/core/self-hosting/){: target="_blank"} en porte le détail.

La requête POST au serveur (`http://localhost:11235/crawl`), avec le jeton en en-tête `Authorization: Bearer <jeton>` :

```json
{
  "urls": ["https://exemple.fr"],
  "crawler_config": {
    "type": "CrawlerRunConfig",
    "params": {
      "deep_crawl_strategy": {
        "type": "BFSDeepCrawlStrategy",
        "params": {
          "max_depth": 2
        }
      }
    }
  }
}
```

Deux règles du serveur (doc officielle) :

- une seule URL de départ par requête de deep-crawl, portée dans `urls`, jamais dans `crawler_configs`,
- `max_depth` est borné par `limits.max_depth` du `config.yml` du serveur (défaut 5), la valeur demandée est silencieusement ramenée au plafond si elle le dépasse.

## Alternatives potentielles

D'autres outils de crawling (ex. Scrapy, Playwright, Firecrawl) pourraient alimenter l'étape de collecte. Ils ne sont **pas disponibles** dans Narragora actuel. La preuve de concept (POC) est branchée sur Crawl4AI, seul service testé et intégré.
