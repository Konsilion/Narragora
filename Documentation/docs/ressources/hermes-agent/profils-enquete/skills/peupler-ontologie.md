---
title: Peupler l'ontologie
---

# Peupler l'ontologie

Quatrième skill du profil, elle couvre l'[étape 3 du cas pratique](../../../../tutoriel/cas-pratique.md#etape-3-peupler-lontologie), la traduction de la narration en entités et relations.

<div class="step-tools" markdown>
<span class="tool-tag tool-tag--code">ontology_population.py</span>
</div>

## Ce que fait l'agent

Sur la base de la narration, le script de peuplement (modèle zai-glm-5-3-Flash, multimodal) propose des **entités et relations** (acteurs, événements, participations, inscriptions, positions...) et les écrit dans un `individus.ttl` candidat, en équivalence avec la narration. Le script est porté par la documentation, il vit dans `docs/assets/hermes-agent/profil-enquete/tools/`. Le fichier n'est validé qu'après la relecture de l'enquêteur.

## Le rôle de l'enquêteur

**Valider les déclarations justificatives** : chaque assertion doit renvoyer à un fragment d'inscription. C'est ici que s'applique la [grille de peuplement](../../../../tutoriel/peupler-ontologie.md) :

- **Dépouiller** : chaque mention de la narration est-elle typée correctement (événement, acteur, lieu, inscription, mesure) ?
- **Ancrer** : chaque proposition est-elle rattachée à un événement, avec ses participants et ses effets ?
- **Proposer** : chaque affirmation est-elle décomposée en proposition élémentaire, sourcée par un fragment, et reliée à son acte de signature, **E13** portant *P14 carried out by* (asserté par l'agent ou l'enquêteur) et *P4 has time-span* (la vague d'enquête) ?
- **Situer** : chaque événement est-il rattaché au récit de l'enquête ?

La base peuplée passe alors sous la vigilance de la skill [Surveiller l'ontologie](surveiller-ontologie.md).
