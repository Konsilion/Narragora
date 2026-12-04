# Peupler l'ontologie

Ce guide méthodologique s'adresse à tous les participants d'une vague d'enquête (enquêteurs, contributeurs d'atelier, relecteurs). Il définit la grille de lecture commune (**dépouiller, ancrer, proposer, situer**) pour transformer un énoncé en connaissances peuplées.

## Le principe

> Un énoncé (une phrase, un paragraphe, un compte rendu) n'est jamais une information flottante : c'est un ensemble de propositions que quelqu'un porte sur des événements, inscrites dans un récit. Peupler l'ontologie, c'est rendre explicites ces quatre dimensions.

Les classes mentionnées (Event, Acteur, Proposition, Narrative...) sont celles de l'ontologie de Narragora, ancrée sur le CIDOC CRM[^crm] et le module narratif[^narrative]. L'« inscription » est un terme opérationnel de Narragora (le genre d'une inscription relève du [thésaurus](../ressources/ontologies/thesaurus.md)), porté dans le graphe par les mêmes classes. La grille vaut quel que soit le canal de saisie, peuplement par le script de l'agent (voie « Avec IA ») ou saisie humaine dans Kumu (voir [Mener la vague d'enquête, étape 3](mener-vague-enquete.md#etape-3-peupler-lontologie)).

## Opération 1 : Dépouiller : de quoi parle ton énoncé ?

Relis ton énoncé et repère chaque mention. Pour chacune, demande *quel type de chose* c'est.

| Si c'est... | Alors c'est... |
|---|---|
| ce qui se passe | un **événement** |
| une personne, une organisation | un **acteur** |
| une date, un lieu | un temps, un lieu |
| un document, un propos recueilli | une **inscription** (son genre vient du thésaurus, par exemple article, carte, entretien...[^inscription]) |
| un chiffre, une observation | une **mesure**, une observation |
| un raisonnement, une prise de position | une **argumentation**, une croyance |

??? example "Exemple"

    *« Lors de la réunion publique du 12 mars à la salle des fêtes, l'élue Mme Martin a annoncé que la zone humide serait classée en 2027, ce qui a provoqué l'opposition des agriculteurs ; le compte rendu est sur le site de la mairie. »*

    Dépouillé : 1 événement (la réunion) · 1 acteur (Mme Martin) · 1 lieu (salle des fêtes) · 1 date (12 mars) · 1 inscription (le compte rendu).

## Opération 2 : Ancrer : remonte à l'événement

Chaque proposition se rattache à un événement. Pose les quatre questions suivantes.

- *Qu'est-ce que l'événement a produit ?* (documents, annonces, décisions)
- *Qui était là, et en quel rôle ?* (acteur + rôle, par exemple organisateur, scribe, expert...)
- *Qu'ont-ils fait comme activité ?*
- *Quels effets ces activités ont-ils eus ?* (chaîne causale vers d'autres événements)

??? example "Exemple (suite)"

    L'événement « réunion publique » voit participer Mme Martin en rôle d'orateur. L'annonce du classement y a été produite. L'événement « opposition des agriculteurs » en est l'effet (chaîne causale).

## Opération 3 : Proposer : décompose en propositions, ancre-les dans les inscriptions

Découpe l'énoncé en phrases élémentaires, chacune devenant une **proposition** (sujet–prédicat–objet). Puis demande *où cela est écrit, enregistré ou montré*.

- Le média qui encode le propos est une **inscription**.
- La portion exacte citée est un **chunk**, item Zotero de type « document » (passage de texte, plage d'un enregistrement, zone d'une image), localisé précisément dans le média.
- L'affirmation atomique est une **assertion**, item de la bibliothèque Zotero qui porte la phrase et renvoie à ses chunks par les chips de sa note enfant.

**Toute proposition doit pouvoir être citée. Sans assertion, elle n'est pas sourcée ; une assertion sans chunk n'est pas citable.**

La chaîne de citation vit d'un bout à l'autre : affirmation → assertion → chunk → inscription. L'affirmation renvoie à une **assertion**, item de la bibliothèque Zotero qui porte la phrase atomique et sa localisation, et l'assertion renvoie à ses chunks par les chips de sa note enfant ; une proposition ne s'appuie jamais sur un chunk directement. Dans le peuplement par le script, le chunk peuplé est le chunk Zotero créé depuis le JSON de la vague (gestuel : [skill Conduire la vague, référence chunks-narration](../ressources/hermes-agent/profil-narragora/skills/enquete-vague.md)), et c'est la **clé Zotero** du chunk qui fait l'identité du `TextChunk` peuplé dans l'ABox — la citation en est le contenu, pas la clé. Une proposition sans assertion, ou dont l'assertion ne porte aucun chunk de la vague, est rejetée par le script. Le détail technique vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md).

Chaque proposition peuplée porte en outre l'ID de la vague d'enquête (le détail des contrôles vit dans la skill [Piloter Kumu](../ressources/hermes-agent/profil-narragora/skills/enquete-kumu.md)).

??? example "Exemple (suite)"

    La proposition *« la réunion a produit l'annonce du classement en 2027 »* est citée dans le compte rendu. Le chunk est la phrase exacte du document qui porte cette annonce.

!!! tip "Le critère de décomposabilité"

    Si tu peux le dire en une phrase simple sujet–verbe–complément, c'est une proposition. Si tu ne peux pas, demande-toi ce qui manque.

## Opération 4 : Situer : rattache au récit

Dernière opération, **jamais optionnelle**. *Dans quel récit cet énoncé s'inscrit-il, et qui parle ?*

- L'événement appartient à un **récit** (celui de l'enquête, ou d'un acteur).
- Le propos est porté par quelqu'un qui raconte (une **narration**).
- L'ordre dans lequel on te l'a raconté n'est pas l'ordre chronologique des faits. C'est la distinction entre l'ordre du discours et la chaîne causale des événements.

Situer, c'est rendre explicite cette mise en récit. Un énoncé n'est jamais neutre, c'est toujours quelqu'un qui raconte, dans un ordre choisi.

??? example "Exemple (fin)"

    L'énoncé complet s'inscrit dans le récit « controverse de la zone humide ». Le compte rendu de la mairie propose un récit parmi d'autres. Les agriculteurs en produisent un autre, sur les mêmes événements.

## Les pièges fréquents

| Piège | Symptôme | Remède |
|---|---|---|
| Opération 4 zappée | « c'est un fait, pas un récit » | Toujours demander qui parle, et dans quel récit. |
| Énoncé vague | « les acteurs se sont opposés » | La grille répond d'elle-même (*qui, précisément ? où est-ce écrit ?*) |
| Proposition non sourcée | une affirmation sans assertion | Pas d'assertion sourcée par un chunk = pas de proposition |
| Rôle implicite | l'acteur est relié sans rôle | Toute participation porte un rôle (organisateur, scribe, expert...) |

[^crm]: Crofts, N., Doerr, M., Gill, T., Stead, S., & Stiff, M. (eds.) (2023). *Definition of the CIDOC Conceptual Reference Model*. ISO 21127:2023. [cidoc-crm.org](https://cidoc-crm.org/)

[^narrative]: Bartalesi, V., Meghini, C., & Metilli, D. (2016). *Steps Towards a Formal Ontology of Narratives Based on Narratology*. OASIcs, CMN 2016. [DOI: 10.4230/OASIcs.CMN.2016.4](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.CMN.2016.4)

[^inscription]: Une inscription est une trace écrite ou matérielle par laquelle une position, un cadrage ou un compromis est fixé et circule (article, rapport, loi, courriel, carte, enregistrement). Le genre de l'inscription est un type du thésaurus de Narragora.
