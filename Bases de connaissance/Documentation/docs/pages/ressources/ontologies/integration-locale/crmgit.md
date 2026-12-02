---
title: CRMgit, le vocabulaire du protocole d'enquête
---

# CRMgit, le vocabulaire du protocole d'enquête

Le protocole d'enquête de Narragora vit dans des dépôts Git. Une saisie est un commit, une vague une branche, un territoire-thématique un fork. Le module CRMgit, version **v2**, en donne le vocabulaire, aligné sur le CIDOC CRM de base. C'est une construction propre de Narragora, pas une reprise d'un modèle publié. Le dépôt lui-même relève de CRMdig (D1), aucune classe dédiée.

<div class="grid cards" markdown>

-   [:material-graph-outline: **Module Git** <span class="onto-version">v2</span>](../../../../../../../TBox/Imports/Imports_Locaux/git-crm.ttl){ .card-link download="" }

    ---

    Quatre classes d'actes du protocole, commit, branch, merge et fork, ancrées sur le CRM de base par des propriétés officielles. Le parallèle avec les vagues d'enquête vit dans les commentaires de déclaration des classes.

    *Dernière version publiée : **v2** · alignée sur CIDOC CRM 7.1.3 et CRMdig 5.0.*

</div>

## Le vocabulaire

Le fichier `git-crm.ttl` déclare quatre classes. Chaque rôle métier est celui des commentaires de déclaration du fichier.

| Classe | Ancrage CRM | Parallèle métier |
|---|---|---|
| `git:Commit` | ⊑ `crm:E7_Activity`, restrictions `P14_carried_out_by` vers `E39_Actor` et `P4_has_time-span` vers `E52_Time-Span` | L'assertion de l'enquêteur, la saisie qui ajoute des triplets |
| `git:Branch` | ⊑ `crm:E4_Period`, restriction `P9i_forms_part_of` vers `E4_Period` | La vague d'enquête |
| `git:Merge` | ⊑ `crm:E7_Activity`, restrictions `P134_continued` vers `E7_Activity` et `P14_carried_out_by` vers `E39_Actor` | La consignation d'une vague dans le flot de l'enquête |
| `git:Fork` | ⊑ `crm:E4_Period`, restriction `P9i_forms_part_of` vers `E4_Period` | Une enquête parallèle assumée, autour d'un territoire et d'une thématique |

**Commit.** Le commit est le geste de l'assertion. P14 porte l'acteur, P4 la date, P3 le titre et le commentaire. Le contenu déposé vit dans `individus.ttl`, c'est Git qui porte l'adresse du contenu, aucun lien axiomatique entre les deux. Chaque commit est enregistré dans `commits.ttl` avec son message en `P3_has_note`, référencé à son dépôt, et à sa vague dans un dépôt d'enquête (consigné par `consigner-cloture-vague.py` à la clôture d'une vague). L'ABox `commits.ttl` est synchronisée par script avec `git log`.

**Branch.** Branch et fork sont le même geste, la réversibilité décide. La branche ne modifie pas la TBox (`narragora-ontologie.ttl`) et ne retire rien d'`individus.ttl`, elle peut donc toujours être ramenée sur la branche n-1, le merge est union de graphes. Elle est ancrée sur `E4_Period` car une vague est une période, reliée à son enquête par `P9i_forms_part_of`. P9 est transitif et asymétrique, l'emboîtement des vagues est hérité sans axiome supplémentaire.

**Merge.** Le merge est un geste à part, un `E7_Activity` relié aux commits parents par `P134_continued`, propriété officielle non transitive de suite intentionnelle. Le paradoxe du merge est tranché par l'unicité, Git fusionne réellement le contenu, le graphe ne duplique rien. L'éventuel arbitrage entre lectures divergentes n'entre pas dans les triplets nus, il est enregistré à part comme assertion (`nar:Proposition` ou `E13`).

**Fork.** Le fork est la conséquence logique d'une branche qui a brisé la règle additive, ou le point de départ d'une enquête depuis le dépôt unique. Il porte une intention, une enquête autonome autour d'un territoire et d'une thématique, consignée dans le README du dépôt (la fiche de présentation de l'enquête), pas dans l'ontologie. Il est ancré sur `E4_Period` car une enquête est aussi une période.

## Le choix de modélisation

Aucun vocabulaire maison autre que les classes elles-mêmes. Toutes les flèches employées sont des propriétés CRM officielles, P14, P4, P9i et P134, aucune propriété maison. Le W3C propose PROV pour la provenance. Le module ne le mobilise pas, sur demande ferme. Les actes Git restent des activités et des périodes du CRM, la provenance ne sort pas du modèle.

Le dépôt Git lui-même n'a pas de classe git. `crmdig:D1_Digital_Object` (CRMdig 5.0, déjà importé par le pont) le couvre, que le dépôt soit le dépôt officiel de Narragora ou un dépôt externe cité dans une controverse. Un même individu typé différemment par deux vagues n'est pas une contradiction, le CRM ne déclare aucune disjointness, la tension est enregistrée comme assertion.

L'alignement s'appuie sur le CIDOC CRM 7.1.3 officiel, import épinglé dans le fichier. CRMgit n'est pas une extension officielle du CIDOC CRM, c'est un module local de Narragora, logé dans le dépôt unique à côté du pont `narragora-ontologie.ttl`. Son IRI d'ontologie est `https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/git-crm.ttl`, l'adresse publique du fichier, le préfixe des classes est `git:`.

Les absences sont volontaires. Addition, Modification, Deletion et Revert sont retirés. Dans un monde additif, l'addition est le contenu de tout commit, la suppression n'existe pas, la modification et l'annulation sont des assertions enregistrées, pas des actes du protocole. Tag et les commentaires de revue relèvent de la plateforme d'hébergement, pas du protocole Git.

La place des dépôts Git dans l'architecture de Narragora est détaillée dans la [logique système](../../../dispositif/logique-systeme/logique-systeme.md), section La base de connaissance.
