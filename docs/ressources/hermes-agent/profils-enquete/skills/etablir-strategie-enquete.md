---
title: Établir la stratégie d'enquête
---

# Établir la stratégie d'enquête

Première skill du profil : elle couvre l'[étape 0 du cas pratique](../../../../tutoriel/cas-pratique.md#etape-0-etablir-la-strategie-denquete) et porte pas à pas le lancement de la vague d'enquête.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

À partir du **prompt d'enquête** formulé par l'enquêteur, l'agent propose une **stratégie d'enquête** : la liste des requêtes web à mener pour identifier les événements du territoire liés au sujet (ex. : la gestion de l'eau sur le SCoT grenoblois). La stratégie est le point de départ de la vague : les inscriptions remontées à l'étape suivante dépendent directement de sa qualité.

## Le rôle de l'enquêteur

**Corriger la stratégie** : c'est la première intervention du *human in the loop*. On ajuste les requêtes, on en ajoute, on en retire ; la vague ne démarre qu'une fois la stratégie validée.

La stratégie corrigée est ensuite exécutée par la skill [Enquêter](enqueter.md).
