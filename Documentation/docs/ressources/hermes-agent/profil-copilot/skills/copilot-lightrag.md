---
title: Déployer les services et le corpus
---

# Déployer les services et le corpus

Skill du domaine LightRAG du profil Copilot. Elle porte le déploiement de la stack Docker mutualisée du poste et le pilotage du corpus documentaire.

<div class="step-tools" markdown>
<span class="tool-tag">Hermes Agent</span>
</div>

## Ce que fait l'agent

1. Il déploie la stack Docker du profil Copilot dans le dossier caché `~/.narragora/`, l'unique emplacement de tout ce qui est Narragora sur le poste (le clone du dépôt officiel dans `~/.narragora/narragora/`, la stack mutualisée à la racine, les stacks d'enquête dans `enquetes/`), à partir des modèles officiels de chaque service (Hindsight et sa base, l'instance LightRAG de la Documentation, Qdrant, Crawl4AI). Les conteneurs gardent leurs données en local sur le poste. **Le port de Hindsight suit le poste**, si un autre Hindsight tourne déjà sur 8888, le déploiement retient le premier port libre suivant (8889, puis 8890, et ainsi de suite) et Hermes pointe sur le port retenu (le détail sur [Docker compose – Copilot](../../../services-locaux/docker-compose/copilot.md)).
2. Il vérifie chaque service par sa probe de santé, le gestuel complet vit sur [Docker compose – Copilot](../../../services-locaux/docker-compose/copilot.md#5-verifier-la-stack).
3. Il pilote le **corpus documentaire**, l'instance LightRAG du corpus de la documentation (port 9621). La synchronisation du corpus est un acte **à la demande**, jamais automatique. Le gestuel complet (pull, reconstruction des vecteurs, import, commit, push) vit dans le `README.md` du dossier `LightRAG/` du dépôt officiel.
4. La stack déployée et vérifiée, il installe le profil Enquête au nom choisi par le professionnel, lui applique le bloc modèle du poste et son niveau de raisonnement (le modèle de Narragora, au niveau high, s'applique à la création), puis conduit l'ouverture de l'enquête avec lui. La procédure d'ouverture vit dans [Ouvrir une enquête](../../profils-enquete/ouvrir-enquete.md).

## Le rôle du professionnel

**Fournir les clés API** : l'agent demande chaque clé au moment où le déploiement l'appelle, le professionnel la fournit. Il valide chaque étape dont l'agent rend compte. Le dossier de travail du profil Copilot reste le dossier standard d'un profil Hermes, la stack vit dans `~/.narragora/`.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Gérer le dépôt Git de Narragora](copilot-git.md).
