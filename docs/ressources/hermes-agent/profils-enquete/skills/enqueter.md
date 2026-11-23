---
title: Enquêter
---

# Enquêter

Deuxième skill du profil : elle couvre l'[étape 1 du cas pratique](../../../../tutoriel/cas-pratique.md#etape-1-enqueter-sur-le-web), la collecte des inscriptions sur le web.

<div class="step-tools" markdown>
<span class="tool-tag">Brave Search</span>
<span class="tool-sep" aria-hidden="true">→</span>
<span class="tool-tag">Crawl4ai</span>
<span class="tool-sep" aria-hidden="true">→</span>
<span class="tool-tag">MinerU</span>
</div>

## Ce que fait l'agent

1. Il exécute les requêtes web corrigées (**Brave Search**) et collecte les URLs.
2. Il crawl et scrape le web (**Crawl4ai**) : pages, PDF, comptes rendus, articles, rapports, contenus média.
3. Les PDF trouvés sont convertis en Markdown (**MinerU**).

**Résultat : un ensemble d'inscriptions** déposées dans le dossier de la vague, dans Zotero.

## Le rôle de l'enquêteur

Pour cette étape, l'humain valide le lancement du conteneur Crawl4ai quand l'agent le propose à la première vague (comportement attendu) ; la collecte elle-même est entièrement portée par l'agent.

Une **inscription** est une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule ; les inscriptions remontées alimentent la skill [Mettre en récit](mettre-en-recit.md).
