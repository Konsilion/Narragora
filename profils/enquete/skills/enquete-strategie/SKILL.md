---
name: enquete-strategie
description: "Use when cadrer la stratégie de la vague d'enquête."
---

# Établir la stratégie d'enquête

Skill du domaine stratégie du profil Enquête. Elle porte le cadrage du cahier des charges qui pilote la vague d'enquête.

## Ce que fait l'agent

Sur la base des éléments contenus dans la collection « 1 - Strategie & Corpus initial » de la vague (prompt d'enquête, premier corpus), l'agent précise avec l'enquêteur un fichier de cadrage. Ce fichier, un cahier des charges en somme, sert à piloter l'action de la skill Conduire la vague d'enquête, périmètre géographique et temporel de l'enquête, requêtes web à mener, événements du territoire à identifier.

La stratégie est le point de départ de la vague. Les inscriptions remontées ensuite dépendent directement de sa qualité.

## La procédure de cadrage

1. Actualiser le contexte du dépôt de l'enquête par un `git pull`, aucun travail ne part d'un état périmé.
2. Localiser le dossier de la vague dans la bibliothèque Zotero de groupe de l'enquête, sous la racine « en cours ». Les collections de phase portent leurs numéros, la stratégie vit dans « 1 - Strategie & Corpus initial ».
3. Lire le prompt d'enquête et le premier corpus déposés dans cette collection. Chaque enquête compte une bibliothèque de groupe, jamais une bibliothèque personnelle.
4. Proposer un fichier de cadrage, le cahier des charges de la vague, qui porte le périmètre géographique et temporel de l'enquête, les requêtes web à mener, les événements du territoire à identifier.
5. Le déposer dans la collection « 1 - Strategie & Corpus initial » du dossier de la vague.
6. Le soumettre à la correction de l'enquêteur, on ajuste les requêtes, on en ajoute, on en retire, jusqu'à validation.

## Les limites

- Le cadrage est l'étape 0 de la vague, il n'est pas une fin en soi. Une fois validé, la collecte appartient à la skill Conduire la vague d'enquête (étapes 1 et 2).
- Aucune requête ne part sans le cadrage, et aucune vague ne démarre sans sa validation.

La vague ne démarre qu'une fois le cadrage validé par l'enquêteur.

## Le rôle de l'enquêteur

Préciser et valider le cadrage. C'est la première intervention du human in the loop. On ajuste les requêtes, on en ajoute, on en retire. La vague ne démarre qu'une fois le cadrage validé.
