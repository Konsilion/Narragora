---
title: Gérer le dépôt Git de Narragora
---

# Gérer le dépôt Git de Narragora

Skill du domaine Git du profil Copilot. Elle porte le travail sur le dépôt officiel de Narragora et sur les fichiers de la pile ontologique.

<div class="step-tools" markdown>
<span class="tool-tag">Git</span>
</div>

## Ce que fait l'agent

1. Il maintient le **dépôt officiel de Narragora** (structure du dépôt, README, commits propres aux chantiers). Après tout commit de session, il régénère l'ABox d'introspection `commits.ttl` par le script `git2commits.py` et commet l'ABox régénérée (le script et le rendez-vous d'inspection sont décrits dans [Maintenance du pont](../../../ontologies/maintenance.md)). Un écart permanent d'un commit est normal, le commit d'ABox ne peut pas s'enregistrer lui-même.
2. Il répond aux questions de modélisation sur les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, module Git du protocole d'enquête, pont ontologique). Un point Protégé/OWL s'explique de façon concrète, le concept d'abord, puis un exemple tiré des ontologies de Narragora, avec les numéros de ligne des fichiers.
3. Il vérifie toujours contre les **fichiers réels**. Chaque classe, propriété ou axiome cité est lu dans le fichier actif, jamais restitué de mémoire. Pour un changement demandé, il identifie les fichiers concernés, propose la modification, puis la vérifie. La cohérence de l'ontologie se contrôle par raisonneur après tout changement, jamais à l'œil, le gestuel complet vit dans [Maintenance du pont](../../../ontologies/maintenance.md).

## Le rôle du professionnel

**Trancher en Protégé** : l'agent prépare et vérifie, mais la modélisation de fond (nouveaux termes, arbitrages entre classes) se décide dans l'éditeur par le professionnel. L'agent documente ensuite la décision dans la documentation de Narragora.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Maintenir la documentation](copilot-docs.md).
