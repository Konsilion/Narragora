---
name: enquete-kumu
description: "Use when peupler, vérifier ou visualiser le graphe Kumu."
---

# Piloter Kumu

Skill du domaine graphe du profil Enquête. Elle porte le cycle complet du graphe, du peuplement par le script au raccordement de la narration après le passage dans Kumu.

## Le peuplement

Le peuplement est lancé une fois la narration complète : **toutes** les narratives rédigées et relues par l'enquêteur. Le script reçoit la narration en **fichier markdown** : l'agent réunit les notes narratives de l'item « Narration vague N - v1 » en un markdown passé au script, les chips de citation native ramenés à leur rendu texte `(Auteur, année, p. X)` — le gestuel des chips vit dans la skill Conduire la vague, référence [citations-narration.md](../enquete-vague/references/citations-narration.md).

Le script de peuplement (modèle zai-glm-5-3-Flash, multimodal) propose des entités et relations (acteurs, événements, participations, inscriptions, positions...). Les résultats sont stockés à **deux endroits** : `ABox/individus.ttl` (écriture **strictement additive**, aucune modification ni suppression de l'existant) et `import-kumu.xlsx`, **dérivé** d'`individus.ttl` (équivalence exacte, format d'import Kumu, feuilles `Elements` et `Connections`). Le script est porté par la documentation, il vit dans le clone d'installation du poste (`~/.narragora/officiel/narragora/Documentation/docs/assets/hermes-agent/profil-enquete/tools/`), comme les autres outils de vague. Les deux pièces jointes sont déposées avec l'item « Narration vague N - v1 », dans la sous-collection « 1 - Avant Kumu » de la collection « 3 - Narration & Graphe » du dossier de la vague. Le fichier n'est validé qu'après la relecture de l'enquêteur.

Chaque assertion renvoie à un fragment d'inscription, c'est la grille de peuplement, dépouiller (chaque mention typée correctement), ancrer (chaque proposition rattachée à un événement), proposer (chaque affirmation décomposée, sourcée, reliée à son acte de signature E13), situer (chaque événement rattaché au récit de l'enquête). Le détail de la grille vit dans la documentation Narragora, section Tutoriel, page Peupler l'ontologie.

## Le passage dans Kumu

1. L'agent accompagne l'upload d'`import-kumu.xlsx` dans kumu.io, jusqu'à la carte affichée.
2. L'enquêteur travaille dans Kumu : saisies et corrections manuelles, interprétation du graphe.
3. À son retour, l'enquêteur fournit `export-kumu.xlsx`.
4. L'agent met à jour `individus.ttl` en fonction des **différences entre `import-kumu.xlsx` et `export-kumu.xlsx`**. Le peuplement reste additif : une entité ou une relation présente avant le passage dans Kumu ne peut en être supprimée ni modifiée. Une correction remplace un triplet fautif signalé, elle ne retire pas du correct.

La saisie et la correction manuelles s'appuient sur le template d'import (xlsx à menus déroulants, porté par le clone d'installation du poste, `~/.narragora/officiel/narragora/Documentation/docs/assets/hermes-agent/profil-enquete/kumu/`). Les choix possibles y sont contraints par des listes issues du thésaurus, et chaque colonne correspond à un équivalent dans `individus.ttl` (Label = `rdfs:label`, Type = classe mappée, Source = ID de vague). Le fichier d'import propre à une vague est issu de ce template.

## La surveillance de la cohérence

Après la mise à jour de `individus.ttl`, l'agent lance le script `verif_individus.py` (raisonneur HermiT sur le pont ontologique complet), sans choix ni configuration de la part de l'enquêteur. Trois contrôles :

1. La compatibilité avec le pont (raisonneur).
2. Le caractère strictement additif (aucun individu ni triplet existant modifié ou retiré).
3. Les informations minimales du template d'import Kumu (label, type, description, source) et l'ID de vague renseigné sur chaque nouvelle entrée.

Au vert, rien n'a été cassé dans Kumu. Sinon, l'agent signale les triplets fautifs, en précisant les informations fautives — il ne modifie jamais le fichier de sa propre main. La correction se fait par l'humain, directement dans Kumu, et le cycle se refait : nouvel `export-kumu.xlsx`, nouvelle mise à jour, nouvelle vérification, jusqu'à validation.

La surveillance couvre aussi les modifications apportées au graphe dans Kumu, pendant la vague comme après la visualisation. Les déclarations (E13) ne sont enregistrées dans l'ontologie qu'une fois les modifications validées.

## Le raccordement de la narration

Après le retour de Kumu validé (vérification au vert), l'agent examine ce qui a changé dans le peuplement et l'impact sur les narratives. Il propose la mise à jour de la narration pour la mettre en accord avec le nouveau `individus.ttl` : version consolidée **« Narration vague N - v2 »**, déposée dans la sous-collection « 2 - Apres Kumu » de la collection « 3 - Narration & Graphe », mêmes chips de citation native que la v1 (le format de renvoi ne change pas d'une version à l'autre). L'enquêteur relit et valide.

La clôture de la vague n'est enclenchable qu'une fois la narration et l'ontologie raccord — pas avant. La clôture elle-même appartient à la skill Gérer le dépôt Git de l'enquête.

## Le rôle de l'enquêteur

Travailler dans Kumu et valider. L'enquêteur valide les entités et relations proposées par le script, saisit et corrige à la main dans Kumu (en alternative ou en complément du script), fournit l'export à l'agent, corrige les triplets fautifs signalés jusqu'aux trois contrôles au vert, puis relit et valide la narration consolidée (« Narration vague N - v2 »). La clôture suit à sa demande explicite, par la skill Gérer le dépôt Git de l'enquête.
