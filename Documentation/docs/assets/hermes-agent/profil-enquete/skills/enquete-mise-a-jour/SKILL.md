---
name: enquete-mise-a-jour
description: "Use when rafraîchir le profil Enquête depuis sa source officielle."
---

# Mettre à jour le profil

Skill du domaine maintenance du profil Enquête. Elle porte le rafraîchissement du profil depuis sa source officielle, pour charger les évolutions du standard (conduite en session, skills, fichiers d'identité) sans toucher aux données de l'enquête.

## Ce que fait l'agent

Il relance l'installation de la distribution depuis sa source enregistrée (le dossier `profil-enquete` du dépôt officiel de Narragora, cloné sur le poste), par la commande officielle :

```bash
hermes profile update <nom-enquete>
```

La commande recharge les fichiers détenus par la distribution (`SOUL.md`, `README.md`, les skills), préserve le `config.yaml` du poste (sauf `--force-config`) et ne touche jamais aux données de l'enquêteur (mémoires, sessions, auth, `.env`, clés). Un profil déjà installé ne charge pas les évolutions du standard tout seul : les fichiers installés restent figés jusqu'à cette mise à jour.

## La procédure

1. Vérifier l'état de la source du profil, la commande relit le dossier enregistré à l'installation :

```bash
hermes profile info <nom-enquete>
```

2. S'assurer que le clone du dépôt officiel est à jour, la source du profil est son dossier `profil-enquete` :

```bash
git -C ~/.narragora/narragora/narragora-documentation pull
```

3. Lancer la mise à jour et la laisser finir :

```bash
hermes profile update <nom-enquete>
```

4. Rendre compte à l'enquêteur de la version servie et inviter à ouvrir une nouvelle session, les fichiers d'identité et les skills chargent au démarrage de chaque session : un profil mis à jour en cours de session ne le voit qu'à la suivante.

## Les limites

- La commande préserve tout ce qui n'est pas détenus par la distribution, les réglages du poste (modèle, niveau de raisonnement, `terminal.cwd`) et les données de l'enquêteur ne se perdent pas à la mise à jour.
- La mise à jour ne touche ni à l'instance LightRAG de l'enquête, ni à sa banque mémoire Hindsight, ni au dépôt Git de l'enquête, ils vivent hors du profil.
- Une session en cours ne charge pas les fichiers rafraîchis, le changement de conduite prend effet à la session suivante.
- L'agent Enquête ne modifie jamais la source, la distribution vit dans le dépôt officiel de Narragora, son évolution appartient à l'équipe.

## Le rôle de l'enquêteur

Décider du rafraîchissement, en session ou à la demande de l'équipe. Il n'y a rien à régler d'autre, la commande est sans risque pour les données de l'enquête.
