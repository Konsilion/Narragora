---
title: Scinder une enquête
---

# Scinder une enquête

Cette page du tutoriel dit quand le travail en cours cesse d'être une vague de l'enquête en cours, et devient l'affaire d'une nouvelle enquête. Elle se lit après [Créer une enquête](creer-enquete.md) et [Mener la vague d'enquête](mener-vague-enquete.md), qu'elle prolonge.

Le gestuel ne s'y répète pas : il vit dans [Créer une enquête](creer-enquete.md), la création dans [Gérer les profils Enquête](../../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md), l'initialisation dans [Initialiser l'enquête](../../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md). La scission dans la grammaire Git (branche, fork, la réversibilité qui décide) vit dans le [module CRMgit](../ressources/ontologies/integration-locale/crmgit.md), les termes du parcours dans le [glossaire](../ressources/glossaire.md).

## Quand la vague ne suffit plus

Une vague reprend le triptyque de l'enquête sans le changer. Deux situations sortent de son périmètre, et appellent la scission.

| La situation | Le geste |
|---|---|
| **Le triptyque change.** Un des trois axes (période temporelle, périmètre géographique, thématique enquêtée) ne convient plus au travail en cours. | Une **nouvelle enquête**, créée par le gestuel de [Créer une enquête](creer-enquete.md). |
| **La connaissance héritée se conteste.** Désaccord avec l'ontologie même de Narragora ou avec l'héritage des enquêtes passées (`individus.ttl`). | Un **fork du dépôt Git**, enquête assumée comme non fusionnable. |

**Changer un axe.** Les résultats d'une vague peuvent sortir des trois axes, les graines jamais, et changer un axe n'est pas un ajustement de vague ([Mener la vague d'enquête, étape 0](mener-vague-enquete.md#etape-0-etablir-la-strategie-denquete)). Étendre la période, élargir le territoire, déplacer la thématique : l'enquête en cours garde son triptyque, la question élargie appelle la création d'une enquête à part.

**Détruire de la connaissance.** Le graphe est additif, jamais il ne modifie ni ne supprime les déclarations passées. Un désaccord sur l'héritage ne se règle pas dans l'enquête en cours : la scission sépare la gestion de la destruction de connaissance ([moyen d'analyse](../dispositif/cartographie-des-controverses/moyen-danalyse.md)).

??? example "Le cas grenoblois"

    L'enquête est cadrée sur la gestion de l'eau, territoire du SCoT grenoblois, période 2015-2025. L'équipe veut étendre le travail au SCoT voisin : le périmètre géographique change, ce n'est plus une vague de l'enquête, c'est une nouvelle enquête.

    Une autre équipe tient pour faux des triplets d'`individus.ttl` hérités des vagues passées : la connaissance ne se retire pas dans l'enquête en cours, le dépôt se forke.

## Ce que la nouvelle enquête exige

Une enquête scindée est une enquête à part entière. Elle se crée par le même geste que toute enquête, porté par le profil Narragora ([Gérer les profils Enquête](../../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)), et s'initialise par le profil Enquête ([Initialiser l'enquête](../../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md)).

Son intention, l'enquête autonome qu'elle ouvre, se consigne dans le `README.md` du dépôt par l'enquêteur : la fiche de présentation la porte, pas l'ontologie.

Le fork d'un dépôt d'enquête emporte l'état du dépôt au moment de la scission, pont et graphe peuplé compris : c'est l'héritage de la nouvelle enquête, qui en dispose. L'enquête d'origine reste ce qu'elle est.

---

!!! tip "Dans le doute, la vague"

    La vague reste le geste par défaut : additive, elle revient toujours par le merge, et les vagues suivantes peuvent discuter les vagues passées. La scission n'intervient que sur un changement d'axe ou un désaccord sur l'héritage, les autres situations se traitent dans l'enquête en cours.
