---
title: LightRAG
---

# LightRAG : la gestion de la connaissance

Les profils configurent l'agent, les skills portent ses étapes de travail, [Hindsight](hindsight.md) est sa mémoire long terme. LightRAG est d'un autre ordre. C'est la **gestion de la connaissance documentaire** de Narragora, le service qui indexe les corpus et répond aux questions en citant les documents sources.

## Le rôle

LightRAG est un moteur de *retrieval-augmented generation* (RAG). Chaque document ingéré est découpé, indexé et relié dans un graphe d'entités et de relations. À chaque requête, le service retrouve les passages pertinents du corpus et génère une réponse qui cite ses sources. Le corpus ingéré fait foi. LightRAG ne répond que depuis les documents réellement ingérés. Un texte absent du corpus ne peut être ni retrouvé ni cité.

## Les instances

**Une instance LightRAG par corpus**, déployées sur le poste (voir [l'installation](lightrag-install.md)) :

| Instance | API locale | Corpus |
|---|---|---|
| Documentation | `9621` | la documentation de Narragora |
| Enquête | `9622`, `9623`, … | le dossier « Corpus LightRAG » de chaque enquête |

L'instance de la documentation gère la connaissance de Narragora lui-même : le corpus documentaire de Narragora, ses pages et sa littérature. L'instance d'une enquête est déployée à l'ouverture de cette enquête et gère le corpus qui lui est propre. Son numéro de port suit l'ordre d'ouverture.

## Le corpus vit dans Zotero

Les fichiers à indexer ne se déposent pas dans LightRAG. Ils se déposent dans [Zotero](zotero.md), dans un dossier **« Corpus LightRAG »** (celui de la Documentation pour l'instance de Narragora, un par dossier d'enquête pour les instances d'enquête). Chaque fiche porte son texte en pièce jointe.

| Règle | Contenu |
|---|---|
| La pièce jointe fait foi | C'est le **fichier réellement ingéré** (`.md`), jamais le PDF binaire (un PDF passe d'abord par la conversion [MinerU](mineru.md)) |
| Nomenclature | `Auteur(s) Année - Titre.md` |

## La synchronisation, pilotée par le profil

La synchronisation entre Zotero et une instance est un acte **à la demande**. On demande au profil de synchroniser son corpus avec son instance. L'agent compare le dossier Zotero et le contenu de l'instance, ingère les nouveaux fichiers, retire ceux qui ont été retirés, et rend compte. Aucune synchronisation automatique. Le corpus ingéré ne change que sur commande.

La place de LightRAG dans l'architecture complète de Narragora : la [logique système](../../dispositif/logique-systeme/logique-systeme.md).
