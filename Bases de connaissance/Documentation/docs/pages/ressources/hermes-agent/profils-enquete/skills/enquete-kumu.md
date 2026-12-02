---
title: Piloter Kumu
---

# Piloter Kumu

Skill du domaine graphe du profil Enquête. Elle porte le cycle complet du graphe, le peuplement par le script, le passage dans Kumu, le contrôle du travail manuel, et la surveillance de la cohérence.

<div class="step-tools" markdown>
<span class="tool-tag tool-tag--code">peupler-individus.py</span>
<span class="tool-sep" aria-hidden="true">→</span>
<span class="tool-tag tool-tag--code">verifier-individus.py</span>
<span class="tool-sep" aria-hidden="true">→</span>
<span class="tool-tag">Kumu</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "docs/assets/hermes-agent/profil-enquete/skills/enquete-kumu/SKILL.md"
`````

Chaque assertion renvoie à un fragment d'inscription, c'est la [grille de peuplement](../../../../tutoriel/peupler-ontologie.md) : dépouiller, ancrer, proposer, situer. La saisie manuelle s'appuie sur le [template d'import Kumu](../../../../../assets/hermes-agent/profil-enquete/kumu/import_kumu_template.xlsx), le détail du service vit dans [Graphe SNA](../../../services-en-ligne/graphe-sna.md).

Le rôle de l'enquêteur dans la skill : valider et corriger dans Kumu, jusqu'aux cinq contrôles au vert.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Gérer le dépôt Git de l'enquête](enquete-git.md).
