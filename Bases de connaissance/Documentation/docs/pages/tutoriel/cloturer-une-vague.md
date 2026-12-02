---
title: Clôturer une vague
---

# Clôturer une vague

Cette page du tutoriel porte la clôture d'une vague d'enquête, le moment où le travail de la vague quitte sa branche pour rejoindre la branche principale du dépôt Git de l'enquête. Elle se lit après [Mener la vague d'enquête](mener-vague-enquete.md), dont l'étape 6 y renvoie.

## Quand clôturer

La clôture se fait **à la demande explicite de l'enquêteur**, jamais à l'initiative de l'agent. Trois conditions la précèdent, toutes vérifiées :

1. **Le retour de Kumu est validé.** L'enquêteur a travaillé dans Kumu, l'agent a mis à jour `individus.ttl` du diff entre `import-kumu.xlsx` et `export-kumu.xlsx`, et `verifier-individus.py` est au vert.
2. **La narration est raccordée.** La version consolidée « Narration vague N - v2 » est déposée dans la sous-collection « 2 - Apres Kumu » du dossier de la vague, relue et validée par l'enquêteur ([raccordement de la narration](mener-vague-enquete.md#etape-5-visualiser-le-graphe)).
3. **Tout est conforme.** L'enquêteur a validé que l'ensemble est conforme, il demande la clôture.

La clôture n'est enclenchable que lorsque la narration et l'ontologie sont raccord — pas avant.

## La séquence de clôture

La séquence est portée par l'agent, guidée par la skill [Gérer le dépôt Git de l'enquête](../ressources/hermes-agent/profil-narragora/skills/enquete-git.md).

1. **Préparer les commits Git de la vague** sur sa branche.
2. **Consigner le regroupement** dans `commits.ttl` par le script `consigner-cloture-vague.py`.
3. **Passer `verifier-individus.py` sur l'ensemble**, `individus.ttl` et `commits.ttl` au vert.
4. **Committer les ABox** — `commits.ttl` n'est jamais lui-même commité : il consigne le commit en cours, cet écart permanent est normal et documenté comme tel.
5. **Merger la branche de la vague** vers la branche principale de l'enquête, puis pousser.
6. **Vérifier l'additivité contre la branche principale.** Aucun contenu de `individus.ttl` ni `commits.ttl` de la branche principale ne doit être retiré ni modifié au merge. Le contrôle additif (contrôle ii) de `verifier-individus.py` rejoué avec la version de la branche principale en référence fait foi, pas une relecture à l'œil — le contrôle le moins stochastique possible.
7. **Passer le dossier Zotero de la vague en racine « terminées ».**

## Le rôle humain

L'enquêteur **demande la clôture** et **valide le merge**. Sans cette validation, la branche de la vague reste ouverte. La vague mergée est **non négociable** : elle reste discutable, mais uniquement par les vagues suivantes.

La logique d'ensemble (la grammaire Git du protocole, le rôle de Zotero) vit dans [la logique système](../dispositif/logique-systeme/logique-systeme.md), le vocabulaire du protocole dans [CRMgit](../ressources/ontologies/integration-locale/crmgit.md).
