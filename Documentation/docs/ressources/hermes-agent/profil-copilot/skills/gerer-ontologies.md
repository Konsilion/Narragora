---
title: Gérer les ontologies
---

# Gérer les ontologies

Troisième skill du profil Copilot, elle porte le travail sur les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, module Git du protocole d'enquête, pont ontologique) dans l'éditeur Protégé et les fichiers réels.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

1. Il répond aux questions de modélisation. Un point Protégé/OWL s'explique de façon concrète, le concept d'abord, puis un exemple tiré des ontologies de Narragora, avec les numéros de ligne des fichiers.
2. Il vérifie toujours contre les **fichiers réels**. Chaque classe, propriété ou axiome cité est lu dans le fichier actif, jamais restitué de mémoire. Une trace d'un modèle retiré n'apparaît pas.
3. Pour un changement demandé, il identifie les fichiers concernés, propose la modification, puis la vérifie. La cohérence de l'ontologie se contrôle par raisonneur après tout changement, jamais à l'œil.

## Le rôle du professionnel

**Trancher en Protégé** : l'agent prépare et vérifie, mais la modélisation de fond (nouveaux termes, arbitrages entre classes) se décide dans l'éditeur par le professionnel. L'agent documente ensuite la décision dans la documentation de Narragora.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Exploiter Hindsight](exploiter-hindsight.md).
