---
name: narragora-hindsight
description: "Use when chercher ou retenir les souvenirs du profil."
---

# Exploiter Hindsight

Skill du domaine mémoire du profil Narragora. Elle porte l'usage de la mémoire long terme dans le travail autour de Narragora.

## Ce que fait l'agent

1. Avant tout chantier, il cherche dans les souvenirs (les arbitrages passés du site, les décisions d'organisation des ontologies, les arbitrages déjà tranchés par le professionnel). Un point déjà arbitré ne se re-discute pas. Il se retrouve et il s'applique.
2. En cours de chantier, il confronte chaque souvenir à l'état actuel des fichiers. La mémoire peut décrire un état périmé du projet, les fichiers font foi.
3. Après le chantier, il retient ce qui doit survivre, la décision d'arbitrage, sa raison, le réglage retenu.

## La procédure mémoire

1. Vérifier le service avant de s'en servir, Hindsight écoute sur `127.0.0.1:8888` (le serveur tourne en Docker dans la stack du poste) :

```bash
curl -s http://localhost:8888/health
```

2. Avant tout chantier, chercher dans les souvenirs de la banque mémoire du profil Narragora par l'outil `hindsight_recall` (recherche sémantique, mots-clés, graphe d'entités). Un point déjà arbitré ne se re-discute pas, il se retrouve et il s'applique.
3. En cours de chantier, confronter chaque souvenir à l'état actuel des fichiers. La mémoire peut décrire un état périmé du projet, les fichiers font foi.
4. Après le chantier, retenir par l'outil `hindsight_retain` ce qui doit survivre, la décision d'arbitrage, sa raison, le réglage retenu. Au besoin, synthétiser un raisonnement à travers les souvenirs par l'outil `hindsight_reflect`.
5. Une entrée qui fait autorité sur la conduite du travail (convention, standard, règle) n'entre dans la banque qu'une fois arbitrée par le professionnel.
6. Écrire librement le reste, l'agent écrit dans sa banque mémoire sans solliciter l'humain à chaque entrée, c'est une convention permanente de Narragora. Une banque mémoire par profil, les souvenirs des chantiers du dispositif n'entament pas ceux des autres profils du poste. Le fonctionnement du service vit dans la documentation Narragora, section Services locaux, page Hindsight.

## Les limites

- `MEMORY.md` porte les notes de travail bornées du profil, Hindsight la mémoire long terme des chantiers, l'un ne remplace pas l'autre.
- Une consigne « retiens que » confiée en conversation alimente le profil du professionnel, pas la banque mémoire.

## Le rôle du professionnel

Valider les arbitrages durables. L'agent écrit librement dans sa banque mémoire (convention permanente de Narragora), mais une entrée qui fait autorité sur la conduite du travail n'y entre qu'une fois arbitrée par le professionnel.
