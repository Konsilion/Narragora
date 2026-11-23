---
title: Profils & services
---

# Les profils du dispositif et l'installation des services

Le dispositif compte **deux profils Hermes** : le **profil Enquête**, qui conduit les vagues d'enquête (stratégie, collecte, narration, peuplement, surveillance de l'ontologie), et le **profil Copilot**, qui accompagne le travail autour du dispositif (documentation, ontologies, mémoire). Chacun est un dossier sous `.hermes/profiles/` embarquant les fichiers `SOUL.md`, `MEMORY.md`, `USER.md` et ses skills (voir [Profils Enquête](profils-enquete/soul.md) et [Profil Copilot](profil-copilot/soul.md) pour le détail de chaque profil). Importés dans Hermes Desktop (voir [Hermes Desktop, §3](../../installation/hermes.md#3-importer-les-profils-du-dispositif)), ils sont considérés comme un service local du dispositif : c'est le profil Enquête qui **câble tout**.

## Le service qui câble l'installation

C'est le profil Enquête qui gère toute l'installation des services locaux, service après service, en suivant cette documentation (le récap de chaque service, avec son pilote : [Outils & usages](../../installation/outils.md)) :

1. Il déploie **Hindsight**, la mémoire long terme (voir [Hindsight : installation](hindsight-install.md)).
2. Il déploie **LightRAG**, la gestion de la connaissance (voir [LightRAG : installation](lightrag-install.md)).
3. Il installe **Crawl4ai** à la demande, à la première vague d'enquête (voir [Crawl4ai](crawl4ai.md)).
4. Il branche les **services en ligne** : les clés API prennent place dans le `.env` de Hermes (voir [Brave Search](brave-search.md), première page du branchement des services).

??? note "Alternatives possibles"

    D'autres configurations de l'agent (un profil vierge, installé et réglé à la main) pourraient piloter l'installation. Elles ne sont **pas disponibles** dans le dispositif actuel : la preuve de concept (POC) est branchée sur les profils du dispositif, seuls profils fournis et testés.

## Recommandation : laisser faire les profils

Les services locaux peuvent être installés par l'humain : chaque page ([Hindsight](hindsight-install.md), [LightRAG](lightrag-install.md), [Crawl4ai](crawl4ai.md)) porte des instructions complètes, rien n'est caché. Il est toutefois recommandé de **confier l'installation au profil Enquête** : on lui donne la consigne, il installe, déploie, vérifie et câble l'ensemble, service après service, en suivant cette documentation.

Lancer l'installation : le prompt de fin de page [Hermes Desktop](../../installation/hermes.md).
