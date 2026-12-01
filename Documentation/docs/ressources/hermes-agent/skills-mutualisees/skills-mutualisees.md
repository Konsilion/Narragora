---
title: Vue d'ensemble
---

# Skills mutualisées

Trois skills, un exemplaire par profil dans le dépôt. Narragora compte deux profils, le profil Narragora et le profil Enquête, et l'installation officielle ne sait pas partager un dossier entre deux distributions. Une mécanique commune aux deux profils vit donc en deux exemplaires, un par dossier de profil, au contenu générique. Cette section présente chaque mécanique une seule fois, l'exemplaire importé vient du dossier du profil Enquête dans le dépôt, les deux arbres se tiennent au plus proche, l'exemplaire du profil Enquête de Synchronisation RAG porte des ajouts propres à l'instance d'enquête.

Les listes complètes des skills vivent dans la navigation du site, sections **Skills** de [Profils Enquête](../profils-enquete/soul.md) et [Profil Narragora](../profil-narragora/soul.md).

## Les trois skills mutualisées

- **Interroger RAG** : l'interrogation du corpus indexé dans l'instance LightRAG du profil.
- **Synchronisation RAG** : le miroir entre le dossier Zotero « RAG » et le corpus LightRAG, un acte à la demande, jamais automatique.
- **Utiliser Hindsight** : l'usage de la mémoire long terme du profil, sa banque dans le serveur Hindsight du poste.

## Pourquoi deux exemplaires

Le geste d'installation `hermes profile install` ne sait pas partager un dossier entre deux distributions, il copie les fichiers de chaque profil depuis le dossier des profils du dépôt officiel (`docs/assets/hermes-agent/`). Une skill commune vit donc en deux exemplaires, un par dossier de profil, au contenu générique (paramétrage par variables d'environnement et options en ligne de commande, jamais de nom de profil, de port ou de chemin propre en dur). La vérification de cohérence est un `diff` des deux arbres, à lancer avant toute retouche.
