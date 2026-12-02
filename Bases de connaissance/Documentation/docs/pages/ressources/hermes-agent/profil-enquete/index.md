---
title: L'appropriation d'une enquête
---

# L'appropriation d'une enquête

Le dépôt de chaque enquête porte un miroir d'éléments de profil, le dossier `Hermes Agent/` du dépôt. Il ne s'agit pas d'un profil Hermes installable, le profil commun [narragora](../profil-narragora/soul.md) reste l'unique profil. Le miroir reçoit ce que l'officiel laisse libre, deux dossiers livrés vides par le template :

- `Hermes Agent/profil-narragora/`, les miroirs de nom des skills officielles. L'enquête y dépose, au fil du besoin, un fichier portant le même nom qu'une skill officielle (par exemple `enquete-strategie/SKILL.md`). Ses éléments complètent la skill installée dans le Hermes local, ils ne la contredisent jamais. La mise à jour du profil n'écrase jamais ce dossier.
- `Hermes Agent/enquete/`, la zone libre de l'équipe de l'enquête. Chaque enquête en fait ce qu'elle veut, des documents, des skills, des gabarits.

Le miroir ne porte ni `SOUL.md`, ni `MEMORY.md`, ni `USER.md`, ni `distribution.yaml` : ces fichiers appartiennent au profil officiel, verrouillé par l'officiel. Le fichier d'identité du profil commun vit dans la section [Profil narragora](../profil-narragora/soul.md).

## L'exemple du dépôt officiel

Narragora se traite lui-même comme une enquête, son dépôt officiel porte son propre miroir. L'équipe du dépôt y a déposé les skills de maintenance du dispositif, dans `Hermes Agent/enquete/skills/` :

- [Maintenir la documentation](skills/narragora-docs.md)
- [Auditer la documentation](skills/audit-documentation.md)
- [Gérer le dépôt Git de Narragora](skills/narragora-git.md)
- [Gestion stack RAG](skills/narragora-lightrag.md)
- [Gestion Hindsight](skills/narragora-hindsight.md)

Cet exemple montre ce qui peut se faire, chaque enquête choisit sa propre appropriation.
