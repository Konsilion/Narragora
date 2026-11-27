---
title: Maintenir la documentation
---

# Maintenir la documentation

Skill du domaine documentation du profil Copilot. Elle porte l'écriture, la retouche et la vérification des pages du site de documentation de Narragora.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

1. Il applique la demande de changement (page nouvelle, retouche, restructuration) dans les fichiers du site, en suivant les conventions du site (le vocabulaire consacré se définit dans le [Glossaire](../../../glossaire.md)). Une information vit à un seul endroit, chaque autre mention est un lien vers elle.
2. Il met la navigation à jour en même temps que les fichiers. Une page déplacée ou supprimée voit ses liens recâblés dans toutes les directions.
3. Il **valide chaque chantier par un build propre du site**. Le build doit passer sans erreur, et l'état servi se vérifie sur le site construit, pas au souvenir de la page. C'est le build qui fait foi. Un changement non vérifié n'est pas livré.

## Le rôle du professionnel

**Décider des arbitrages éditoriaux** : structure des sections, vocabulaire consacré, choix d'un terme sur un autre. L'agent exécute et vérifie. Les arbitrages de fond appartiennent au professionnel, et une correction qu'il formule devient la règle pour tout le site, pas seulement la page qui l'a provoquée.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Exploiter Hindsight](copilot-hindsight.md).
