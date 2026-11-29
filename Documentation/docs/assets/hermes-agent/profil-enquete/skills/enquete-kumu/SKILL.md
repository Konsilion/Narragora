---
name: enquete-kumu
description: "Use when peupler, vérifier ou visualiser le graphe Kumu."
---

# Piloter Kumu

Skill du domaine graphe du profil Enquête. Elle porte le cycle complet du graphe, le peuplement par le script, le passage dans Kumu, le contrôle du travail manuel, et la surveillance de la cohérence.

## Le peuplement

Sur la base de la narration, le script de peuplement (modèle zai-glm-5-3-Flash, multimodal) propose des entités et relations (acteurs, événements, participations, inscriptions, positions...) et les écrit à la suite de `individus.ttl` en mode strictement additif (aucune modification ni suppression de l'existant), puis en produit l'équivalence exacte au format d'import Kumu (xlsx, feuilles `Elements` et `Connections`). Le script est porté par la documentation, il vit dans le clone d'installation du poste (`~/.narragora/narragora/narragora-documentation/narragora-documentation/narragora-documentation/Documentation/docs/assets/hermes-agent/profil-enquete/tools/`), comme les autres outils de vague. Le fichier n'est validé qu'après la relecture de l'enquêteur.

Chaque assertion renvoie à un fragment d'inscription, c'est la grille de peuplement, dépouiller (chaque mention typée correctement), ancrer (chaque proposition rattachée à un événement), proposer (chaque affirmation décomposée, sourcée, reliée à son acte de signature E13), situer (chaque événement rattaché au récit de l'enquête). Le détail de la grille vit dans la documentation Narragora, section Tutoriel, page Peupler l'ontologie.

## Le passage dans Kumu

1. L'agent accompagne l'upload du fichier dans kumu.io, jusqu'à la carte affichée.
2. Quand le travail manuel est fait, il récupère le fichier depuis Kumu.
3. Il contrôle le travail fait à la main, le peuplement est additif, une entité ou une relation présente avant le passage dans Kumu ne peut en être supprimée ni modifiée. Une correction remplace un triplet fautif signalé, elle ne retire pas du correct. L'agent compare le fichier récupéré avec l'état parti vers Kumu et signale toute perte.

La saisie et la correction manuelles s'appuient sur le template d'import (xlsx à menus déroulants, porté par le clone d'installation du poste, `~/.narragora/narragora/narragora-documentation/narragora-documentation/narragora-documentation/Documentation/docs/assets/hermes-agent/profil-enquete/kumu/`). Les choix possibles y sont contraints par des listes issues du thésaurus, et chaque colonne correspond à un équivalent dans `individus.ttl` (Label = `rdfs:label`, Type = classe mappée, Source = ID de vague). Le fichier d'import propre à une vague est issu de ce template.

## La surveillance de la cohérence

La vérification de cohérence est portée par l'agent seul, par le script `verif_individus.py` (raisonneur HermiT sur le pont ontologique complet). L'agent charge le fichier `individus.ttl` avec l'ontologie et lance la vérification, sans choix ni configuration de la part de l'enquêteur. Trois contrôles, tous au vert avant la clôture :

1. La compatibilité avec le pont (raisonneur).
2. Le caractère strictement additif (aucun individu ni triplet existant modifié ou retiré).
3. Les informations minimales du template d'import Kumu (label, type, description, source) et l'ID de vague renseigné sur chaque nouvelle entrée.

En cas d'incohérence, il ne modifie jamais le fichier de sa propre main. Il identifie et signale les triplets incohérents, en précisant les informations fautives. La correction se fait par l'humain, directement dans Kumu. L'agent reprend le fichier exporté et le vérifie, jusqu'à validation. La surveillance couvre aussi les modifications apportées au graphe dans Kumu, pendant la vague comme après la visualisation. Les déclarations (E13) ne sont enregistrées dans l'ontologie qu'une fois les modifications validées.

## Le rôle de l'enquêteur

Valider et corriger dans Kumu. L'enquêteur valide les entités et relations proposées par le script, saisit et corrige à la main dans Kumu (en alternative ou en complément du script), puis demande à l'agent de vérifier le fichier récupéré (`verif_individus.py`), jusqu'à validation. À la clôture de la vague, une fois les trois contrôles au vert, l'agent consigne le regroupement vers la branche principale dans `commits.ttl` (`commits_population.py`).
