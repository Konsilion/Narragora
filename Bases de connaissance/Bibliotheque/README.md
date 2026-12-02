# Bibliotheque

> **Disclaimer.** Ce dossier est la base « Bibliotheque/ » de la catégorie « Bases de connaissance/ », le nom de la base décrit sa nature, pas son contenant. L'outillage actuel est Zotero, seul outil testé dans le PoC.

Narragora se traite lui-même comme une enquête, son groupe Zotero « narragora » en est le support actuel. Ce dossier porte le lien entre le dépôt Git officiel et cette bibliothèque de groupe.

## Un template, rien de plus

Ce dossier est un **template**. Il ne porte aucune information d'état : ni racine « en cours », ni racine « terminées », ni note, ni corpus. Ces informations vivent dans la bibliothèque Zotero « narragora », jamais ici. Le dossier porte deux choses, c'est tout :

1. **La logique** du lien avec Zotero, décrite ci-dessous.
2. **Le gabarit `vague-template/`**, le modèle du dossier de vague recopié à l'ouverture de chaque vague.

## La logique du lien Zotero

Le groupe « narragora » est une **bibliothèque de groupe Zotero**, jamais une bibliothèque personnelle. Son branchement (clé API, identifiant du groupe) vit dans le `.env` du profil Narragora, jamais dans ce dépôt.

La bibliothèque porte deux racines :

- **« en cours »** : les vagues en construction et de négociation.
- **« terminées »** : les vagues mergées dans la branche principale, qui ne se renégocient plus.

Quand une vague démarre — nouvelle branche Git, nouveau dossier dans Zotero —, le dossier de la vague naît du gabarit `vague-template/` recopié sous la racine « en cours ». À la clôture, le merge ramène la vague sur la branche principale et le dossier Zotero quitte la racine « en cours » pour la racine « terminées ».

Le dossier de la vague n'est pas la seule structure de la bibliothèque : elle porte aussi le dossier **« RAG »**, la télécommande du corpus LightRAG du dépôt. Le gestuel complet vit dans le `README.md` du dossier `Bibliotheque/RAG/` du dépôt.

Le détail du rôle de Zotero dans le flux d'enquête vit dans la documentation Narragora, section Ressources, page Zotero.
