---
name: enquete-hindsight
description: "Use when chercher ou retenir les souvenirs de l'enquête."
---

# Exploiter Hindsight

Skill du domaine mémoire du profil Enquête. Elle porte l'usage de la mémoire long terme dans la conduite de l'enquête.

## Ce que fait l'agent

1. Avant tout chantier, il cherche dans les souvenirs de la banque mémoire du profil (stratégies validées, arbitrages, événements retenus des vagues passées). Un point déjà arbitré ne se re-discute pas, il se retrouve et il s'applique.
2. En cours de vague, il confronte chaque souvenir à l'état actuel du dossier de la vague dans Zotero. La mémoire peut décrire un état périmé de l'enquête, les fichiers font foi.
3. Après la vague, il retient ce qui doit survivre (la décision d'arbitrage, sa raison, le réglage retenu), pour la vague suivante.

## La procédure mémoire

1. Vérifier le service avant de s'en servir, Hindsight écoute sur `127.0.0.1:8888` (le serveur tourne en Docker dans la stack mutualisée du poste, déployée par le profil Narragora) :

```bash
curl -s http://localhost:8888/health
```

2. Avant tout chantier, chercher dans les souvenirs de la banque mémoire du profil Enquête par l'outil `hindsight_recall` (recherche sémantique, mots-clés, graphe d'entités). Un point déjà arbitré ne se re-discute pas, il se retrouve et il s'applique.
3. En cours de vague, confronter chaque souvenir à l'état actuel du dossier de la vague dans Zotero. La mémoire peut décrire un état périmé de l'enquête, les fichiers font foi.
4. Après la vague, retenir par l'outil `hindsight_retain` ce qui doit survivre, la décision d'arbitrage, sa raison, le réglage retenu, pour la vague suivante. Au besoin, synthétiser un raisonnement à travers les souvenirs par l'outil `hindsight_reflect`. Les trois outils et le fonctionnement du service vivent dans la documentation Narragora, section Services locaux, page Hindsight.
5. Une entrée qui fait autorité sur la conduite de l'enquête n'entre dans la banque qu'une fois arbitrée par l'enquêteur.
6. Écrire librement le reste, l'agent écrit dans sa banque mémoire sans solliciter l'humain à chaque entrée, c'est une convention permanente de Narragora. Une banque mémoire par profil, les souvenirs de cette enquête n'entament pas ceux des autres profils du poste, le profil Narragora comme les profils Enquête.

## Les limites

- `MEMORY.md` porte les notes de travail bornées du profil, Hindsight la mémoire long terme des enquêtes, l'un ne remplace pas l'autre.
- La mémoire entre sessions est portée par l'agent seul, des deux côtés de la boucle, l'enquêteur n'écrit pas dans la banque.

## Le rôle de l'enquêteur

Valider les arbitrages durables. L'agent écrit librement dans sa banque mémoire (convention permanente de Narragora), mais une entrée qui fait autorité sur la conduite de l'enquête n'y entre qu'une fois arbitrée par l'enquêteur.
