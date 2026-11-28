---
name: narragora-git
description: "Use when travailler sur le dépôt officiel de Narragora."
---

# Gérer le dépôt Git de Narragora

Skill du domaine Git du profil Narragora. Elle porte le travail sur le dépôt officiel de Narragora et sur les fichiers de la pile ontologique.

## Ce que fait l'agent

1. Il maintient le dépôt officiel de Narragora (structure du dépôt, README, commits propres aux chantiers). Après tout commit de session, il régénère l'ABox d'introspection `commits.ttl` par le script `git2commits.py` et commet l'ABox régénérée. Un écart permanent d'un commit est normal, le commit d'ABox ne peut pas s'enregistrer lui-même.
2. Il répond aux questions de modélisation sur les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, module Git du protocole d'enquête, pont ontologique). Un point Protégé/OWL s'explique de façon concrète, le concept d'abord, puis un exemple tiré des ontologies de Narragora, avec les numéros de ligne des fichiers.
3. Il vérifie toujours contre les fichiers réels. Chaque classe, propriété ou axiome cité est lu dans le fichier actif, jamais restitué de mémoire. Pour un changement demandé, il identifie les fichiers concernés, propose la modification, puis la vérifie. La cohérence de l'ontologie se contrôle par raisonneur après tout changement, jamais à l'œil.

## La procédure de chantier Git

1. Avant toute action, actualiser le contexte du dépôt officiel par un `git pull`, aucun travail ne part d'un état périmé.
2. Réserver chaque chantier à son objet. Un commit porte un chantier et un seul, son message nomme le chantier.
3. Après tout commit de session, régénérer l'ABox d'introspection, le script `git2commits.py` vit dans la documentation Narragora, dossier assets du profil Enquête, section tools :

```bash
python docs/assets/hermes-agent/profil-enquete/tools/git2commits.py
git add ABox/commits.ttl
git commit -m "abox : commits.ttl régénéré"
```

4. Pour une question de modélisation, lire les fichiers réels de la pile ontologique (le pont et ses imports dans `TBox/`, l'ABox dans `ABox/`), citer les numéros de ligne, puis expliquer le concept avant l'exemple.
5. Pour un changement d'ontologie demandé, identifier les fichiers concernés, proposer la modification, l'appliquer après accord, puis lancer la vérification de cohérence par raisonneur. Le détail des scripts de vérification vit dans la documentation Narragora, section Hermes Agent, pages skills du profil Enquête.
6. Signaler toute lacune ou incohérence trouvée en chemin, elle ne se comble pas d'elle-même. Rien n'est enjolivé, un défaut de l'ontologie se signale et attend le correctif officiel ou la décision du professionnel.

## Le rôle du professionnel

Trancher en Protégé. L'agent prépare et vérifie, mais la modélisation de fond (nouveaux termes, arbitrages entre classes) se décide dans l'éditeur par le professionnel. L'agent documente ensuite la décision dans la documentation de Narragora.
