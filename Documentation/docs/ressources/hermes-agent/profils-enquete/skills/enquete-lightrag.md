---
title: Interroger le corpus de l'enquête
---

# Interroger le corpus de l'enquête

Skill du domaine connaissance du profil Enquête. Elle porte l'interrogation du corpus de l'enquête, indexé dans son instance LightRAG. Son périmètre précis se définit à l'usage de la première enquête.

<div class="step-tools" markdown>
<span class="tool-tag">LightRAG</span>
</div>

## Ce que fait l'agent

1. Il interroge l'instance LightRAG de l'enquête, sur le port attribué à l'ouverture de l'enquête (le détail du service vit dans [LightRAG](../../../services-locaux/lightrag.md)).
2. La synchronisation du corpus est un acte **à la demande**, jamais automatique. On demande au profil de synchroniser son instance, l'agent rend compte. Le gestuel complet vit dans le `README.md` du dossier `LightRAG/` du dépôt de l'enquête.

## Le rôle de l'enquêteur

**Demander les interrogations** : l'enquêteur formule ses questions sur le corpus, l'agent interroge l'instance et restitue les résultats sourcés.

Les pages du profil qui portent cette conduite : [SOUL.md](../soul.md), [MEMORY.md](../memory.md), [USER.md](../user.md). La skill suivante : [Exploiter Hindsight](enquete-hindsight.md).
