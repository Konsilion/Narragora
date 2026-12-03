---
title: Gérer la stack
---

# Gérer la stack

Skill du domaine Docker du profil Narragora. Elle porte la gestion de la stack Docker du poste : le déploiement des services, des instances d'enquête et de la banque mémoire du poste, la vérification de la stack en service. Une référence par service en détaille le gestuel, embarquée par les pages qui suivent.

<div class="step-tools" markdown>
<span class="tool-tag">Docker</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/SKILL.md"
`````

Le rôle du professionnel dans la skill : fournir les clés privées du poste et valider les étapes du déploiement, aucune clé ne transite par le chat. L'agent déploie la stack service après service, vérifie par probes et rend compte. Le détail de la stack vit dans [La stack Narragora](../../../../services-locaux/docker-compose/narragora.md).

La page du profil qui déploie cette skill : [SOUL.md du profil Narragora](../../soul.md). La skill suivante : [LightRAG](lightrag.md).
