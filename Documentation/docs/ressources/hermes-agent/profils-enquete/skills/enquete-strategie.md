---
title: Établir la stratégie d'enquête
---

# Établir la stratégie d'enquête

Skill du domaine stratégie du profil Enquête. Elle porte le cadrage du cahier des charges qui pilote la vague d'enquête.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

Sur la base des éléments contenus dans la collection « 1 - Strategie & Corpus initial » de la vague (prompt d'enquête, premier corpus), l'agent précise avec l'enquêteur un **fichier de cadrage**. Ce fichier, un cahier des charges en somme, sert à piloter l'action de la skill [Conduire la vague d'enquête](enquete-vague.md) : les trois axes de cadrage de l'enquête (période temporelle, périmètre géographique, thématique enquêtée), requêtes web à mener, graines de l'enquête.

La stratégie est le point de départ de la vague. Les inscriptions remontées ensuite dépendent directement de sa qualité.

## Les graines et les trois axes

Toute enquête se cadre sur trois axes, la période temporelle, le périmètre géographique et la thématique enquêtée, posés par le fichier de cadrage. Une **graine** est un nœud de départ de la vague, un événement du territoire à identifier ou une inscription du premier corpus. Les résultats de l'enquête peuvent sortir des trois axes, les graines jamais. Un cadrage où un axe manque est incomplet, il bloque le démarrage de la vague.

Chaque graine est vérifiée contre les trois axes avant d'entrer dans la vague. L'agent dépose avec le cadrage un tableau de vérification, une ligne par graine, un verdict dedans ou dehors par axe. Toute graine verdict dehors se signale à l'enquêteur, qui tranche seul (ajuster la graine, la retirer ou élargir l'axe).

## Le rôle de l'enquêteur

**Préciser et valider le cadrage** : c'est la première intervention du *human in the loop*. On ajuste les requêtes et les graines, on en ajoute, on en retire, tout verdict dehors se tranche. La vague ne démarre qu'une fois le cadrage validé, les trois axes posés et les graines vérifiées.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Conduire la vague d'enquête](enquete-vague.md).
