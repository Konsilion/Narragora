---
title: Surveiller l'ontologie
---

# Surveiller l'ontologie

Cinquième skill du profil, elle couvre l'[étape 4 du cas pratique](../../../../tutoriel/cas-pratique.md#etape-4-surveiller-lontologie), la vérification de cohérence de la base de connaissances.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

La vérification de cohérence est **portée par l'agent seul**. Narragora doit rester accessible, et cette étape repose sur une logique informatique, pas sur la manipulation manuelle d'un éditeur d'ontologie. L'agent charge le fichier `individus.ttl` avec l'ontologie et lance la vérification, sans choix ni configuration de la part de l'utilisateur. Les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, module Git du protocole d'enquête, GeoSPARQL, OWL-Time) embarquent les vocabulaires nécessaires. L'agent mobilise le raisonneur adapté.

En cas d'incohérence détectée, l'agent **ne modifie jamais le fichier des individus de sa propre main**. La vérification de cohérence est exclusive à l'agent, mais l'agent ne fait qu'identifier et signaler les triplets incohérents, en précisant les informations fautives. La correction se fait par l'humain, directement dans Kumu. L'agent reprend alors le fichier exporté de Kumu et vérifie qu'il fonctionne, et ce, jusqu'à ce que les modifications soient valides. La surveillance ne s'arrête pas à la sortie du peuplement. Elle couvre aussi les modifications apportées au graphe dans Kumu (étape 5). L'agent veille en continu sur la cohérence de la base. Les déclarations (E13) ne sont enregistrées dans l'ontologie qu'une fois les modifications validées.

## Le rôle de l'enquêteur

**Corriger dans Kumu** : l'agent signale les triplets incohérents (informations fautives précisées). L'enquêteur les corrige directement dans Kumu, puis demande à l'agent de vérifier le fichier exporté, jusqu'à validation, pendant la vague comme après la visualisation du graphe.

La base cohérente est prête pour la [visualisation dans Kumu](../../../../tutoriel/cas-pratique.md#etape-5-visualiser-le-graphe), dernière étape de la vague, pilotée par l'humain.
