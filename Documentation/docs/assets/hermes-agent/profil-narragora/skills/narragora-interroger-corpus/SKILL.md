---
name: narragora-interroger-corpus
description: "Use when interroger le corpus de la documentation."
---

# Interroger le corpus de la documentation

Skill du domaine LightRAG du profil Narragora. Elle porte l'interrogation du corpus de la documentation, indexé dans l'instance LightRAG de la Documentation (port 9621), déployée par la skill `narragora-lightrag`.

## Ce que fait l'agent

1. Il interroge l'instance LightRAG de la Documentation (port 9621), le service tourne dans la stack racine du poste, déployée par la skill `narragora-lightrag`.
2. La synchronisation du corpus est un acte à la demande, jamais automatique, portée par la skill `synchronisation-rag`, appelée depuis celle-ci.

## La procédure d'interrogation

1. Vérifier la probe de santé de l'instance :

```bash
curl -s http://127.0.0.1:9621/health
```

2. Interroger le corpus par l'API de l'instance. LightRAG ne répond que depuis les documents réellement ingérés, un texte absent du corpus ne peut être ni retrouvé ni cité.
3. Restituer les résultats sourcés, chaque réponse cite les documents du corpus.

## Le rôle du professionnel

Demander les interrogations. Le professionnel formule ses questions sur le corpus de la documentation, l'agent interroge l'instance et restitue les résultats sourcés.
