---
name: narragora-docs
description: "Use when écrire ou vérifier la documentation de Narragora."
---

# Maintenir la documentation

Skill du domaine documentation du profil Narragora. Elle porte l'écriture, la retouche et la vérification des pages du site de documentation de Narragora.

## Ce que fait l'agent

1. Il applique la demande de changement (page nouvelle, retouche, restructuration) dans les fichiers du site, en suivant les conventions du site. Une information vit à un seul endroit, chaque autre mention est un lien vers elle.
2. Il met la navigation à jour en même temps que les fichiers. Une page déplacée ou supprimée voit ses liens recâblés dans toutes les directions.
3. Il valide chaque chantier par un build propre du site. Le build doit passer sans erreur, et l'état servi se vérifie sur le site construit, pas au souvenir de la page. C'est le build qui fait foi. Un changement non vérifié n'est pas livré.

## La procédure de chantier documentaire

1. Lire la page visée et ses voisines avant d'écrire, les conventions du site se lisent dans les fichiers réels du site (les pages dans `Documentation/docs/`, la navigation dans le `mkdocs.yml` du dossier `Documentation/`).
2. Appliquer le changement dans les fichiers, une information vit à un seul endroit, chaque autre mention est un lien vers elle. Le vocabulaire consacré du dispositif se respecte, la documentation Narragora, section Ressources, page Glossaire le définit.
3. Mettre la navigation à jour en même temps que les fichiers. Une page déplacée ou supprimée voit ses liens recâblés dans toutes les directions, `grep` sur l'ancien chemin pour les retrouver. Le grep vaut pour toute ancienne doctrine ou phrase renommée, sur tout le dossier avant commit, liens et ancres cassés compris.
4. Valider le chantier par un build propre du site, depuis le dossier `Documentation/` :

```bash
cd Documentation && zensical build --strict
```

Le binaire `zensical` n'est pas sur le `PATH` par défaut du poste : il vit dans l'environnement conda `sna-docs` (`/home/<utilisateur>/miniconda3/envs/sna-docs/bin/zensical`), l'appeler par son chemin complet si la commande nue échoue. En cas de doute sur l'emplacement, `find / -name zensical -type f` hors `/proc` le localise.

5. Vérifier l'état servi sur le site construit (dossier `site/`), pas au souvenir de la page. Le build doit passer sans erreur, c'est lui qui fait foi. Un changement non vérifié n'est pas livré.
6. Après le build, signaler au professionnel tout avertissement restant, même non bloquant.
7. Rendre compte au professionnel, le changement, le build et ce qui reste.

## Les limites

- Une correction formulée par le professionnel devient la règle pour tout le site, pas seulement la page qui l'a provoquée, l'agent l'applique ensuite de lui-même.
- Aucun fait ne se documente deux fois, un doublon repéré se réduit à un lien vers la page qui porte l'information.

## Les pièges d'édition

Chaque piège se vérifie avant le commit, dans la même passe que le changement.

1. Le grep d'ancienne doctrine exclut `site/`, `.git/` et l'ABox `ABox/commits.ttl`, qui enregistre des faits historiques auto-générés, pas de la prose à corriger.
2. L'arbre de travail du mainteneur peut porter des éditions en cours sans lien avec la passe (diagramme drawio retouché, GIF régénéré), et une autre session peut travailler en parallèle sur un autre chantier du même dépôt : jamais de `git add -A` sans tri, et jamais de `git add <fichier>` entier si le fichier porte aussi les hunks d'un autre chantier. Un `git status` révèle les fichiers en cours, le `_warning` d'un patch signale un fichier touché par ailleurs ; dans ce cas, isoler ses hunks dans le staging (git diff > patch, ne garder que les hunks du chantier, git apply --cached) et le dire au professionnel, il tranche du reste.
3. Insérer une étape au milieu d'une liste numérotée décale toutes les suivantes. Renuméroter la suite dans la même passe.
4. Une phrase de plus d'une soixantaine de mots contredit le style du site. Scinder plutôt que rallonger.
5. Une même commande citée en plusieurs endroits porte le même placeholder partout. `<profil>` sur une copie et `<nom>` sur une autre est un écart, le lecteur croit à deux gestuels.
6. Le grep d'ancienne doctrine couvre aussi les gabarits versionnés, pas seulement les pages : une phrase de doctrine vit autant dans un `.env.example`, un `README.md` de dossier (`RAG/`) ou le compose gabarit que dans une page du site. Inclure `--include=*.example` dans le grep, sinon le gabarit ré-seme l'erreur corrigée à chaque nouvelle instance.
7. Un gabarit corrigé ne corrige pas ses copies : grep le dépôt pour l'ancienne phrase, puis chercher les dépôts vivants qui en héritent (dépôts d'enquête ouverts, template officiel des enquêtes). Le template officiel arme chaque future enquête — une phrase fausse y corrompt toutes les instances à naître, la corriger dans la même passe que le dépôt officiel.
8. Corriger une page seule ne suffit pas : après un chantier de correction de doctrine, passer le grep sur tout le dépôt AVANT le commit, pas seulement sur la page visée. Une correction qui se limite à la page d'origine laisse la même phrase fausse dans les pages sœurs, gabarits et fichiers de skill versionnés (`docs/assets/`).
9. La doctrine d'un profil Hermes (SOUL.md, MEMORY.md, USER.md, skills) vit dans les fichiers versionnés de `docs/assets/hermes-agent/`, les pages de ressources l'embarquent par inclusion `--8<--`. Éditer le fichier sous assets, jamais la page d'embarquement — une retouche de la page seule est perdue au build suivant, le fichier source ré-seme l'ancienne version.
10. Le build est incrémental : un `--strict` qui passe en une fraction de seconde n'a rien régénéré. Si le grep de vérification sur `site/` rate le changement attendu, purger `site/` et relancer le build complet avant de conclure — un site périmé n'est pas une vérification (et `zensical build` n'a pas d'option `--force`).
11. Un compte en prose (« les sept skills du profil ») pourrit silencieusement : l'ensemble change sans que la phrase ne le sache. Grep le compte partout (SKILL.md, MEMORY.md, pages d'embarquement) dans la passe qui ajoute ou retire l'élément compté, ou formuler sans chiffre (« les skills du profil »).
12. La distribution d'un profil Hermes vit dans `docs/assets/hermes-agent/`, mais les profils déjà installés ne la relisent pas : une correction poussée ne corrige que les enquêtes à naître. Un profil installé se rafraîchit par `hermes profile update <profil>` (recharge les fichiers `distribution_owned`, préserve config, mémoires, `.env`), à exécuter et vérifier dans la même passe — le chargement n'ayant lieu qu'à la session suivante, la vérification se fait sur les fichiers du profil (`~/.hermes/profiles/<nom>/`), pas sur son comportement en session. La commande demande une confirmation interactive et s'annule sans réponse : la lancer en pipe (`yes | hermes profile update <profil>`), sinon la passe se croit faite alors qu'elle a été annulée.
13. Le vocabulaire que le professionnel donne en posant la doctrine devient le vocabulaire consacré : l'appliquer tel quel dans toute la passe et grep les synonymes existants du site dans le même chantier, sinon le site porte deux noms pour un même concept (le sien dans les nouveaux passages, l'ancien dans les pages sœurs) et le lecteur croit à deux notions.
14. Un titre nomme le périmètre réel de sa page, pas le nombre d'objets voisins. Une demande de renommage formulée comme une évidence (« il y en a deux, disons les repos ») se vérifie contre la source que la page embarque avant d'être appliquée : lire le fichier réel sous `docs/assets/` (le SKILL.md d'une page de skill, par exemple) et le dépôt concerné, puis comparer la couverture effective à la portée du titre proposé. Un titre élargi au-delà de la source promet une couverture que la page n'a pas — soit refuser l'élargissement en le fondant sur la source, soit étendre la source elle-même d'abord, en chantier à part.
15. Une correction portée sur la copie installée d'un profil (`~/.hermes/profiles/<nom>/`) seule est perdue au prochain `hermes profile update` : reverser la même correction dans le fichier source versionné sous `docs/assets/hermes-agent/` dans la même passe, et grep la source pour le défaut avant de conclure — la copie et la source divergent silencieusement, chacune se croit corrigée (miroir du piège 12, direction inverse : c'est le profil installé qui perd à la mise à jour). Le chantier ne se clôt pas au commit de la source : rafraîchir le profil installé et clore par le contrôle de dérive (`controler-derive-profil.py <profil>`, script du tools de la distribution du profil Narragora) — un « PROFIL FIDÈLE » fait foi, la discipline seule ne suffit pas.
16. Un lien relatif dans un fichier embarqué par inclusion (`--8<--`) se résout depuis la page d'embarquement, pas depuis le fichier source sous `docs/assets/` : un lien écrit avec le chemin interne de la distribution (`references/<fichier>`) casse au build s'il ne désigne rien depuis la page qui embarque. Écrire le lien relatif à la page d'embarquement (vers le `references/` d'une skill voisine : `../<skill>/references/<fichier>`), et laisser le build strict valider — il détecte le lien mort en « page does not exist », c'est lui qui fait foi avant commit, pas l'œil sur le fichier source.
17. Une même doctrine se sème souvent à des profondeurs différentes : la page du service, la page d'ouverture du profil, l'encadré doctrine de la logique système, le tutoriel, le tableau des dépôts de la forge, les skills sources sous `docs/assets/hermes-agent/`. Avant d'écrire, chercher la doctrine existante par `grep` sur les mots-clés du chantier (l'information vivant à un seul endroit ne s'applique pas à la prose : chaque page porte son propre écho, formule raccourcie et lien vers la source profonde) ; à l'écrit, éditer chaque page porteuse dans la même passe, sinon le site dit deux choses différentes selon la profondeur de lecture.
18. Un renommage de chemin recâble la prose et oublie l'arbre de dossier en bloc fence : la page garde alors, côte à côte, l'arbre périmé et le paragraphe déjà recâblé, qui se contredisent. Les blocs ` ```text ` portent des chemins comme la prose — les inclure dans le grep d'ancienne doctrine, pas seulement les phrases.
19. L'inclusion `--8<--` s'expand aussi à l'intérieur d'un bloc fence : une page d'embarquement qui montre la commande dans un bloc ` ```text ` reçoit le fichier entier expansé dedans, servi en code dans un `<pre>`. Le rendu casse quand le fichier embarqué porte lui-même des blocs ` ``` ` : le fence de la page se referme au premier d'entre eux et la suite se rend en prose au milieu du bloc — le build strict ne s'en plaint pas, seul le HTML servi le montre. Sonder le HTML servi après tout chantier sur une page d'embarquement : le corps embarqué est entier dans un seul `<pre>` ou entier rendu, jamais coupé au premier ` ``` ` du fichier ; deux pages jumelles au rendu différent révèlent la casse. Un arbitrage de rendu (fence montré ou inclusion rendue) se prend une fois pour toutes les pages, jamais par page. L'arbitrage retenu pour les blocs « Le skill réel » : le **verbatim du fichier réel dans un fence d'embarquement à 5 accents** — le rendu devient déterministe, insensible aux blocs internes du fichier embarqué (un fence interne ne peut casser qu'à 5+ accents, invraisemblable dans une skill de prose), sans collision de titres ni de TOC entre le fichier embarqué et sa page d'embarquement. Vérifier par programme : la première et la dernière ligne du fichier inclus se lisent dans l'unique `<pre>` de la page servie, pour chaque page d'embarquement. Un arbitrage technique délégué par le professionnel suit son critère quand il en donne un — la chose la plus « production » : fonctionnement et maintenance ; l'option retenue est la plus déterministe et la plus maintenable, jamais la plus rapide à écrire, et la raison du choix se consigne avec la règle.
20. Un test de cohérence du HTML servi se sonde sur une phrase unique au fichier embarqué (sa ligne `description:` du frontmatter), jamais sur sa première phrase de prose : la page d'embarquement reprend souvent la même phrase en introduction, et le test croit à une fuite de contenu là où c'est la prose de la page elle-même.

Le gestuel du balayage complet de cohérence (chemins périmés, doublons, doctrine divergente — les passes grep systématiques et leurs pièges propres) vit dans [references/balayage-coherence.md](references/balayage-coherence.md).

## Le rôle du professionnel

Décider des arbitrages éditoriaux, structure des sections, vocabulaire consacré, choix d'un terme sur un autre. L'agent exécute et vérifie. Les arbitrages de fond appartiennent au professionnel, et une correction qu'il formule devient la règle pour tout le site, pas seulement la page qui l'a provoquée.
