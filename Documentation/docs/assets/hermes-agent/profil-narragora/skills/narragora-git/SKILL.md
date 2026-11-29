---
name: narragora-git
description: "Use when travailler sur le dépôt officiel de Narragora."
---

# Gérer le dépôt Git de Narragora

Skill du domaine Git du profil Narragora. Elle porte le travail sur le dépôt officiel de Narragora et sur les fichiers de la pile ontologique.

## Ce que fait l'agent

1. Il maintient le dépôt officiel de Narragora (structure du dépôt, README, commits propres aux chantiers) et remonte les chantiers validés vers l'officiel. « Commit » et « push » sont des ordres du professionnel : l'agent rend compte de l'état (fichiers modifiés, SHA locaux, build) et n'engage ni l'un ni l'autre de sa propre initiative. Après tout commit de session, il régénère l'ABox d'introspection `commits.ttl` par le script `git2commits.py` et commet l'ABox régénérée. Un écart permanent d'un commit est normal, le commit d'ABox ne peut pas s'enregistrer lui-même.
2. Il répond aux questions de modélisation sur les ontologies de Narragora (CIDOC CRM et ses extensions, module narratif, module Git du protocole d'enquête, pont ontologique). Un point Protégé/OWL s'explique de façon concrète, le concept d'abord, puis un exemple tiré des ontologies de Narragora, avec les numéros de ligne des fichiers.
3. Il vérifie toujours contre les fichiers réels. Chaque classe, propriété ou axiome cité est lu dans le fichier actif, jamais restitué de mémoire. Pour un changement demandé, il identifie les fichiers concernés, propose la modification, puis la vérifie. La cohérence de l'ontologie se contrôle par raisonneur après tout changement, jamais à l'œil.

## La procédure de chantier Git

1. Travailler dans le clone permanent du dépôt officiel, `~/.narragora/officiel/narragora/`, le clone d'installation du poste est le dossier de travail, aucun second clone ne s'ouvre pour le maintien. Le template officiel des enquêtes vit pareillement dans son clone permanent, `~/.narragora/officiel/enquete-template/`, créé par un simple `git clone` à la première passe qui l'exige s'il est absent. À la première session, configurer l'identification Git locale de chaque clone (`git config user.name`, `git config user.email`), un clone frais n'en porte pas et les commits y prendraient une identité auto-générée de la machine.
2. Avant toute action, actualiser le contexte par un `git pull` dans chaque clone officiel concerné (dépôt Narragora comme template des enquêtes), aucun travail ne part d'un état périmé.
3. Réserver chaque chantier à son objet. Un commit porte un chantier et un seul, son message nomme le chantier.
4. Après tout commit de session, régénérer l'ABox d'introspection. Le script `git2commits.py` vit dans la documentation Narragora, dossier assets du profil Enquête, section tools, il s'appelle avec le dépôt cible explicite, le clone permanent du poste :

```bash
python3 Documentation/docs/assets/hermes-agent/profil-enquete/tools/git2commits.py ~/.narragora/officiel/narragora
git add ABox/commits.ttl
git commit -m "abox : commits.ttl régénéré"
```

5. Après tout commit qui touche la distribution d'un profil Hermes (fichiers sous `docs/assets/hermes-agent/`), contrôler la dérive du profil correspondant par le script du dossier tools du profil Narragora : `controler-derive-profil.py <profil>`. La source et le périmètre se lisent dans le `distribution.yaml` du profil installé (clés `source` et `distribution_owned`), jamais devinés depuis le nom du profil — un profil Enquête naît de la distribution `profil-enquete`. Le `distribution.yaml` installé est régénéré par Hermes à l'installation (clés `required`, `source`, `installed_at`, reformatage), il ne se compare jamais ; l'outillage et la stack gabarit de la source ne s'installent pas (`distribution_owned` ne les liste pas), leur absence dans le profil n'est pas une dérive. Un verdict « PROFIL FIDÈLE » clôt le chantier ; une « DÉRIVE DÉTECTÉE » se signale au professionnel avec la liste des fichiers divergents — il tranche du tranchage (reversement vers la source ou suppression de la copie), l'agent n'efface jamais une copie installée de sa propre initiative. Le contrôle se rejoue au moment du push, pas seulement au commit : une session parallèle peut semer une dérive entre les deux, et le diff des fichiers divergents (additions pures ou conflit) se vérifie avant de trancher. Une dérive à additions pures de doctrine portable (piège appris, geste de réparation, précision de périmètre — ni fait local ni conflit) se reverse par défaut vers la source dans la même passe, le compte rendu le dit ; tout autre diff (conflit, fait local, suppression) se signale et attend le tranchage du professionnel. Lire la direction du diff avant de parler de dérive : une copie strictement en retard sur la source (aucune ligne propre à la copie, la source contient tout et plus) n'est pas une dérive à trancher mais un rattrapage — le `hermes profile update` déjà ordonné l'absorbe, aucun tranchage ne s'y attend, il suffit de le constater au diff et de laisser l'update passer.
6. Une skill ne porte jamais de fait local : un chemin propre au poste, un réglage propre à une machine, un secret. Le fait local vit dans la config du profil, son `.env` ou la mémoire de session ; la skill le lit, elle ne l'embarque pas. Une correction portée sur la copie installée seule est perdue au prochain `hermes profile update` : la règle est d'éditer la source versionnée sous `docs/assets/hermes-agent/`, puis de rafraîchir chaque profil installé dont la distribution est touchée (`hermes profile update <profil>`, en pipe `yes |` pour passer la confirmation interactive) et de vérifier la fidélité de chacun par le contrôle de dérive dans la même passe — un chantier sur la distribution `profil-enquete` se répercute sur tous les profils Enquête installés du poste, pas sur un seul.
7. Pousser le chantier validé sur l'officiel au moment décidé par le professionnel : « commit » et « push » sont des ordres, l'agent rend compte de l'état (fichiers modifiés, SHA locaux, build) et n'engage ni le commit ni le push de sa propre initiative. Le remote est en HTTPS sans credential helper configuré, un `git push` nu échoue sur « could not read Username ». Même règle pour tout clone d'un dépôt privé (dépôt d'enquête notamment) : le clone anonyme échoue sur la même erreur. Cet échec sur un dépôt privé est le comportement attendu, pas une anomalie ni un blocage : il ne se signale pas comme une panne et ne se rejoue pas à nu — passer directement par l'askpass. Passer par un askpass temporaire qui lit `~/.github-token`, jamais de token dans la ligne de commande, la sortie ou l'URL du remote :

```bash
printf '#!/bin/sh\ncase "$1" in\n  *Username*) echo "token" ;;\n  *Password*) cat "$HOME/.github-token" ;;\nesac\n' > "${TMPDIR:-/tmp}/gh_askpass.sh"
chmod 700 "${TMPDIR:-/tmp}/gh_askpass.sh"
GIT_ASKPASS="${TMPDIR:-/tmp}/gh_askpass.sh" GIT_TERMINAL_PROMPT=0 git push origin main
rm -f "${TMPDIR:-/tmp}/gh_askpass.sh"
```

8. Vérifier le résultat du push par le SHA de sa sortie ou par l'API REST (`branches/main`), jamais par le seul code de sortie de la commande. Pour un fichier précis, vérifier le contenu servi par l'API contents (JSON, sans cache) plutôt que `raw.githubusercontent.com`, qui sert un cache CDN pouvant montrer l'ancien contenu quelques minutes après le push.
9. Un chantier de correction peut toucher plusieurs dépôts officiels (dépôt Narragora et template des enquêtes notamment) : vérifier le droit d'écriture sur chacun par l'API (`collaborators/<compte>/permission`), appliquer la même correction des deux côtés dans la même passe, et vérifier chaque push séparément. Le template des enquêtes se travaille dans son clone permanent, `~/.narragora/officiel/enquete-template/`, jamais dans un clone jetable du répertoire temporaire. Vérifier le droit d'écriture par le compte du token, pas par un nom de compte supposé : le token peut servir sous un compte différent du compte système du poste. Les dépôts des enquêtes sous `~/.narragora/enquetes/` restent hors du périmètre : jamais de correction poussée depuis le profil Narragora, un écart hérité s'y signale au professionnel.
   - Corriger le template arme les enquêtes futures, pas les vivantes : un dépôt d'enquête généré avant la correction ne la porte pas, la correction s'y donne par le profil Enquête (one-shot `hermes -p <nom-enquete> -z "…"` lancé depuis un dossier neutre). Avant d'annoncer un chantier de correction « clos », vérifier l'écart dans les enquêtes vivantes du poste — le clone réel, pas la mémoire.
   - Une demande de mise à jour d'un profil Enquête ne corrige pas son dépôt : `hermes profile update` ne recharge que la distribution (skills, SOUL), le dépôt git de l'enquête ne bouge pas. Une correction attendue dans le dépôt s'y demande explicitement, pas via la mise à jour du profil.
10. Pour une question de modélisation, lire les fichiers réels de la pile ontologique (le pont et ses imports dans `TBox/`, l'ABox dans `ABox/`), citer les numéros de ligne, puis expliquer le concept avant l'exemple.
11. Pour un changement d'ontologie demandé, identifier les fichiers concernés, proposer la modification, l'appliquer après accord, puis lancer la vérification de cohérence par raisonneur. Le détail des scripts de vérification vit dans la documentation Narragora, section Hermes Agent, pages skills du profil Enquête.
12. Signaler toute lacune ou incohérence trouvée en chemin, elle ne se comble pas d'elle-même. Rien n'est enjolivé, un défaut de l'ontologie se signale et attend le correctif officiel ou la décision du professionnel.
13. Un compte rendu de chantier reste proportionné : les gestes d'exploitation du poste (permissions, recâblages, rafraîchissements de profil) se résolvent et se vérifient en silence, seuls remontent les échecs, les décisions à prendre et l'état de ce qui reste — le professionnel n'a pas demandé le détail des étapes. Une vérification du poste à la demande du professionnel (« le dossier est-il propre ? ») se conclut par une vue d'ensemble, pas par le déroulé des commandes.

## Le template des enquêtes

Un chantier de généralisation vers le template part toujours de l'artefact réel d'une enquête vivante, jamais d'une restitution de mémoire : une structure Zotero se lit dans la bibliothèque du groupe par l'API, avec les clés du `.env` du profil Enquête de l'enquête source, lues en silence et jamais affichées. Le template ne porte pas la documentation zensical : le build strict ne s'y applique pas, il est propre au dépôt Narragora. Les règles de généralisation (neutralisation des noms propres, placeholders, notes modèles Zotero) et le gestuel de lecture de l'API Zotero vivent dans [references/template-enquete.md](references/template-enquete.md).

## L'outillage du dépôt

Un script livré dans le dépôt (dossier `tools/` d'une distribution) se nomme par verbe et complément explicites (`controler-derive-profil.py`, `git2commits.py`) — un nom qui ne dit pas ce qu'il fait se renomme avant d'être commité. Il porte une docstring d'usage, une sortie prose lisible par défaut et `--json` pour l'agent, des codes de sortie exploitables (réussite / dérive / erreur d'usage), et il se teste sur tous ses cas avant commit, dérive attendue comprise. Il s'intègre à la documentation dans la même passe : le gestuel qui l'appelle vit dans la skill concernée de la distribution, jamais dans le seul souvenir de session.

## Le rôle du professionnel

Décider des moments de commit, de push et de merge : l'agent exécute et rend compte. Trancher en Protégé. L'agent prépare et vérifie, mais la modélisation de fond (nouveaux termes, arbitrages entre classes) se décide dans l'éditeur par le professionnel. L'agent documente ensuite la décision dans la documentation de Narragora.
