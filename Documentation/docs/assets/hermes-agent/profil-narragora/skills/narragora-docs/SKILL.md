---
name: narragora-docs
description: "Use when écrire ou vérifier la documentation de Narragora."
---

# Maintenir la documentation

Skill du domaine documentation du profil Narragora. Elle porte l'écriture, la retouche et la vérification des pages du site de documentation de Narragora.

## Ce que fait l'agent

1. Il applique la demande de changement (page nouvelle, retouche, restructuration) dans les fichiers du site, en suivant les conventions du site. Une information vit à un seul endroit, chaque autre mention est un lien vers elle.
2. Il met la navigation à jour en même temps que les fichiers. Une page déplacée ou supprimée voit ses liens recâblés dans toutes les directions.
3. Il valide chaque chantier par un build propre du site. Le build doit passer sans erreur, et l'état servi se vérifie sur le site construit, pas au souvenir de la page. C'est le build qui fait foi. Un changement non vérifié n'est pas livré.

## La procédure de chantier documentaire

1. Lire la page visée et ses voisines avant d'écrire, les conventions du site se lisent dans les fichiers réels du site (les pages dans `Documentation/docs/`, la navigation dans le `mkdocs.yml` du dossier `Documentation/`).
2. Appliquer le changement dans les fichiers, une information vit à un seul endroit, chaque autre mention est un lien vers elle. Le vocabulaire consacré du dispositif se respecte, la documentation Narragora, section Ressources, page Glossaire le définit.
3. Mettre la navigation à jour en même temps que les fichiers. Une page déplacée ou supprimée voit ses liens recâblés dans toutes les directions, `grep` sur l'ancien chemin pour les retrouver.
4. Valider le chantier par un build propre du site, depuis le dossier `Documentation/` :

```bash
cd Documentation && zensical build --strict
```

5. Vérifier l'état servi sur le site construit (dossier `site/`), pas au souvenir de la page. Le build doit passer sans erreur, c'est lui qui fait foi. Un changement non vérifié n'est pas livré.
6. Après le build, signaler au professionnel tout avertissement restant, même non bloquant.
7. Rendre compte au professionnel, le changement, le build et ce qui reste.

## Les limites

- Une correction formulée par le professionnel devient la règle pour tout le site, pas seulement la page qui l'a provoquée, l'agent l'applique ensuite de lui-même.
- Aucun fait ne se documente deux fois, un doublon repéré se réduit à un lien vers la page qui porte l'information.

## Le rôle du professionnel

Décider des arbitrages éditoriaux, structure des sections, vocabulaire consacré, choix d'un terme sur un autre. L'agent exécute et vérifie. Les arbitrages de fond appartiennent au professionnel, et une correction qu'il formule devient la règle pour tout le site, pas seulement la page qui l'a provoquée.
