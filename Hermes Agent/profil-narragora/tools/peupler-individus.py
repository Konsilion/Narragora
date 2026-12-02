#!/usr/bin/env python3
"""peupler-individus.py — peuplement additif de individus.ttl depuis une narration (Narragora).

RÔLE
----
À partir d'une narration (fichier markdown passé en argument), extraire les
individus et leurs relations selon le schéma STRICT du pont ontologique
Narragora, puis les écrire À LA SUITE de individus.ttl en MODE STRICTEMENT
ADDITIF : le fichier existant n'est jamais réécrit ni nettoyé, le bloc de la
vague est appendé à la fin (open(..., "a")), conformément à la doctrine du
squelette (« toute saisie est ADDITIVE : une branche ne retire rien d'ici »).
Après l'écriture, le script produit l'équivalence EXACTE du fichier
individus.ttl au format d'import Kumu (xlsx, feuilles Elements + Connections).

EXTRACTION
----------
Le LLM (API Mistral, endpoint https://api.mistral.ai/v1/chat/completions,
modèle « zai-glm-5-3 », effort de raisonnement « low », clé
MISTRAL_API_KEY ou HERMES_CUSTOM_API_MISTRAL_AI_API_KEY, chargée
depuis l'environnement, le .env du profil ou ~/.hermes/.env) extrait entités et relations de la
narration en STRUCTURED JSON (response_format json_object). Le LLM ne produit
JAMAIS de classes d'ontologie : il remplit des champs sémantiques slugs/labels
que le script mappe lui-même vers le vocabulaire autorisé — aucune classe git:
ne peut donc apparaître par construction, et une garde balaye le JSON brut
(motif « git: ») avant normalisation. Les types d'inscription sont validés
contre la liste exacte du thésaurus (thsna:), les rôles contre thnar:.

VOCABULAIRE ÉMIS (classes : crm:E21_Person / crm:E74_Group (typage fin des
acteurs par le champ LLM « nature », cf. NATURES_ACTEUR ; E39_Actor pour les
vagues antérieures au typage fin et les natures inconnues), crm:E39_Actor,
crm:E53_Place, crm:E52_Time-Span,
crm:E4_Period, crm:E73_Information_Object, crm:E42_Identifier,
crmdig:D1_Digital_Object, NOnt : Event≡E5, Narrative, ActorWithRole, Role,
Proposition, TextFragment ; propriétés : crm:P3_has_note, P4_has_time-span,
P2_has_type, P7_took_place_at, P10_falls_within, P82a_begin_of_the_begin,
P82b_end_of_the_end, P129_is_about, P48_has_preferred_identifier,
P190_has_symbolic_content, P106i_forms_part_of ; NOnt : partOfNarrative,
hadParticipant, hasSubject, hasRole, hasDescription, hasEntity,
isPresentedBefore, isAboutLAU, hasText, hasSource, hasLocator, hasFragment,
propSubject, propPredicate, propObject).
ATTENTION : le module NOnt local (https://dlnarratives.eu/ontology#) utilise le
préfixe VIDE « : » — le bloc appendé déclare donc, si elle manque,
« @prefix : <https://dlnarratives.eu/ontology#> . » et écrit :Event, :Narrative…
Le préfixe nar: reste réservé aux individus (abox#). AUCUNE classe git:.

CONVENTION DE VAGUE (LA convention, vérifiable par verifier-individus.py)
-----------------------------------------------------------------------
Chaque exécution porte un ID de vague (--vague, ex. « vague 1 ») :
  1. un individu crm:E4_Period nar:vague<N> (N = alphanumériques de l'ID) est
     créé une seule fois, avec rdfs:label @fr ;
  2. chaque NOUVEL individu porte l'annotation maison
     nar:deVague "<ID de vague>"^^xsd:string  (ex. nar:deVague "vague 1") ;
     un individu RÉUTILISÉ d'une vague antérieure (rapprochement inter-vagues,
     cf. section RAPPROCHEMENT INTER-VAGUES ci-dessous) n'est PAS redéclaré :
     pas de second rdf:type, pas de second rdfs:label, pas de seconde
     nar:deVague (blocs de vagues propres, la traçabilité de la nouvelle
     vague vit dans les nœuds nouveaux qui référencent l'individu réutilisé) ;
  3. en sus, sémantiquement légale, chaque événement/période (E5 ⊑ E4) porte
     crm:P10_falls_within nar:vague<N>.
verifier-individus.py peut donc vérifier que tout individu NOUVELLEMENT ajouté
par la vague porte nar:deVague = l'ID exact ; un individu réutilisé garde
l'ID de sa vague d'origine et c'est LÉGAL (aucune seconde annotation). La
propriété nar:deVague (owl:AnnotationProperty)
est déclarée une seule fois (dans le premier bloc qui l'utilise, seulement si
elle n'existe pas déjà dans le fichier — append pur).

FUSION INTRA-EXTRACTION (P1, avant la résolution des IRI)
---------------------------------------------------------
Deux entités de la MÊME extraction partageant la clé slugify(label) sont un
seul et même individu : acteurs, lieux, inscriptions, événements fusionnent.
  - Acteurs : la nature personne/organisation est votée à la majorité sur les
    entrées fusionnées ; à égalité, AVERTISSEMENT et la nature de la première
    entrée l'emporte. Notes dédupliquées (comparaison exacte après strip)
    puis concaténées en une seule note. Participants des événements fusionnés
    dédupliqués par couple (acteur, rôle) ; sujets par union.
  - Inscriptions : la clé de fusion est la clé Zotero en priorité (quand le
    raccord --fragments a apparié), sinon le titre normalisé avec l'année
    finale retirée (normaliser_titre + ANNEE_FINALE_RE).
  - Chaque fusion est listée au bilan (une ligne par fusion : labels concernés).

RAPPROCHEMENT INTER-VAGUES, RÉUTILISATION D'IRI (P7, après la fusion P1,
AVANT l'allocation des IRI)
---------------------------------------------------------
Le ttl existant est re-parsé (rdflib, publicID = espace nar:) et la
correspondance slugify(rdfs:label) → IRI est chargée pour chaque individu
nar: existant (un individu à labels multiples mappe toutes ses clés —
rapprochement balayé, pas regex de lignes de label). Un extrait dont la clé
correspond à un individu existant RÉUTILISE son IRI : aucune nouvelle
allocation pour lui. Portée : acteurs, lieux, inscriptions. Les ÉVÉNEMENTS
ne réutilisent JAMAIS un IRI inter-vagues (un événement est propre à sa
vague, convention deVague et falls_within) : un événement homonyme d'une
vague antérieure est un NOUVEL individu ; en cas de collision d'IRI le
suffixe -2 s'applique, avec AVERTISSEMENT.
Garde de compatibilité de nature : la réutilisation ne vaut que si les
rdf:type existants de l'individu sont compatibles avec la catégorie de
l'extrait (acteur ↔ E39/E21/E74 ; lieu ↔ E53 ; inscription ↔ E73/D1). Une
correspondance de label inter-catégories N'EST PAS une réutilisation :
AVERTISSEMENT et allocation normale.
Règles tranchées sur un individu réutilisé :
  - il n'est PAS redéclaré (aucun rdf:type, aucun rdfs:label) et ne reçoit
    PAS de seconde nar:deVague (blocs de vagues propres, la traçabilité de
    la nouvelle vague vit dans les nœuds nouveaux qui le référencent) ;
  - une nature divergente (personne contre organisation) produit un
    AVERTISSEMENT, jamais un second rdf:type ;
  - si l'extrait porte une note absente de l'individu (P3_has_note ou
    rdfs:comment, comparaison exacte), elle est APPENDÉE en rdfs:comment
    supplémentaire : le bilan consigne une réutilisation enrichie ; une note
    déjà présente à l'identique est ignorée silencieusement. L'append reste
    strictement additif : aucun triplet existant retiré ou modifié.
Le bilan final liste les réutilisations (nombre + labels). EspaceSlugs
devient le DERNIER recours : l'ordre est fusion P1, rapprochement P7,
allocation ; le suffixe -2 ne tire plus que sur les collisions résiduelles
vraies (événements homonymes, gardes de compatibilité), chacune avec
AVERTISSEMENT.

DÉDUP DES PROPOSITIONS (P2, après la résolution des IRI)
---------------------------------------------------------
Deux propositions de l'extraction courante portant le même triplet
(IRI sujet, prédicat, IRI objet) fusionnent en UNE proposition : tous les
fragment_key des doublons deviennent autant de :hasFragment sur la
proposition unique ; notes fusionnées comme en P1. Une proposition sujet =
objet est ÉCARTÉE (avertissement). Portée P2 : intra-extraction seulement,
aucun rapprochement des propositions contre l'ABox existante.

SUSPECTS DE QUASI-DOUBLONS (P3, après la fusion P1, AVANT l'allocation)
---------------------------------------------------------
Complément informationnel du rapprochement P7, pour les cas que slugify ne
rattrape pas : les labels de l'extraction (acteurs, lieux, inscriptions —
JAMAIS les événements) sont balayés contre les labels des individus déjà
présents dans l'ABox avec difflib.SequenceMatcher. Tout couple
(label extrait, label existant) au ratio ≥ 0,90 mais de clé slugify
DIFFÉRENTE (même clé = déjà le rapprochement P7, pas un suspect) ET de
catégorie compatible (mêmes gardes que P7 : acteur/lieu/inscription)
produit un AVERTISSEMENT lisible : « Suspect de quasi-doublon :
« label extrait » ≈ « label existant » (ratio 0,91) — à vérifier dans
Kumu ». AVERTISSEMENT d'information UNIQUEMENT, jamais de fusion
automatique : l'extrait reçoit une allocation normale par EspaceSlugs.

CACHE DU JSON BRUT DU LLM (P4)
---------------------------------------------------------
Après un appel LLM réussi, le contenu brut (la chaîne renvoyée par
appeler_llm AVANT extraire_json) est sauvegardé à côté du ttl, même
répertoire : « <nom-du-ttl>.vague<N>.llm.json » où N = alphanumériques de
l'ID de vague (le mot « vague » de l'ID ne se double pas : --ttl
mon-abox.ttl et l'ID « vague 2 » → mon-abox.ttl.vague2.llm.json). Le
cache s'écrit AVANT toute écriture du
ttl : une extraction qui échoue à la validation laisse le cache en place,
le re-run repart du même contenu sans repayer l'appel.
Au démarrage, si le fichier existe, son contenu est réutilisé TEL QUEL
(aucun appel réseau, aucune lecture de clé) et un message le dit ;
l'option --force-llm ignore le cache et rappelle le LLM. Un contenu en
cache qui ne passe pas extraire_json ou la garde anti-git: (contenu tronqué
ou corrompu) est supprimé (purge) et le LLM est rappelé — le cache ne
bloque jamais l'exécution. Branche IDEMPOTENT (vague déjà enregistrée) :
le cache n'est ni lu ni écrit, comportement inchangé. En mode sections
(P5), le cache porte la CONCATÉNATION des JSON bruts de toutes les
sections (cf. ci-dessous).

EXTRACTION PAR SECTIONS (P5, automatique au-delà de SEUIL_SECTIONS, --sections force)
----------------------------------------------------------------------------
La narration décodée (chips remplacées) est découpée sur ses titres
markdown (lignes commençant par #) : chaque section = le texte sous un
titre, LE TITRE INCLUS comme contexte de la section ; le texte éventuel
AVANT le premier titre forme une section d'ouverture sans titre. Si la
narration dépasse SEUIL_SECTIONS (12000 caractères de narration décodée),
l'extraction se fait section par section — une passe LLM par section, le
message utilisateur préfixé « Section « <titre> » de la narration : »
(section d'ouverture sans titre : simple mention d'ouverture) ; sinon,
comportement inchangé : une seule passe sur la narration entière.
L'option --sections FORCE le découpage quel que soit le seuil. Sans
--fragments, l'avertissement « raccord Zotero absent » reste GLOBAL, une
seule fois (jamais répété par section).
Les résultats des sections sont ASSEMBLÉS : les listes (acteurs, lieux,
inscriptions, événements, propositions) sont concaténées, puis le tout
passe par la MÊME fusion P1 (clé slugify) — c'est elle qui dédoublonne
les entités citées par plusieurs sections ; la fusion P1 s'exécute donc
APRÈS l'assemblage (le champ narrative de la première section l'emporte).
Cache P4 en mode sections : le cache porte la CONCATÉNATION des JSON
bruts de toutes les sections, dans l'ordre, séparés par un saut de ligne
(format simple, documenté) ; en lecture, le contenu du cache est
re-découpé sur le même séparateur (un objet JSON par section) et les
sections sont assemblées une à une SANS rappeler le LLM ; un cache
inadapté au découpage courant (nombre d'objets différent du nombre de
sections) est purgé et le LLM rappelé. Le bilan imprime le nombre de
sections et le nombre d'appels LLM.

GLEANING (P6, --gleaning)
-------------------------
Après l'extraction principale EN PASSE UNIQUE (jamais en mode sections) :
une SECONDE relance « qu'as-tu manqué » est envoyée — system : « Voici une
extraction déjà faite. Liste UNIQUEMENT les entités et propositions
manquantes, au même format JSON » ; user : le JSON déjà extrait + le texte
de la narration. La réponse passe par extraire_json/normaliser puis est
CONCATÉNÉE au résultat principal AVANT la fusion P1 (les doublons entre
passe principale et gleaning sont dédoublonnés par la fusion). Si le mode
sections est actif (automatique ou forcé), --gleaning est IGNORÉ avec un
AVERTISSEMENT clair : une relance par section serait trop cher — décision
tranchée par le professionnel. La réponse gleaning n'est PAS cachée (le
cache P4 reste le JSON brut de l'extraction principale) : elle se
repaye à chaque --gleaning.

RACCORD ZOTERO (--fragments, optionnel)
--------------------------------------
--fragments reçoit le JSON imprimé par creer-fragments.py --json (objet
« bilan » + « faits ») : c'est le REGISTRE des fragments Zotero de la vague
(faits de statut « cree » ou « deja_ancre »). Sans --fragments, comportement
inchangé et avertissement « raccord Zotero absent ».
  - Décodage des chips : dans le markdown de narration, tout span HTML
    <span class="citation" data-citation="..."> (payload
    encodeURIComponent(JSON), citationItems[0].uris[0], dernier segment
    après /items/) est remplacé EN MÉMOIRE par le marqueur [[FRAGMENT:CLE]]
    avant l'appel LLM — le fichier narration n'est jamais modifié. Une chip
    pointant hors registre produit un avertissement ; une clé du registre
    jamais citée produit un avertissement informationnel.
  - Chaque proposition porte « fragment_key » : la clé du marqueur qui la
    source (doctrine : sans fragment, pas de proposition sourcée). Une
    proposition sans fragment_key ou de clé hors registre est REJETÉE avec
    avertissement explicite.
  - Miroir complet : toute inscription et tout fragment du registre vivent
    dans l'ABox. Les inscriptions LLM sont rapprochées du registre par titre
    (normalisation : minuscules, accents aplatis, ponctuation et espaces
    réduits, année finale « (AAAA) » du label LLM retirée pour comparer) ;
    une inscription appariée porte sa clé Zotero ; une inscription du
    registre non appariée est ÉMISE comme individu à part (E73, label
    inscription_titre, P2_has_type thsna:TYPE si présent, rdfs:comment
    « inscription citée par les fragments Zotero de la vague »).
    Le rapprochement par titre ne tient que si le LLM reprend les titres
    exacts : quand un registre est passé, appeler_llm injecte en tête du
    message utilisateur la table « [[FRAGMENT:CLE]] -> titre exact » et le
    PROMPT_SYSTEME ordonne de reprendre ces titres exacts comme labels.
  - Émission : par fragment du registre, nar:frag-<clémin> a :TextFragment
    (label « fragment_titre — inscription_titre », P190 = citation exacte,
    P3_has_note « Localisation : … », P106i_forms_part_of vers l'inscription,
    P48_has_preferred_identifier vers nar:id-<clémin>) ; par item Zotero
    peuplé, un nœud crm:E42_Identifier nar:id-<clémin> (label « Clé Zotero
    <CLÉ> », P190 « uri http://zotero.org/groups/<GID>/items/<CLÉ> »),
    l'IRI passant par EspaceSlugs (idempotence contre le fichier existant).
    Les propositions portent :hasFragment vers nar:frag-<clémin> EN SUS de
    :hasSource (décision du professionnel : plus verbeux assumé). Le
    TextFragment « Narration source » (frag-vague, hasLocator file://,
    :hasText) reste TEL QUEL : c'est le texte de la narration elle-même,
    rôle distinct du fragment de citation.

Note de modélisation : le domaine déclaré de :hasFragment est
crm:E73_Information_Object et :Proposition n'est ancrée que sur :Entity —
l'assertion a pour effet d'inférer chaque proposition porteuse comme E73 au
niveau de l'individu (sans disjointness, aucune incohérence ; le commentaire
du module NOnt sur :Proposition, « citable par hasFragment », fait de cet
usage l'usage intendu ; même situation préexistante avec :hasSource, déjà
émis aujourd'hui sur les propositions).

IDEMPOTENCE (append pur, jamais de réécriture)
----------------------------------------------
Avant tout ajout, le script relit le fichier en TEXTE :
  - si l'en-tête « # =========== VAGUE <id> ( » est déjà présent, la vague est
    réputée enregistrée : RIEN n'est appendé (l'API n'est même pas appelée,
    le cache LLM de P4 n'y est ni lu ni écrit), l'export Kumu est simplement
    régénéré depuis le fichier ;
  - sinon, l'ordre de résolution est : fusion intra-extraction (P1), puis
    rapprochement inter-vagues avec réutilisation d'IRI (P7), et SEULEMENT
    en dernier recours allocation par EspaceSlugs — tout nouvel IRI entrant
    en collision avec un IRI existant (relu par balayage regex du fichier,
    sans le modifier) reçoit un suffixe -2, -3, … avec AVERTISSEMENT. Le
    suffixe ne tire plus que sur les collisions résiduelles vraies
    (événements homonymes inter-vagues, gardes de compatibilité de nature) :
    un acteur, lieu ou inscription déjà présent est réutilisé, jamais suffixé.
Une ré-exécution avec la même vague ne duplique donc rien.

EXPORT KUMU (équivalence EXACTE du ttl)
--------------------------------------
L'export n'est PAS dérivé des données en mémoire : le fichier individus.ttl
complet est re-parsé (rdflib), puis :
  - feuille « Elements » (colonnes Label, Type, Tags, Description, Source) :
    une ligne par individu nar: typé dans le fichier ; Label = rdfs:label @fr
    (obligatoire), Type = classe mappée (E21→Personne, E74→Organisation,
    E39→Personne (vagues antérieures), E4_Period→Période,
    E53→Lieu, E73/D1→Document, Narrative→Récit, Event→Événement,
    Proposition→Proposition, ActorWithRole→Participation, Role→Rôle,
    TextFragment→Fragment ; extension documentée : E52_Time-Span→Période ;
    exception d'ossature : la période de vague nar:vague<N> et les rôles
    réifiés nar:role-* s'exportent « Narragora », machinerie de l'enquête
    regroupée en un type unique à décocher dans le filtre Kumu — tout autre
    E4_Period ou :Role (période historique, rôle saisi à la main) garde
    son type plein),
    Tags = fragments locaux des crm:P2_has_type (ex. JournalArticle, séparés
    par des virgules), Description = rdfs:comment @fr, Source = valeur
    nar:deVague (l'ID de vague, ex. « vague 1 ») ;
  - feuille « Connections » (colonnes From, To, Direction, Label, Type,
    Description, Source) : une ligne par triplet objet (s, p, o) du fichier
    dont sujet ET objet sont tous deux des individus nar: typés dans le
    fichier — les littéraux (labels, notes, dates, deVague), les rdf:type
    (portés par la colonne Type), les références de thésaurus (thnar:/thsna:,
    portées par Tags) et les propriétés réifiées (propPredicate, qui pointe
    une propriété OWL, pas un individu) sont exclus ; From/To = labels des
    individus, Label = Type = nom court de p (ex. crm:P7_took_place_at),
    Direction = directed, Source = vague du sujet, SAUF pour les connexions
    issues de propositions (sujet ou objet du triplet = nœud :Proposition
    réifiée) : la Source est alors la vague du NŒUD PROPOSITION (les
    propositions sont des individus nar:prop-* qui portent leur nar:deVague)
    — avec le rapprochement inter-vagues, une proposition de la nouvelle
    vague peut avoir un sujet réutilisé de vague d'origine, et la Source de
    la connexion doit rester la vague qui émet la proposition. Les autres
    connexions (participations, événements) ont toujours un sujet NOUVEAU de
    la vague : comportement inchangé. Les éléments gardent leur vague
    d'origine en colonne Source (lue depuis leur deVague) : un individu
    réutilisé affiche sa vague d'origine, les nouvelles connexions portent
    la nouvelle vague. Sur des données sans réutilisation, le comportement
    est identique à l'ancien (sujet et proposition ont la même vague).

USAGE
-----
    python peupler-individus.py NARRATION.md --vague "vague 1" \
        [--ttl individus.ttl] [--kumu kumu-individus.xlsx] \
        [--fragments fragments.json] [--dry-run] [--force-llm] \
        [--sections] [--gleaning]

--fragments : sortie --json de creer-fragments.py (registre des fragments
Zotero de la vague) — active le raccord Zotero-ABox (fragments :TextFragment,
identifiants E42, hasFragment sur les propositions).
--sections : FORCER l'extraction par sections (P5) quel que soit le seuil
(défaut : automatique au-delà de SEUIL_SECTIONS = 12000 caractères).
--gleaning : relance « qu'as-tu manqué » après la passe unique (P6) —
ignorée en mode sections (avertissement).

Interpréteur cible : ~/miniconda3/envs/sna-docs/bin/python (rdflib + openpyxl).
Aucune écriture hors du fichier ttl (append) et du fichier xlsx demandés.
--json : bilan (extraction, fusions, réutilisations, append) en JSON au lieu
de la prose ; le déroulé (avertissements, appels LLM) reste en prose.
Exit codes : 0 succès ; 1 anomalie de données (narration vide, clé absente,
appel LLM impossible, JSON LLM invalide, rien d'exploitable, export Kumu non
équivalent) ; 2 usage fautif (argparse).
"""
import argparse
import calendar
import datetime
import difflib
import glob
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

import openpyxl
import rdflib

# --------------------------------------------------------------------------- #
# Constantes : endpoint, vocabulaire, thésaurus
# --------------------------------------------------------------------------- #
ENDPOINT = "https://api.mistral.ai/v1/chat/completions"
MODELE = "zai-glm-5-3"
EFFORT_RAISONNEMENT = "low"  # valeurs du modèle : low / high / max (docs.mistral.ai)
ENV_CLES = ("MISTRAL_API_KEY", "HERMES_CUSTOM_API_MISTRAL_AI_API_KEY")  # nom documenté d'abord, nom historique en repli
FICHIERS_ENV = sorted(glob.glob(os.path.expanduser("~/.hermes/profiles/*/.env"))) + [os.path.expanduser("~/.hermes/.env")]

NAR = "https://konsilion.github.io/narragora-ontologie/abox#"  # individus
NONT = "https://dlnarratives.eu/ontology#"                     # module NOnt
CRM = "http://www.cidoc-crm.org/cidoc-crm/"
CRMDIG = "http://www.cidoc-crm.org/extensions/crmdig/"

PREFIXES_COURTS = {  # pour les noms courts Kumu
    CRM: "crm:", CRMDIG: "crmdig:", NONT: ":", NAR: "nar:",
    "http://www.w3.org/2000/01/rdf-schema#": "rdfs:",
    "http://www.w3.org/2002/07/owl#": "owl:",
    "http://www.w3.org/2001/XMLSchema#": "xsd:",
    "http://www.w3.org/1999/02/22-rdf-syntax-ns#": "rdf:",
}

# Types d'inscription — liste EXACTE du thésaurus (thesaurus-narragora.ttl,
# arbre 2 « type d'inscription », préfixe thsna:)
TYPES_INSCRIPTION = [
    "Artwork", "Attachment", "AudioRecording", "BlogPost", "Book",
    "BookSection", "ConferencePaper", "Dataset", "DictionaryEntry", "Document",
    "Email", "EncyclopediaArticle", "Film", "ForumPost", "Hearing",
    "InstantMessage", "Interview", "JournalArticle", "Letter",
    "MagazineArticle", "Manuscript", "Map", "NewspaperArticle", "Note",
    "Patent", "Podcast", "Preprint", "Presentation", "RadioBroadcast",
    "Report", "Software", "TVBroadcast", "Thesis", "VideoRecording", "Webpage",
    # types normatifs
    "Bill", "Case", "Standard", "Statute",
]
# Rôles narratifs — liste exacte du thésaurus (arbre 1, préfixe thnar:)
ROLES_NARRATIFS = ["Organisateur", "Scribe", "Expert"]
ROLE_DEFAUT = "Expert"

# Nature d'acteur (champ LLM « nature ») → classe CRM fine. E21 et E74 sont
# toutes deux sous-classes de E39_Actor (CIDOC-CRM v7.1.3, l. 737/1651) :
# les restrictions du pont vers E39 restent satisfaites par inférence.
NATURES_ACTEUR = {"personne": "E21_Person", "organisation": "E74_Group"}

# Prédicats autorisés pour les propositions réifiées (nar:propPredicate)
PREDICATS_PROPOSITION = {
    "crm:P129_is_about": CRM + "P129_is_about",
    "crm:P67_refers_to": CRM + "P67_refers_to",
    "crm:P12_occurred_in_the_presence_of": CRM + "P12_occurred_in_the_presence_of",
    "crm:P14_carried_out_by": CRM + "P14_carried_out_by",
    "crm:P7_took_place_at": CRM + "P7_took_place_at",
    "crm:P10_falls_within": CRM + "P10_falls_within",
    ":hasEntity": NONT + "hasEntity",
    ":causallyDependsOn": NONT + "causallyDependsOn",
    ":isPresentedBefore": NONT + "isPresentedBefore",
    ":partOfNarrative": NONT + "partOfNarrative",
}
PREDICAT_DEFAUT = "crm:P67_refers_to"

# Mapping classe → type Kumu (ordre = priorité si multi-typage)
KUMU_TYPES = [
    ("ActorWithRole", "Participation"),
    ("TextFragment", "Fragment"),
    ("Role", "Rôle"),
    ("Proposition", "Proposition"),
    ("Narrative", "Récit"),
    ("Event", "Événement"),
    ("E21_Person", "Personne"),
    ("E74_Group", "Organisation"),
    ("E39_Actor", "Personne"),  # hérité des vagues antérieures au typage fin
    ("E53_Place", "Lieu"),
    ("E4_Period", "Période"),
    ("E52_Time-Span", "Période"),  # extension documentée du mapping imposé
    ("D1_Digital_Object", "Document"),
    ("E73_Information_Object", "Document"),
]

# Classes d'individus de l'ABox (liste blanche ; les déclarations de schéma
# comme nar:deVague a owl:AnnotationProperty n'en font pas partie)
CLASSES_INDIVIDUS = {
    CRM + c for c in (
        "E21_Person", "E74_Group", "E39_Actor", "E53_Place",
        "E52_Time-Span", "E4_Period", "E5_Event",
        "E73_Information_Object", "E89_Propositional_Object",
        "E13_Attribute_Assignment", "E55_Type")
} | {CRMDIG + "D1_Digital_Object"} | {
    NONT + c for c in (
        "Event", "Narrative", "Fabula", "Narration", "ActorWithRole", "Role",
        "Proposition", "MediaFragment", "TextFragment", "ImageFragment",
        "AudioFragment", "VideoFragment")}

PROMPT_SYSTEME = """Tu es un extracteur ontologique au service de Narragora (ontologie CIDOC-CRM + module narratif NOnt). Tu lis une narration en français et tu produis UNIQUEMENT un objet JSON valide (aucun texte hors JSON) décrivant individus et relations.

Schéma JSON STRICT à produire :
{
  "narrative": {
    "titre": "titre lisible du récit",
    "description": "1-2 phrases résumant la narration",
    "lieu_principal_slug": "slug du lieu principal, ou null"
  },
  "acteurs": [
    {"slug": "slug-lisible", "label": "Nom de l'acteur (personne ou organisation)",
     "nature": "personne OU organisation (personne physique OU collectif : collectivité, société, syndicat, association, instance, agence)",
     "note": "1 phrase descriptive"}
  ],
  "lieux": [
    {"slug": "slug-lisible", "label": "Nom du lieu", "note": "1 phrase descriptive"}
  ],
  "inscriptions": [
    {"slug": "slug-lisible", "label": "Titre du document (année)", "type": "TYPE_THSNA", "note": "1 phrase", "numerique": false,
     "sujets": ["slugs d'événements/acteurs/lieux dont ce document parle"]},
     RÈGLE : un dépôt Git (interne à Narragora ou externe) cité dans la narration
     est une inscription avec numerique=true (il reçoit crmdig:D1 en plus d'E73).
  ],
  "evenements": [
    {"slug": "slug-lisible", "label": "Intitulé de l'événement", "description": "1-2 phrases",
     "date_debut": "AAAA ou AAAA-MM ou AAAA-MM-JJ ou vide", "date_fin": "idem ou vide",
     "lieu_slug": "slug du lieu ou null",
     "participants": [{"acteur_slug": "slug", "role": "ROLE_THNAR"}],
     "entites": ["slugs d'inscriptions/acteurs/lieux impliqués dans l'événement"],
     "presente_avant": "slug de l'événement présenté APRÈS celui-ci dans le récit, ou null",
     "cause": "slug de l'événement qui a CAUSÉ celui-ci, ou null"}
  ],
  "propositions": [
    {"slug": "slug-lisible", "label": "Intitulé court de l'affirmation", "texte": "l'affirmation reformulée en 1 phrase, avec son porteur",
     "event_sujet": "slug de l'événement dont cette proposition rend compte",
     "predicat": "PREDICAT_AUTORISE", "objet_slug": "slug de l'entité objet",
     "source_slug": "slug de l'inscription qui la porte, ou null",
     "fragment_key": "CLÉ du marqueur [[FRAGMENT:CLÉ]] qui source l'affirmation (OBLIGATOIRE : sans fragment, pas de proposition sourcée)"}
  ]
}

Contraintes ABSOLUES :
- "type" d'inscription : une valeur EXACTE de cette liste : JournalArticle, MagazineArticle, Report, Book, BookSection, NewspaperArticle, Webpage, Interview, Thesis, Presentation, Map, Document, Email, Note, Preprint, ConferencePaper, Dataset, Software, BlogPost, Podcast, RadioBroadcast, TVBroadcast, Film, AudioRecording, VideoRecording, Manuscript, Letter, Patent, Hearing, Case, Bill, Standard, Statute, Artwork, Attachment, DictionaryEntry, EncyclopediaArticle, ForumPost, InstantMessage.
- "role" de participant : une valeur EXACTE de : Organisateur, Scribe, Expert.
- "nature" d'acteur : une valeur EXACTE de : personne, organisation. Toute personne physique (nom propre individuel) est « personne » ; tout collectif (collectivité, société, syndicat, association, instance, agence, bureau d'études, régie) est « organisation ».
- "predicat" de proposition : une valeur EXACTE de : crm:P129_is_about, crm:P67_refers_to, crm:P12_occurred_in_the_presence_of, crm:P14_carried_out_by, crm:P7_took_place_at, crm:P10_falls_within, :hasEntity, :causallyDependsOn, :isPresentedBefore, :partOfNarrative.
- "fragment_key" de proposition : la CLÉ (8 caractères alphanumériques) d'un marqueur [[FRAGMENT:CLÉ]] présent dans la narration. OBLIGATOIRE : toute affirmation sourcée par un marqueur [[FRAGMENT:CLE]] doit porter la clé de ce marqueur ; sans fragment, pas de proposition sourcée.
- Quand le message utilisateur commence par une « Table des fragments cités », les labels des inscriptions citées par ces fragments REPRENSENT LES TITRES EXACTS de la table, l'année de la narration pouvant suivre le titre entre parenthèses.
- Les slugs : minuscules, mots séparés par des tirets, stables et référencés : tout slug cité (lieu_slug, acteur_slug, entites, sujets, event_sujet, objet_slug, source_slug, presente_avant, cause) DOIT être défini dans acteurs, lieux, inscriptions ou evenements.
- N'utilise AUCUNE classe d'ontologie, AUCUN IRI : uniquement les champs ci-dessus.
- Extrais uniquement ce que la narration dit ; n'invente pas de dates. Une controverse = deux propositions distinctes (une par porteur).
"""

# --------------------------------------------------------------------------- #
# Utilitaires
# --------------------------------------------------------------------------- #
def ttl_escape(s):
    """Échappement TTL selon le style maison (commun/abox_git.py) + aplatissement."""
    s = (s or "").replace("\\", "\\\\").replace('"', '\\"')
    return re.sub(r"\s+", " ", s).strip()


def slugify(s):
    """Slug lisible : NFKD, sans accents, alphanumérique + tirets, minuscules."""
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()


def slug_vague(id_vague):
    """Slug de l'individu E4_Period : alphanumériques de l'ID (ex. 'vague 1' → 'vague1')."""
    s = re.sub(r"[^a-z0-9]+", "", (id_vague or "").lower())
    if not s:
        raise SystemExit("ERREUR : identifiant de vague vide.")
    return s


# Seuil de quasi-doublon P3 (difflib.SequenceMatcher, cf. docstring) : un
# couple (label extrait, label existant) au ratio ≥ SEUIL_QUASI mais de clé
# slugify différente est un SUSPECT — avertissement d'information, jamais
# une fusion automatique.
SEUIL_QUASI = 0.90

# Seuil de déclenchement automatique de l'extraction par sections (P5) :
# au-delà de SEUIL_SECTIONS caractères de narration décodée (après
# remplacement des chips), l'extraction se fait section par section ;
# en dessous (ou égale), une seule passe — comportement inchangé.
# --sections force le découpage quel que soit le seuil.
SEUIL_SECTIONS = 12000

# Séparateur du cache P4 en mode sections (P5) : les JSON bruts des
# sections sont concaténés dans l'ordre, séparés par un saut de ligne.
SEPARATEUR_SECTIONS = "\n"

# Prompt de la relance gleaning (P6) : system ; l'utilisateur porte le
# JSON déjà extrait + le texte de la narration (cf. appeler_gleaning).
PROMPT_GLEANING = ("Voici une extraction déjà faite. Liste UNIQUEMENT les "
                   "entités et propositions manquantes, au même format JSON.")


def chemin_cache_llm(chemin_ttl, id_vague):
    """Chemin du cache LLM (P4) : même répertoire que le ttl, nom
    « <nom-réel-du-ttl>.vague<N>.llm.json » où N = alphanumériques de l'ID
    de vague (même extraction que slug_vague, sans son préfixe « vague »
    quand l'ID commence par lui : « vague 2 » → N=2, « vague 2 » de
    l'exemple de la spec donne mon-abox.ttl.vague2.llm.json pour
    --ttl mon-abox.ttl ; un ID sans le mot « vague », ex. « passe 3 »,
    donne passe3 — les alphanumériques de l'ID, règle stable)."""
    n = slug_vague(id_vague)
    if n.startswith("vague"):
        n = n[len("vague"):]
    return f"{chemin_ttl}.vague{n}.llm.json"


def ecrire_cache_llm(chemin_ttl, id_vague, contenu):
    """Écrit le cache LLM (P4) : contenu brut renvoyé par appeler_llm AVANT
    extraire_json. Appelé dès la réponse arrivée (AVANT validation ET avant
    toute écriture du ttl) : un échec de validation laisse le cache en
    place, le re-run repart du même contenu sans rappeler le LLM."""
    chemin = chemin_cache_llm(chemin_ttl, id_vague)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(contenu)
    return chemin


def lire_cache_llm(chemin_ttl, id_vague):
    """Lit le cache LLM (P4) tel quel ; None s'il est absent. Une erreur de
    lecture (fichier corrompu, permissions) est UN AVERTISSEMENT, jamais un
    blocage : renvoie None, l'appel LLM reprend son cours normal."""
    chemin = chemin_cache_llm(chemin_ttl, id_vague)
    if not os.path.isfile(chemin):
        return None
    try:
        with open(chemin, encoding="utf-8") as f:
            contenu = f.read()
    except OSError as e:
        print(f"AVERTISSEMENT : cache LLM {chemin} illisible ({e}) — appel LLM.")
        return None
    if not (contenu or "").strip():
        print(f"AVERTISSEMENT : cache LLM {chemin} vide — appel LLM.")
        return None
    return contenu


def lire_cle_api():
    """Clé API : environnement d'abord, sinon les .env du poste (lecture seule)."""
    for env_cle in ENV_CLES:
        cle = os.environ.get(env_cle, "")
        if cle:
            return cle.strip()
    for env_cle in ENV_CLES:
        for fichier in FICHIERS_ENV:
            if os.path.isfile(fichier):
                with open(fichier, encoding="utf-8") as f:
                    for ligne in f:
                        m = re.match(rf"^\s*{env_cle}\s*=\s*(.+?)\s*$", ligne)
                        if m:
                            return m.group(1).strip().strip("'\"")
    raise SystemExit("ERREUR : clé API absente (MISTRAL_API_KEY ou HERMES_CUSTOM_API_MISTRAL_AI_API_KEY, ni environnement ni .env du poste).")


def parse_span(debut, fin):
    """(début, fin) ISO partielles → (P82a, P82b, label) ; (None, None, None) si vide."""
    debut, fin = (debut or "").strip(), (fin or "").strip()
    if not debut and not fin:
        return None, None, None
    if not fin:
        fin = debut
    if not debut:
        debut = fin

    def bornes(s):
        m = re.match(r"^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", s)
        if not m:
            return None, None
        a, m_, j = m.group(1), m.group(2), m.group(3)
        if j:
            debut_iso = f"{a}-{m_}-{j}T00:00:00"
            fin_iso = f"{a}-{m_}-{j}T23:59:59"
        elif m_:
            mm = int(m_)
            d = calendar.monthrange(int(a), mm)[1]
            debut_iso = f"{a}-{m_}-01T00:00:00"
            fin_iso = f"{a}-{m_}-{d:02d}T23:59:59"
        else:
            debut_iso = f"{a}-01-01T00:00:00"
            fin_iso = f"{a}-12-31T23:59:59"
        return debut_iso, fin_iso

    b1, _ = bornes(debut)
    _, b2 = bornes(fin)
    if b1 is None:
        return None, None, None
    label = debut if debut == fin else f"{debut} — {fin}"
    return b1, b2, label


class EspaceSlugs:
    """Dernier recours d'allocation : garantit l'unicité des IRI nar: contre
    le fichier existant (append pur). Avec la fusion P1 et le rapprochement
    P7, le suffixe -2 ne tire plus que sur les collisions résiduelles vraies
    (événements homonymes inter-vagues, gardes de compatibilité de nature) :
    chaque suffixe émis produit un AVERTISSEMENT."""

    def __init__(self, existants, id_vague, avertissements=None):
        self.utilises = set(existants)
        self.id_vague = id_vague
        self.avertissements = avertissements if avertissements is not None else []

    def unique(self, base):
        s = slugify(base)
        if not s:
            s = "individu"
        cand, i = s, 2
        while cand in self.utilises:
            cand = f"{s}-{i}"
            i += 1
        if cand != s:
            self.avertissements.append(
                f"Collision d'IRI résiduelle : « {s} » déjà pris, suffixe "
                f"« {cand} » alloué (collision vraie, cf. fusion P1 / "
                f"rapprochement P7).")
        self.utilises.add(cand)
        return cand


def iris_existants(texte_ttl):
    """IRI nar: déjà présents (balayage texte, AUCUNE écriture ni re-parse requis).

    Couvre les deux formes d'écriture d'une même IRI : la forme préfixée
    (nar:xxx) ET la forme pleine (<https://…/abox#xxx>), pour qu'un individu
    saisi à la main en IRI pleine soit bien dédupliqué.
    """
    nars = set(re.findall(r"\bnar:([A-Za-z0-9][A-Za-z0-9_-]*)", texte_ttl or ""))
    pleines = re.findall(r"<([^>]*#)([A-Za-z0-9][A-Za-z0-9_-]*)>",
                         texte_ttl or "")
    for base, local in pleines:
        if base == NAR:
            nars.add(local)
    return nars


# Compatibilités de nature pour le rapprochement inter-vagues (P7) : la
# réutilisation d'IRI ne vaut que si les rdf:type existants de l'individu
# sont compatibles avec la catégorie de l'extrait.
TYPES_COMPATIBLES = {
    "acteur": {CRM + c for c in ("E39_Actor", "E21_Person", "E74_Group")},
    "lieu": {CRM + "E53_Place"},
    "inscription": {CRM + "E73_Information_Object", CRMDIG + "D1_Digital_Object"},
}
NATURES_FINES = {CRM + "E21_Person": "personne", CRM + "E74_Group": "organisation"}


def charger_rapprochement(chemin_ou_texte):
    """Charge le rapprochement inter-vagues depuis l'ABox existant (P7).

    Parse le ttl existant avec rdflib (publicID = espace nar:) et renvoie
    (correspondances, notes) :
      - correspondances : dict slugify(rdfs:label) -> liste d'entrées
        {"iri": local, "types": set des rdf:type, "label": le label source}
        pour chaque individu nar: existant (un individu à labels multiples
        mappe toutes ses clés ; une même clé peut pointer plusieurs
        individus homonymes de catégories différentes — la garde de
        compatibilité départage ; le label source alimente le balayage
        difflib des suspects de quasi-doublons P3) — le rapprochement tient
        sur un vrai ABox, pas sur un regex de lignes) ;
      - notes : dict IRI local -> set des textes de notes existants
        (crm:P3_has_note et rdfs:comment), pour l'append enrichi des
        réutilisations. Accepte un chemin de fichier OU un texte ttl (le
        paramètre qui contient un saut de ligne est traité comme du texte).
    Renvoie ({}, {}) si le ttl est vide ou non parsable (premier run : rien
    à rapprocher, comportement inchangé).
    """
    if chemin_ou_texte is None:
        return {}, {}
    texte = chemin_ou_texte
    if "\n" not in str(chemin_ou_texte) and os.path.isfile(str(chemin_ou_texte)):
        with open(chemin_ou_texte, encoding="utf-8") as f:
            texte = f.read()
    if not (texte or "").strip():
        return {}, {}
    g = rdflib.Graph()
    try:
        g.parse(data=texte, format="turtle", publicID=NAR)
    except Exception as e:  # ABox existant non parsable : jamais bloquer
        print(f"AVERTISSEMENT : rapprochement inter-vagues impossible "
              f"(ttl existant non parsé : {e}).")
        return {}, {}

    correspondances, notes = {}, {}
    nar_sujets = {s for s, _, _ in g.triples((None, rdflib.RDF.type, None))
                  if isinstance(s, rdflib.URIRef) and str(s).startswith(NAR)}
    for s in nar_sujets:
        local = str(s)[len(NAR):]
        types = {str(o) for o in g.objects(s, rdflib.RDF.type)}
        for lab in g.objects(s, rdflib.RDFS.label):
            cle = slugify(str(lab))
            if cle:
                correspondances.setdefault(cle, []).append(
                    {"iri": local, "types": types, "label": str(lab)})
        texts = {str(o).strip() for o in g.objects(
            s, rdflib.URIRef(CRM + "P3_has_note"))}
        texts |= {str(o).strip() for o in g.objects(s, rdflib.RDFS.comment)}
        notes[local] = texts
    return correspondances, notes


def suspects_quasi_doublons(donnees, correspondances, av):
    """Suspects de quasi-doublons (P3) : balayage difflib des labels.

    Après la fusion intra-extraction P1 et AVANT l'allocation : chaque
    label d'acteur/lieu/inscription de l'extraction (JAMAIS les
    événements, hors rapprochement) est comparé aux labels des individus
    nar: existants par difflib.SequenceMatcher. Un couple au ratio ≥
    SEUIL_QUASI mais de clé slugify DIFFÉRENTE (même clé = rapprochement
    P7, pas un suspect) ET de catégorie compatible (mêmes gardes que P7)
    produit un AVERTISSEMENT d'information : jamais de fusion automatique,
    l'extrait reçoit une allocation normale par EspaceSlugs. Renvoie le
    nombre de suspects émis.
    """
    if not correspondances:
        return 0
    # étiquettes existantes par catégorie compatible : une même clé peut
    # porter plusieurs individus homonymes (lieu + acteur), le suspect ne
    # vaut que si AU MOINS un individu de la clé est de catégorie
    # compatible avec l'extrait.
    par_categorie = {"acteur": [], "lieu": [], "inscription": []}
    for cle, entrees in correspondances.items():
        for e in entrees:
            for cat, types_ok in TYPES_COMPATIBLES.items():
                if e["types"] & types_ok:
                    par_categorie[cat].append((cle, e["label"]))
    vus = set()  # (label extrait, label existant) : un avertissement par couple
    for categorie, items in (("acteur", donnees["acteurs"]),
                             ("lieu", donnees["lieux"]),
                             ("inscription", donnees["inscriptions"])):
        for entree in items:
            label = entree["label"]
            cle_ext = slugify(label)
            if not cle_ext or cle_ext in correspondances:
                continue  # même clé : rapprochement P7, pas un suspect
            for cle_exi, label_exi in par_categorie[categorie]:
                if cle_exi == cle_ext:
                    continue
                ratio = difflib.SequenceMatcher(None, label, label_exi).ratio()
                if ratio < SEUIL_QUASI:
                    continue
                couple = (label, label_exi)
                if couple in vus:
                    continue
                vus.add(couple)
                av.append(
                    f"Suspect de quasi-doublon : « {label} » ≈ "
                    f"« {label_exi} » (ratio {ratio:.2f}) — à vérifier "
                    f"dans Kumu.")
    return len(vus)


# --------------------------------------------------------------------------- #
# Raccord Zotero (--fragments) : registre, chips, rapprochement par titre
# --------------------------------------------------------------------------- #
RE_CHIP_CITATION = re.compile(
    r"<span\b[^>]*\bcitation\b[^>]*\bdata-citation\b[^>]*>|"
    r"<span\b[^>]*\bdata-citation\b[^>]*\bcitation\b[^>]*>", re.I)
URI_ITEM_ZOTERO = re.compile(r"/items/([A-Za-z0-9]+)")
ANNEE_FINALE_RE = re.compile(r"\s*\((?:[^\d)]*\d{4}[^\d)]*)\)\s*$")


def charger_registre(chemin):
    """Charge le registre des fragments Zotero (sortie --json de
    creer-fragments.py) : dict clé fragment -> fait, ordre des faits conservé.
    Seuls les faits de statut « cree » ou « deja_ancre » (avec fragment_key)
    composent le registre.
    """
    with open(chemin, encoding="utf-8") as f:
        contenu = json.load(f)
    if isinstance(contenu, dict) and "faits" in contenu:
        contenu = contenu["faits"]
    if not isinstance(contenu, list):
        raise SystemExit("ERREUR : le fichier --fragments n'est pas le JSON "
                         "attendu (objet « bilan »+« faits » ou liste).")
    registre, ordonne = {}, []
    for fait in contenu:
        if not isinstance(fait, dict) or fait.get("statut") not in ("cree", "deja_ancre"):
            continue
        cle = (fait.get("fragment_key") or "").strip()
        if not cle:
            continue
        if cle in registre:
            continue
        registre[cle] = fait
        ordonne.append(cle)
    return registre, ordonne


def cle_depuis_data_citation(payload):
    """Clé Zotero du payload encodeURIComponent(JSON) d'une chip de citation.

    citationItems -> premier élément -> uris -> premier élément -> dernier
    segment après /items/. Renvoie None si le payload est illisible.
    """
    try:
        data = json.loads(payload)
        uri = data["citationItems"][0]["uris"][0]
        m = URI_ITEM_ZOTERO.search(uri)
        return m.group(1) if m else None
    except (ValueError, KeyError, IndexError, TypeError):
        return None


def decoder_chips(narration, registre, av):
    """Remplace EN MÉMOIRE chaque chip de citation par [[FRAGMENT:CLE]].

    Le fichier narration n'est jamais modifié. Une chip hors registre produit
    un avertissement (la chip est quand même remplacée par un marqueur : le
    LLM ne voit jamais de HTML cru) ; un marqueur [[FRAGMENT:X]] déjà présent
    dans le texte est décodé pareillement.
    Renvoie (narration_avec_marqueurs, cles_vues:set).
    """
    cles_vues = set()
    remplacements = []  # (debut, fin, texte)

    for m in RE_CHIP_CITATION.finditer(narration):
        balise = m.group(0)
        m_data = re.search(r'data-citation="([^"]*)"', balise)
        if not m_data:
            continue
        payload = m_data.group(1)
        payload = urllib.parse.unquote(payload)
        cle = cle_depuis_data_citation(payload)
        if cle:
            cles_vues.add(cle)
            if cle not in registre:
                av.append(f"chip pointant un fragment hors registre : {cle}")
        remplacements.append((m.start(), m.end(),
                              f"[[FRAGMENT:{cle}]]" if cle else "[[FRAGMENT:]]"))

    # marqueurs déjà présents dans le texte (chips décodées d'une passe amont)
    for m in re.finditer(r"\[\[FRAGMENT:([A-Za-z0-9]+)\]\]", narration):
        cle = m.group(1)
        cles_vues.add(cle)
        if cle not in registre:
            av.append(f"marqueur [[FRAGMENT:{cle}]] hors registre (chip pointant un fragment hors registre).")

    texte = narration
    for debut, fin, rem in sorted(remplacements, reverse=True):
        texte = texte[:debut] + rem + texte[fin:]

    if registre:
        jamais_citees = sorted(set(registre) - cles_vues)
        for cle in jamais_citees:
            av.append(f"fragment du registre jamais cité dans la narration : {cle}")
    return texte, cles_vues


def normaliser_titre(titre):
    """Normalisation de rapprochement : minuscules, accents aplatis,
    ponctuation et espaces réduits à un séparateur unique."""
    s = unicodedata.normalize("NFKD", titre or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return s.strip()


def titre_pour_rapprochement(label_llm):
    """Label LLM « Titre (année) » → « Titre » pour comparer aux
    inscription_titre du registre (l'année finale entre parenthèses est
    retirée du côté LLM uniquement)."""
    return ANNEE_FINALE_RE.sub("", label_llm or "").strip()


# --------------------------------------------------------------------------- #
# Appel LLM
# --------------------------------------------------------------------------- #
def appeler_llm(narration, cle, registre=None, max_tentatives=3):
    """Appel chat/completions en mode json_object ; renvoie (json_str, durée, usage).

    Le modèle renvoie message.content soit en chaîne, soit en liste de blocs
    (thinking/text) : seuls les blocs texte sont concaténés. Si la réponse est
    tronquée (finish_reason=length), la tentative compte comme échouée.

    Avec un registre (--fragments), le message utilisateur porte en tête la
    table des fragments cités (clé → titre exact de l'inscription) : le LLM
    doit reprendre ces titres exacts dans ses labels d'inscription, le
    rapprochement par titre en dépend.
    """
    if registre:
        lignes_registre = "\n".join(
            f"  [[FRAGMENT:{cle}]] -> {registre[cle]['inscription_titre']}"
            for cle in sorted(registre))
        narration = (
            "Table des fragments cités ci-dessous (clé du marqueur -> titre "
            "EXACT de l'inscription Zotero source). Reprends ces titres EXACTS "
            "comme labels des inscriptions correspondantes.\n"
            + lignes_registre + "\n\n---\n\n" + narration)
    payload = {
        "model": MODELE,
        "reasoning_effort": EFFORT_RAISONNEMENT,
        "messages": [
            {"role": "system", "content": PROMPT_SYSTEME},
            {"role": "user", "content": narration},
        ],
        "temperature": 0.2,
        "max_tokens": 32768,
        "response_format": {"type": "json_object"},
    }
    corps = json.dumps(payload).encode("utf-8")
    derniere = None
    for tentative in range(1, max_tentatives + 1):
        req = urllib.request.Request(
            ENDPOINT, data=corps, method="POST",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": f"Bearer {cle}",
            },
        )
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=240) as rep:
                data = json.loads(rep.read().decode("utf-8"))
            duree = time.time() - t0
            choix = data["choices"][0]
            if choix.get("finish_reason") == "length":
                derniere = "réponse tronquée (finish_reason=length)"
                raise RuntimeError(derniere)
            contenu = choix["message"].get("content")
            if isinstance(contenu, list):  # blocs thinking/text (modèles récents)
                contenu = "".join(
                    b.get("text", "") for b in contenu
                    if isinstance(b, dict) and b.get("type") == "text")
            if not isinstance(contenu, str) or not contenu.strip():
                raise RuntimeError("message.content vide ou inattendu")
            return contenu, duree, data.get("usage", {})
        except urllib.error.HTTPError as e:
            derniere = f"HTTP {e.code} : {e.read().decode('utf-8', 'replace')[:400]}"
        except (urllib.error.URLError, KeyError, IndexError, RuntimeError) as e:
            derniere = str(e) if str(e) else repr(e)
        if tentative < max_tentatives:
            time.sleep(3 * tentative)
    raise SystemExit(f"ERREUR : appel LLM impossible après {max_tentatives} tentatives ({derniere}).")


def extraire_json(contenu):
    """Extrait l'objet JSON du contenu (tolère les clôtures ```json …```)."""
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", contenu, re.S)
    brut = m.group(1) if m else contenu.strip()
    if not brut.startswith("{"):
        d = brut.find("{")
        f = brut.rfind("}")
        if d >= 0 and f > d:
            brut = brut[d:f + 1]
    return json.loads(brut), brut


# --------------------------------------------------------------------------- #
# Extraction par sections (P5) + gleaning (P6)
# --------------------------------------------------------------------------- #
RE_TITRE_MD = re.compile(r"^#{1,6}\s+.*", re.M)


def decouper_sections(narration):
    """Découpe la narration décodée sur ses titres markdown (P5).

    Chaque section = le texte sous un titre, LE TITRE INCLUS comme contexte
    (le LLM voit « Section « <titre> » de la narration : » + le texte de la
    section). Le texte éventuel AVANT le premier titre forme une section
    d'ouverture SANS titre (titre None). Renvoie une liste de
    (titre_ou_None, texte_de_la_section).
    """
    bornes = [(m.start(), m.group(0).strip()) for m in RE_TITRE_MD.finditer(narration)]
    if not bornes:
        return [(None, narration)]
    sections = []
    debut_texte = 0
    if bornes[0][0] > 0 and narration[:bornes[0][0]].strip():
        # texte avant le premier titre : section d'ouverture sans titre
        sections.append((None, narration[:bornes[0][0]]))
    for i, (pos, titre) in enumerate(bornes):
        fin = bornes[i + 1][0] if i + 1 < len(bornes) else len(narration)
        sections.append((titre, narration[pos:fin]))
    return sections


def message_section(titre, texte):
    """Message utilisateur d'une section (P5) : titre en contexte en tête."""
    if titre:
        return f"Section « {titre} » de la narration :\n\n{texte}"
    return ("Section d'ouverture (avant le premier titre) de la narration :\n\n"
            + texte)


def decouper_cache_sections(contenu):
    """Re-découpe le contenu du cache P4 en mode sections (P5) : un objet
    JSON par section, dans l'ordre (les JSON bruts des sections sont
    concaténés séparés par un saut de ligne). Renvoie la liste des objets
    ou None si le découpage échoue (contenu inadapté : mauvais nombre
    d'objets, JSON cassé, etc. — le LLM sera rappelé)."""
    objets = []
    reste = (contenu or "").strip()
    decoder = json.JSONDecoder()
    while reste:
        reste = reste.lstrip()
        if not reste:
            break
        try:
            obj, fin = decoder.raw_decode(reste)
        except ValueError:
            return None
        if not isinstance(obj, dict):
            return None
        objets.append(obj)
        reste = reste[fin:]
    return objets or None


def assembler_extractions(donnees_liste):
    """ASSEMBLAGE des résultats des sections (P5) : concatène les listes
    (acteurs, lieux, inscriptions, événements, propositions) ; le champ
    narrative de la PREMIÈRE extraction l'emporte. La fusion P1 est
    exécutée en aval sur l'assemblage (c'est elle qui dédoublonne les
    entités citées par plusieurs sections)."""
    if not donnees_liste:
        return None
    if len(donnees_liste) == 1:
        return donnees_liste[0]
    premiere = donnees_liste[0]
    assemblage = {**premiere}
    for cle in ("acteurs", "lieux", "inscriptions", "evenements", "propositions"):
        assemblage[cle] = list(premiere.get(cle) or [])
        for d in donnees_liste[1:]:
            assemblage[cle].extend(d.get(cle) or [])
    return assemblage


def appeler_gleaning(narration, cle, donnees_principales, av, max_tentatives=3):
    """Relance gleaning (P6) : « qu'as-tu manqué » après l'extraction
    principale en PASSE UNIQUE.

    system : PROMPT_GLEANING ; user : le JSON déjà extrait + le texte de la
    narration. La réponse passe par extraire_json/normaliser en amont
    (l'appelant), puis est CONCATÉNÉE au résultat principal AVANT la fusion
    P1. La réponse n'est PAS cachée (elle se repaye à chaque --gleaning).
    Renvoie (contenu_brut, durée, usage) comme appeler_llm.
    """
    json_extrait = json.dumps(donnees_principales, ensure_ascii=False, indent=2)
    payload = {
        "model": MODELE,
        "reasoning_effort": EFFORT_RAISONNEMENT,
        "messages": [
            {"role": "system", "content": PROMPT_GLEANING},
            {"role": "user", "content":
                "Extraction déjà faite :\n" + json_extrait
                + "\n\nNarration :\n" + narration},
        ],
        "temperature": 0.2,
        "max_tokens": 32768,
        "response_format": {"type": "json_object"},
    }
    corps = json.dumps(payload).encode("utf-8")
    derniere = None
    for tentative in range(1, max_tentatives + 1):
        req = urllib.request.Request(
            ENDPOINT, data=corps, method="POST",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": f"Bearer {cle}",
            },
        )
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=240) as rep:
                data = json.loads(rep.read().decode("utf-8"))
            duree = time.time() - t0
            choix = data["choices"][0]
            if choix.get("finish_reason") == "length":
                derniere = "réponse tronquée (finish_reason=length)"
                raise RuntimeError(derniere)
            contenu = choix["message"].get("content")
            if isinstance(contenu, list):  # blocs thinking/text
                contenu = "".join(
                    b.get("text", "") for b in contenu
                    if isinstance(b, dict) and b.get("type") == "text")
            if not isinstance(contenu, str) or not contenu.strip():
                raise RuntimeError("message.content vide ou inattendu")
            return contenu, duree, data.get("usage", {})
        except urllib.error.HTTPError as e:
            derniere = f"HTTP {e.code} : {e.read().decode('utf-8', 'replace')[:400]}"
        except (urllib.error.URLError, KeyError, IndexError, RuntimeError) as e:
            derniere = str(e) if str(e) else repr(e)
        if tentative < max_tentatives:
            time.sleep(3 * tentative)
    # le gleaning est un COMPLÉMENT : un échec n'arrête pas l'extraction
    av.append(f"Gleaning (P6) impossible après {max_tentatives} tentatives "
              f"({derniere}) — extraction principale conservée seule.")
    return None, None, {}


# --------------------------------------------------------------------------- #
# Normalisation / validation du JSON LLM
# --------------------------------------------------------------------------- #
def champ(d, *cles):
    for c in cles:
        v = d.get(c) if isinstance(d, dict) else None
        if isinstance(v, str) and v.strip():
            return v.strip()
        if isinstance(v, (int, float)):
            return v
    return ""


def normaliser(data, avertissements):
    """Valide et normalise : QUE du vocabulaire autorisé, aucune classe git."""
    if not isinstance(data, dict):
        raise SystemExit("ERREUR : JSON LLM inattendu (objet attendu).")

    acteurs, lieux, inscriptions, evenements, propositions = [], [], [], [], []
    # Acteurs (E39, typage fin E21/E74 par le champ « nature »)
    for a in data.get("acteurs") or []:
        if not isinstance(a, dict) or not champ(a, "label"):
            continue
        nature = champ(a, "nature")
        nature = nature.lower() if isinstance(nature, str) else ""
        if nature and nature not in NATURES_ACTEUR:
            avertissements.append(f"Nature d'acteur inconnue « {nature} » "
                                  f"({champ(a, 'label')}) → E39_Actor.")
        classe = NATURES_ACTEUR.get(nature)
        acteurs.append({"slug": champ(a, "slug") or champ(a, "label"),
                        "label": champ(a, "label"), "note": champ(a, "note", "description"),
                        "classe": classe})
    # Lieux (E53)
    for l in data.get("lieux") or []:
        if not isinstance(l, dict) or not champ(l, "label"):
            continue
        lieux.append({"slug": champ(l, "slug") or champ(l, "label"),
                      "label": champ(l, "label"), "note": champ(l, "note", "description")})
    # Inscriptions (E73 / D1) — type validé contre le thésaurus exact
    for i in data.get("inscriptions") or []:
        if not isinstance(i, dict) or not champ(i, "label"):
            continue
        t = champ(i, "type")
        if t not in TYPES_INSCRIPTION:
            if t:
                avertissements.append(f"Type d'inscription inconnu « {t} » → thsna:Document.")
            t = "Document"
        sujets = [s.strip() for s in (i.get("sujets") or []) if isinstance(s, str) and s.strip()]
        inscriptions.append({"slug": champ(i, "slug") or champ(i, "label"),
                             "label": champ(i, "label"), "type": t,
                             "note": champ(i, "note", "description"),
                             "numerique": bool(i.get("numerique", False)),
                             "sujets": sujets})
    # Événements (nar:Event ≡ E5)
    for e in data.get("evenements") or []:
        if not isinstance(e, dict) or not champ(e, "label"):
            continue
        parts = []
        for p in e.get("participants") or []:
            if isinstance(p, dict) and champ(p, "acteur_slug"):
                role = champ(p, "role")
                if role not in ROLES_NARRATIFS:
                    if role:
                        avertissements.append(f"Rôle inconnu « {role} » → thnar:{ROLE_DEFAUT}.")
                    role = ROLE_DEFAUT
                parts.append({"acteur_slug": champ(p, "acteur_slug"), "role": role})
        entites = [s.strip() for s in (e.get("entites") or []) if isinstance(s, str) and s.strip()]
        evenements.append({
            "slug": champ(e, "slug") or champ(e, "label"),
            "label": champ(e, "label"), "description": champ(e, "description", "note"),
            "date_debut": champ(e, "date_debut"), "date_fin": champ(e, "date_fin"),
            "lieu_slug": champ(e, "lieu_slug"),
            "participants": parts, "entites": entites,
            "presente_avant": champ(e, "presente_avant"),
            "cause": champ(e, "cause"),
        })
    # Propositions (réifiées) — prédicat validé
    for pr in data.get("propositions") or []:
        if not isinstance(pr, dict) or not champ(pr, "label"):
            continue
        pred = champ(pr, "predicat")
        if pred not in PREDICATS_PROPOSITION:
            if pred:
                avertissements.append(f"Prédicat inconnu « {pred} » → {PREDICAT_DEFAUT}.")
            pred = PREDICAT_DEFAUT
        propositions.append({
            "slug": champ(pr, "slug") or champ(pr, "label"),
            "label": champ(pr, "label"), "texte": champ(pr, "texte", "description"),
            "event_sujet": champ(pr, "event_sujet"),
            "predicat": pred, "objet_slug": champ(pr, "objet_slug"),
            "source_slug": champ(pr, "source_slug"),
            "fragment_key": champ(pr, "fragment_key"),
        })
    narrative = data.get("narrative") if isinstance(data.get("narrative"), dict) else {}
    narrative = {
        "titre": champ(narrative, "titre") or "Récit de la vague",
        "description": champ(narrative, "description"),
        "lieu_principal_slug": champ(narrative, "lieu_principal_slug"),
    }
    return {"narrative": narrative, "acteurs": acteurs, "lieux": lieux,
            "inscriptions": inscriptions, "evenements": evenements,
            "propositions": propositions}


# --------------------------------------------------------------------------- #
# Fusion intra-extraction (P1) : deux entités de la même vague partageant la
# clé slugify(label) sont un seul et même individu
# --------------------------------------------------------------------------- #
def fusionner_notes(notes):
    """Notes dédupliquées (comparaison exacte après strip) puis concaténées
    en une seule note (séparateur « — »)."""
    vues, propres = set(), []
    for n in notes:
        if not n:
            continue
        cle = n.strip()
        if cle not in vues:
            vues.add(cle)
            propres.append(cle)
    return " — ".join(propres)


def fusionner_intra(donnees, av, fusions):
    """Fusion intra-extraction (P1) par clé slugify(label), en place.

    Acteurs, lieux, inscriptions et événements de la MÊME extraction
    partageant la clé fusionnent. Chaque fusion est consignée dans la liste
    « fusions » (une ligne par fusion : labels concernés).
    """
    # -- acteurs : vote majoritaire sur la nature, notes fusionnées --
    par_cle = {}
    for a in donnees["acteurs"]:
        par_cle.setdefault(slugify(a["label"]), []).append(a)
    acteurs_fusionnes = []
    for cle, groupe in par_cle.items():
        if len(groupe) == 1:
            acteurs_fusionnes.append(groupe[0])
            continue
        premier = groupe[0]
        votes = {}
        for a in groupe:
            if a.get("classe") in NATURES_ACTEUR.values():
                votes[a["classe"]] = votes.get(a["classe"], 0) + 1
        if len(votes) > 1:
            classes = sorted(votes.items(), key=lambda kv: (-kv[1], kv[0]))
            if classes[0][1] == classes[1][1]:
                av.append(f"Fusion d'acteurs « {premier['label']} » : vote de "
                          f"nature à égalité, nature de la première entrée "
                          f"({premier.get('classe') or 'E39_Actor'}) retenue.")
            premier["classe"] = classes[0][0] if classes[0][1] > classes[1][1] \
                else premier.get("classe")
        premier["note"] = fusionner_notes(a.get("note") or "" for a in groupe)
        labels = [a["label"] for a in groupe]
        fusions.append(f"acteur « {premier['label']} » : fusion intra-vague de {labels}.")
        acteurs_fusionnes.append(premier)
    donnees["acteurs"] = acteurs_fusionnes

    # -- lieux --
    par_cle = {}
    for l in donnees["lieux"]:
        par_cle.setdefault(slugify(l["label"]), []).append(l)
    lieux_fusionnes = []
    for cle, groupe in par_cle.items():
        if len(groupe) == 1:
            lieux_fusionnes.append(groupe[0])
            continue
        premier = groupe[0]
        premier["note"] = fusionner_notes(l.get("note") or "" for l in groupe)
        labels = [l["label"] for l in groupe]
        fusions.append(f"lieu « {premier['label']} » : fusion intra-vague de {labels}.")
        lieux_fusionnes.append(premier)
    donnees["lieux"] = lieux_fusionnes

    # -- événements : participants dédupliqués par couple (acteur, rôle),
    #    sujets (entités) par union --
    par_cle = {}
    for e in donnees["evenements"]:
        par_cle.setdefault(slugify(e["label"]), []).append(e)
    evenements_fusionnes = []
    for cle, groupe in par_cle.items():
        if len(groupe) == 1:
            evenements_fusionnes.append(groupe[0])
            continue
        premier = groupe[0]
        premier["description"] = fusionner_notes(
            e.get("description") or "" for e in groupe)
        vus, parts = set(), []
        for e in groupe:
            for part in e["participants"]:
                k = (part["acteur_slug"], part["role"])
                if k not in vus:
                    vus.add(k)
                    parts.append(part)
        premier["participants"] = parts
        entites = list(dict.fromkeys(
            s for e in groupe for s in e.get("entites") or []))
        premier["entites"] = entites
        labels = [e["label"] for e in groupe]
        fusions.append(f"événement « {premier['label']} » : fusion intra-vague de {labels}.")
        evenements_fusionnes.append(premier)
    donnees["evenements"] = evenements_fusionnes


def fusionner_inscriptions(donnees, av, fusions, ids=None):
    """Fusion intra-extraction des inscriptions (P1), appelée depuis resoudre
    APRÈS le rapprochement Zotero : la clé de fusion est la clé Zotero en
    priorité (quand le raccord --fragments a apparié), sinon le titre
    normalisé avec l'année finale retirée. Les entrées éliminées voient leur
    slug remappé (ids) vers l'IRI de l'entrée gardée : les références ultérieures
    (source_slug des propositions, sujets) pointent le bon individu."""
    par_cle = {}
    for i in donnees["inscriptions"]:
        if i.get("zotero_inscription_key"):
            cle = f"zotero:{i['zotero_inscription_key']}"
        else:
            cle = "titre:" + normaliser_titre(titre_pour_rapprochement(i["label"]))
        par_cle.setdefault(cle, []).append(i)
    fusionnes = []
    for cle, groupe in par_cle.items():
        garde = groupe[0]
        for redondante in groupe[1:]:
            if ids is not None and redondante.get("slug"):
                ids[redondante["slug"]] = garde["iri"]
        if len(groupe) == 1:
            fusionnes.append(garde)
            continue
        garde["note"] = fusionner_notes(i.get("note") or "" for i in groupe)
        garde["sujets"] = list(dict.fromkeys(
            s for i in groupe for s in i.get("sujets") or []))
        labels = [i["label"] for i in groupe]
        fusions.append(f"inscription « {garde['label']} » : fusion "
                       f"intra-vague de {labels}.")
        fusionnes.append(garde)
    donnees["inscriptions"] = fusionnes


# --------------------------------------------------------------------------- #
# Résolution des slugs → IRI uniques
# --------------------------------------------------------------------------- #
def resoudre(donnees, espace, av, registre=None, ordre_registre=None,
             rapprochement=None, fusions=None, reutilisations=None):
    """Attribue un IRI unique à chaque entrée et traduit toutes les références.

    Ordre de résolution : fusion intra-extraction P1 (faite en amont par
    fusionner_intra, inscriptions par fusionner_inscriptions ci-dessous),
    puis rapprochement inter-vagues P7 (réutilisation d'IRI, portée acteurs,
    lieux, inscriptions — JAMAIS les événements), puis allocation par
    EspaceSlugs en dernier recours (suffixe -2 sur collision résiduelle
    vraie uniquement), puis dédup des propositions P2.

    Raccord Zotero (registre de creer-fragments.py --json) :
      - chaque inscription LLM appariée par titre à une inscription_titre du
        registre porte sa clé Zotero (« zotero_key ») ;
      - les inscriptions du registre NON appariées sont ÉMISES comme
        individus à part (miroir complet : toute inscription du registre vit
        dans l'ABox) ;
      - chaque proposition doit porter une fragment_key dans le registre,
        sinon elle est REJETÉE (doctrine : sans fragment, pas de proposition
        sourcée) ;
      - les IRI des fragments (frag-<clémin>) et identifiants (id-<clémin>)
      Zotero passent par l'espace de slugs : unicité et idempotence contre
      le fichier existant (append pur).

    rapprochement : (correspondances, notes) de charger_rapprochement
    (P7). reutilisations : liste remplie ici, bilan du main.
    """
    ids = {}  # slug LLM -> IRI (sans le préfixe nar:)
    registre = registre or {}
    ordre_registre = ordre_registre or list(registre)
    correspondances, notes_existantes = rapprochement or ({}, {})
    reutilisations = [] if reutilisations is None else reutilisations

    def iri_de(base):
        return espace.unique(base)

    def rapprocher(entree, categorie):
        """Rapprochement inter-vagues (P7) : IRI réutilisé, sinon None.

        Portée : acteurs, lieux, inscriptions (les événements ne sont JAMAIS
        rapprochés). Garde de compatibilité de nature : seuls les rdf:type
        existants compatibles avec la catégorie ouvrent la réutilisation ;
        une correspondance de label inter-catégories produit un
        AVERTISSEMENT et retombe sur l'allocation normale. Un individu
        réutilisé n'est pas redéclaré (aucun rdf:type, aucun rdfs:label,
        aucune seconde nar:deVague) ; une note nouvelle est appendée
        (réutilisation enrichie), une note déjà présente est ignorée.
        """
        cibles = correspondances.get(slugify(entree["label"])) or []
        compatible = next(
            (c for c in cibles if c["types"] & TYPES_COMPATIBLES[categorie]),
            None)
        if cibles and not compatible:
            av.append(f"{categorie} « {entree['label']} » : individu(s) "
                      f"existant(s) de même nom mais de catégorie "
                      f"incompatible — allocation normale, pas de "
                      f"réutilisation d'IRI.")
            return None
        if not compatible:
            return None
        iri = compatible["iri"]
        entree["reutilise"] = True
        entree["note_append"] = None
        # nature divergente (personne contre organisation) : AVERTISSEMENT,
        # jamais un second rdf:type
        if (categorie == "acteur"
                and entree.get("classe") in NATURES_ACTEUR.values()):
            extraite = {v: k for k, v in NATURES_ACTEUR.items()}[entree["classe"]]
            existantes = {NATURES_FINES[t] for t in compatible["types"]
                          if t in NATURES_FINES}
            if len(existantes) == 1 and extraite not in existantes:
                av.append(f"Acteur « {entree['label']} » réutilisé "
                          f"(nar:{iri}) : nature divergente ({extraite} "
                          f"contre {'/'.join(sorted(existantes))}) — aucun "
                          f"second rdf:type émis.")
        # note nouvelle : append en rdfs:comment (réutilisation enrichie) ;
        # note déjà présente à l'identique : ignorée silencieusement
        note = (entree.get("note") or "").strip()
        if note and note not in notes_existantes.get(iri, set()):
            entree["note_append"] = note
        reutilisations.append(
            {"categorie": categorie, "label": entree["label"], "iri": iri,
             "enrichie": bool(entree["note_append"])})
        return iri

    def enregistrer(entree, iri):
        """ids : le slug de l'entrée ET les alias de fusion P1 -> même IRI."""
        entree["iri"] = ids[entree["slug"]] = iri
        for alias in entree.get("slug_aliases") or []:
            ids.setdefault(alias, iri)

    for a in donnees["acteurs"]:
        enregistrer(a, rapprocher(a, "acteur") or iri_de(a["slug"]))
    for l in donnees["lieux"]:
        enregistrer(l, rapprocher(l, "lieu") or iri_de(l["slug"]))
    for i in donnees["inscriptions"]:
        enregistrer(i, rapprocher(i, "inscription") or iri_de(i["slug"]))
    # les événements ne réutilisent JAMAIS un IRI inter-vagues : propre à sa
    # vague (convention deVague, falls_within) ; collision d'IRI résiduelle
    # → suffixe -2 par EspaceSlugs, avec AVERTISSEMENT.
    for e in donnees["evenements"]:
        enregistrer(e, iri_de(e["slug"]))

    # -- Raccord Zotero : appariement par titre inscriptions LLM <-> registre.
    par_titre = {}
    for cle_frag, fait in registre.items():
        t = normaliser_titre(fait.get("inscription_titre") or "")
        if t and t not in par_titre:
            par_titre[t] = cle_frag
    apparies = {}  # clé inscription registre -> IRI de l'inscription ABox
    for i in donnees["inscriptions"]:
        titre_cmp = titre_pour_rapprochement(i["label"])
        cle_frag = par_titre.get(normaliser_titre(titre_cmp))
        i["zotero_key"] = None
        i["zotero_inscription_key"] = None
        i["zotero_id_iri"] = None
        if cle_frag:
            fait = registre[cle_frag]
            i["zotero_inscription_key"] = fait.get("inscription_key")
            if fait.get("inscription_key") not in apparies:
                apparies[fait.get("inscription_key")] = i["iri"]
                i["zotero_key"] = fait.get("inscription_key")
            else:
                av.append(f"Inscription « {i['label']} » : inscription Zotero "
                          f"{fait.get('inscription_key')} déjà appariée, miroir non dupliqué.")
        elif registre:
            av.append(f"Inscription « {i['label']} » : aucune inscription du "
                      f"registre Zotero ne porte ce titre.")

    # Fusion P1 des inscriptions MAINTENANT : la clé Zotero est connue
    # (priorité), les références (sujets, source_slug) ne sont pas encore
    # traduites — les entrées éliminées voient leur slug remappé vers l'IRI
    # de l'entrée gardée.
    fusionner_inscriptions(donnees, av, fusions if fusions is not None else [],
                           ids=ids)

    def ref(slug):
        return ids.get((slug or "").strip(), "")

    # nettoyage des références non résolues (le LLM doit être cohérent)
    for i in donnees["inscriptions"]:
        i["sujets_iri"] = list(dict.fromkeys(ref(s) for s in i["sujets"] if ref(s)))
        perdus = [s for s in i["sujets"] if not ref(s)]
        if perdus:
            av.append(f"Inscription « {i['label']} » : sujets inconnus ignorés {perdus}.")
    for e in donnees["evenements"]:
        e["lieu_iri"] = ref(e["lieu_slug"]) or None
        e["participants_ok"] = []
        vus = set()
        for part in e["participants"]:
            r = ref(part["acteur_slug"])
            if not r:
                av.append(f"Événement « {e['label']} » : participant inconnu « {part['acteur_slug']} » ignoré.")
            elif (r, part["role"]) in vus:
                av.append(f"Événement « {e['label']} » : doublon ({r}, {part['role']}) ignoré.")
            else:
                vus.add((r, part["role"]))
                e["participants_ok"].append({"acteur_iri": r, "role": part["role"]})
        e["entites_iri"] = list(dict.fromkeys(ref(s) for s in e["entites"] if ref(s)))
        e["presente_avant_iri"] = None
        if e["presente_avant"]:
            r = ref(e["presente_avant"])
            if r:
                e["presente_avant_iri"] = r
            else:
                av.append(f"Événement « {e['label']} » : présente_avant inconnu ignoré.")
        e["cause_iri"] = None
        if e["cause"]:
            r = ref(e["cause"])
            if r:
                e["cause_iri"] = r
            else:
                av.append(f"Événement « {e['label']} » : cause inconnue ignorée.")
    propositions_ok = []
    for pr in donnees["propositions"]:
        sujet, objet = ref(pr["event_sujet"]), ref(pr["objet_slug"])
        if not sujet or not objet:
            av.append(f"Proposition « {pr['label']} » ignorée (sujet/objet non résolu).")
            continue
        fcle = (pr.get("fragment_key") or "").strip()
        if registre:
            # raccord actif : sans fragment dans le registre, pas de
            # proposition sourcée (doctrine). Sans --fragments (registre
            # vide), comportement inchangé : la validation est sautée.
            if not fcle:
                av.append(f"Proposition « {pr['label']} » REJETÉE : fragment_key absent "
                          "(doctrine : sans fragment, pas de proposition sourcée).")
                continue
            if fcle not in registre:
                av.append(f"Proposition « {pr['label']} » REJETÉE : fragment_key « {fcle} » "
                          "hors registre (chip pointant un fragment hors registre).")
                continue
        propositions_ok.append({**pr, "iri": espace.unique(pr["slug"]),
                                "sujet_iri": sujet, "objet_iri": objet,
                                "fragment_key": fcle or None,
                                "fragment_keys": [fcle] if fcle else [],
                                "source_iri": ref(pr["source_slug"]) or None})
    donnees["propositions"] = propositions_ok
    donnees["narrative"]["lieu_principal_iri"] = ref(donnees["narrative"]["lieu_principal_slug"]) or None
    # IRI dérivés : ils passent par l'espace de slugs comme les autres,
    # l'unicité est donc garantie contre le fichier existant (append pur).
    sv = slug_vague(espace.id_vague)
    donnees["iri_narrative"] = espace.unique(f"narrative-{sv}")
    donnees["iri_fragment"] = espace.unique(f"frag-{sv}")
    donnees["iri_vague"] = espace.unique(sv)
    for e in donnees["evenements"]:
        b1, _, _ = parse_span(e["date_debut"], e["date_fin"])
        e["iri_ts"] = espace.unique(f"ts-{e['iri']}") if b1 else None
    roles_emis = {}
    for e in donnees["evenements"]:
        for part in e["participants_ok"]:
            role_frag = slugify(part["role"])
            if role_frag not in roles_emis:
                roles_emis[role_frag] = espace.unique(f"role-{role_frag}-{sv}")
            part["iri_role"] = roles_emis[role_frag]
            part["iri_part"] = espace.unique(
                f"part-{e['iri']}-{part['acteur_iri']}-{role_frag}")

    # -- Raccord Zotero : inscriptions du registre NON appariées à une
    #    inscription LLM → émises comme individus à part (miroir complet :
    #    toute inscription et tout fragment du registre vivent dans l'ABox).
    donnees["inscriptions_registre"] = []
    for cle_frag in ordre_registre:
        fait = registre[cle_frag]
        cle_inscr = fait.get("inscription_key")
        if cle_inscr in apparies:
            continue
        titre = fait.get("inscription_titre") or cle_inscr
        base = slugify(titre) or slugify(f"inscription-{cle_inscr}")
        t = fait.get("inscription_type")
        if t and t not in TYPES_INSCRIPTION:
            av.append(f"Type Narragora « {t} » (inscription Zotero {cle_inscr}) "
                      f"inconnu du thésaurus → thsna:Document.")
            t = "Document"
        donnees["inscriptions_registre"].append({
            "iri": espace.unique(base),
            "label": titre,
            "type": t or "Document",
            "note": "inscription citée par les fragments Zotero de la vague",
            "zotero_key": cle_inscr,
        })
        apparies[cle_inscr] = donnees["inscriptions_registre"][-1]["iri"]

    # -- Raccord Zotero : IRI des fragments (frag-<clémin>) et de l'IRI
    #    d'inscription de chaque fait du registre ; identifiants E42
    #    (id-<clémin>) par item Zotero peuplé. Tout passe par EspaceSlugs :
    #    l'IRI résolu (potentiellement suffixé -2, -3 … en cas de collision
    #    avec le fichier existant) est REPARTI partout (inscription, fragment,
    #    proposition), jamais recalculé à l'émission.
    donnees["zotero"] = {
        "fragments": [],       # émission : un par fait du registre
        "identifiants": [],    # émission : un nœud E42 par item Zotero peuplé
        "inscription_iri": {},  # clé inscription -> IRI de l'individu ABox
        "id_iri": {},           # clé item -> IRI du nœud E42
        "frag_iri": {},         # clé fragment -> IRI du :TextFragment
    }
    deja_ids = set()
    for cle_frag in ordre_registre:
        fait = registre[cle_frag]
        cle_min = (cle_frag or "").lower()
        cle_inscr = fait.get("inscription_key")
        inscription_iri = apparies.get(cle_inscr)
        if inscription_iri:
            donnees["zotero"]["inscription_iri"][cle_inscr] = inscription_iri
        frag_iri = espace.unique(f"frag-{cle_min}")
        donnees["zotero"]["frag_iri"][cle_frag] = frag_iri
        donnees["zotero"]["fragments"].append({
            "cle": cle_frag, "cle_min": cle_min, "iri": frag_iri,
            "titre": fait.get("fragment_titre") or f"Fragment {cle_frag}",
            "inscription_titre": fait.get("inscription_titre") or "",
            "citation": fait.get("citation") or "",
            "localisation": fait.get("localisation") or "",
            "inscription_iri": inscription_iri,
        })
        # nœud identifiant par ITEM Zotero peuplé (inscription appariée ou
        # émise, chaque fragment) : inscription d'abord, fragment ensuite
        for cle_item in (cle_inscr, cle_frag):
            if not cle_item or cle_item.lower() in deja_ids:
                continue
            deja_ids.add(cle_item.lower())
            id_iri = espace.unique(f"id-{cle_item.lower()}")
            donnees["zotero"]["id_iri"][cle_item] = id_iri
            donnees["zotero"]["identifiants"].append({
                "cle": cle_item, "cle_min": cle_item.lower(),
                "iri": id_iri,
                "uri": fait.get("inscription_uri") if cle_item == cle_inscr
                else fait.get("fragment_uri"),
            })
    # IRI des nœuds identifiants des inscriptions (pour le P48 à l'émission)
    for i in donnees["inscriptions"]:
        if i.get("zotero_key") and i["zotero_key"] in donnees["zotero"]["id_iri"]:
            i["zotero_id_iri"] = donnees["zotero"]["id_iri"][i["zotero_key"]]
    for i in donnees.get("inscriptions_registre", []):
        if i.get("zotero_key") and i["zotero_key"] in donnees["zotero"]["id_iri"]:
            i["zotero_id_iri"] = donnees["zotero"]["id_iri"][i["zotero_key"]]
    # IRI des fragments des propositions (pour le :hasFragment à l'émission)
    for pr in donnees["propositions"]:
        pr["fragment_iri"] = donnees["zotero"]["frag_iri"].get(pr.get("fragment_key"))

    # -- Dédup des propositions (P2) : clé (IRI sujet, prédicat, IRI objet)
    #    sur les propositions de l'extraction courante, intra-extraction
    #    uniquement (aucun rapprochement contre l'ABox existante). Rejet
    #    explicite sujet = objet. Les doublons fusionnent : tous les
    #    fragment_key deviennent autant de :hasFragment sur la proposition
    #    unique ; notes fusionnées comme en P1.
    dedup = {}
    for pr in donnees["propositions"]:
        if pr["sujet_iri"] == pr["objet_iri"]:
            av.append(f"Proposition « {pr['label']} » ÉCARTÉE : sujet = objet "
                      f"(nar:{pr['sujet_iri']}).")
            continue
        cle = (pr["sujet_iri"], pr["predicat"], pr["objet_iri"])
        if cle in dedup:
            garde = dedup[cle]
            garde["fragment_keys"] = list(dict.fromkeys(
                (garde.get("fragment_keys") or [])
                + (pr.get("fragment_keys") or [])))
            garde["texte"] = fusionner_notes(
                [garde.get("texte") or "", pr.get("texte") or ""])
            garde["fragments_iri"] = list(dict.fromkeys(
                (garde.get("fragments_iri") or [])
                + (pr.get("fragments_iri") or [])))
            av.append(f"Proposition « {pr['label']} » : doublon (sujet, "
                      f"prédicat, objet) fusionné dans « {garde['label']} » "
                      f"(fragments cumulés sur la proposition unique).")
        else:
            dedup[cle] = pr
    donnees["propositions"] = list(dedup.values())
    # :hasFragment par fragment_key cumulé (dédup P2) : un fragment IRI par
    # clé, ordre stable, jamais recalculé à l'émission.
    for pr in donnees["propositions"]:
        pr["fragments_iri"] = list(dict.fromkeys(
            donnees["zotero"]["frag_iri"].get(k)
            for k in (pr.get("fragment_keys") or []) if k))
    return donnees, ids


# --------------------------------------------------------------------------- #
# Émission du bloc TTL (append)
# --------------------------------------------------------------------------- #
def emettre_bloc(donnees, id_vague, chemin_narration, date_jour, declarer_devague=True):
    """Construit le bloc TTL de la vague (chaîne), conforme au squelette."""
    note_narration = donnees["narrative"]["description"] or donnees["narrative"]["titre"]
    lignes = []
    p = lignes.append

    p("")
    p(f"# =========== VAGUE {id_vague} (ajouts du {date_jour}) ===========")
    p(f"# Généré par peupler-individus.py depuis {os.path.basename(chemin_narration)}")
    p(f"# (extraction LLM {MODELE}). Mode strictement additif : rien n'est réécrit ni retiré.")
    p("# Convention de vague : chaque NOUVEL individu ci-dessous porte nar:deVague ;")
    p("# les individus RÉUTILISÉS d'une vague antérieure (rapprochement P7) ne sont pas")
    p("# redéclarés — seule une note nouvelle peut leur être appendée. Les")
    p(f"# événements et périodes tombent en plus dans nar:{donnees['iri_vague']} (crm:E4_Period).")
    p("# Préfixes de thésaurus locaux à la vague (aucune classe git, cf. module git-crm) :")
    p("@prefix thnar: <http://example.org/sna-ant/thesaurus/narratif#> .")
    p("@prefix thsna: <http://example.org/sna-ant/thesaurus/sna-ant#> .")

    # --- propriété d'annotation de vague (maison, aucune contrainte CRM) ---
    if declarer_devague:
        p("")
        p("# --- Annotation de vague (propriété maison, cf. docstring du script) ---")
        p("nar:deVague a owl:AnnotationProperty ;")
        p('    rdfs:label "vague d\'ajout"@fr ;')
        p('    rdfs:comment "Portée par chaque NOUVEL individu ajouté par une vague ; valeur = l\'identifiant de vague (ex. \\"vague 1\\"). Convention de peupler-individus.py, vérifiable par verifier-individus.py ; un individu réutilisé d\'une vague antérieure garde l\'annotation de sa vague d\'origine."@fr .')

    def ann():
        return f'    nar:deVague "{ttl_escape(id_vague)}"^^xsd:string'

    # --- Période de vague (E4) ---
    p("")
    p("# --- Période de la vague (E4) ---")
    p(f"nar:{donnees['iri_vague']} a crm:E4_Period ;")
    p(f'    rdfs:label "{ttl_escape(id_vague)}"@fr ;')
    p(f'    rdfs:comment "Période de saisie additive correspondant à la {ttl_escape(id_vague)} (script peupler-individus.py, {date_jour})."@fr ;')
    p(f'    crm:P3_has_note "{ttl_escape(note_narration)}"@fr ;')
    p(f"{ann()} .")

    # --- Acteurs (E21/E74, typage fin par « nature » ; E39 pour les hérités) ---
    # Un acteur RÉUTILISÉ (rapprochement P7) n'est pas redéclaré : aucune
    # ligne ici. Seule une note nouvelle (réutilisation enrichie) est
    # appendée en rdfs:comment — additif pur, jamais de triplet retiré.
    acteurs = donnees["acteurs"]
    p("")
    p("# ---------------------------------------------------------------------------")
    p("# Acteurs (E21_Person / E74_Group ; E39_Actor pour les vagues antérieures)")
    p("# ---------------------------------------------------------------------------")
    for a in acteurs:
        if a.get("reutilise"):
            if a.get("note_append"):
                p(f"nar:{a['iri']} rdfs:comment \"{ttl_escape(a['note_append'])}\"@fr .")
                p("")
            continue
        p(f"nar:{a['iri']} a crm:{a.get('classe') or 'E39_Actor'} ;")
        p(f'    rdfs:label "{ttl_escape(a["label"])}"@fr ;')
        if a["note"]:
            p(f'    rdfs:comment "{ttl_escape(a["note"])}"@fr ;')
        p(f"{ann()} .")
        p("")

    # --- Événements (nar:Event ≡ E5) ---
    p("# ---------------------------------------------------------------------------")
    p("# Événements (nar:Event ≡ E5)")
    p("# ---------------------------------------------------------------------------")
    for e in donnees["evenements"]:
        iri = e["iri"]
        p(f"nar:{iri} a :Event ;")
        p(f'    rdfs:label "{ttl_escape(e["label"])}"@fr ;')
        if e["description"]:
            p(f'    rdfs:comment "{ttl_escape(e["description"])}"@fr ;')
            p(f'    :hasDescription "{ttl_escape(e["description"])}"^^xsd:string ;')
        if e["lieu_iri"]:
            p(f"    crm:P7_took_place_at nar:{e['lieu_iri']} ;")
        b1, b2, _lab = parse_span(e["date_debut"], e["date_fin"])
        if b1:
            p(f"    crm:P4_has_time-span nar:{e['iri_ts']} ;")
        p(f"    :partOfNarrative nar:{donnees['iri_narrative']} ;")
        for part in e["participants_ok"]:
            p(f"    :hadParticipant nar:{part['iri_part']} ;")
        for ent in e["entites_iri"]:
            p(f"    :hasEntity nar:{ent} ;")
        if e["presente_avant_iri"]:
            p(f"    :isPresentedBefore nar:{e['presente_avant_iri']} ;")
        if e["cause_iri"]:
            p(f"    :causallyDependsOn nar:{e['cause_iri']} ;")
        p(f"    crm:P10_falls_within nar:{donnees['iri_vague']} ;")
        p(f"{ann()} .")
        p("")

    # --- Lieux (E53) ---
    p("# ---------------------------------------------------------------------------")
    p("# Lieux (E53)")
    p("# ---------------------------------------------------------------------------")
    for l in donnees["lieux"]:
        if l.get("reutilise"):
            if l.get("note_append"):
                p(f"nar:{l['iri']} rdfs:comment \"{ttl_escape(l['note_append'])}\"@fr .")
                p("")
            continue
        p(f"nar:{l['iri']} a crm:E53_Place ;")
        p(f'    rdfs:label "{ttl_escape(l["label"])}"@fr ;')
        if l["note"]:
            p(f'    rdfs:comment "{ttl_escape(l["note"])}"@fr ;')
        p(f"{ann()} .")
        p("")

    # --- Inscriptions (E73 / D1, aucune classe git) ---
    p("# ---------------------------------------------------------------------------")
    p("# Inscriptions (E73, crmdig:D1 pour les objets numériques — aucune classe git)")
    p("# ---------------------------------------------------------------------------")
    for i in donnees["inscriptions"]:
        if i.get("reutilise"):
            if i.get("note_append"):
                p(f"nar:{i['iri']} rdfs:comment \"{ttl_escape(i['note_append'])}\"@fr .")
                p("")
            continue
        classes = "crm:E73_Information_Object"
        if i["numerique"]:
            classes += ", crmdig:D1_Digital_Object"
        p(f"nar:{i['iri']} a {classes} ;")
        p(f'    rdfs:label "{ttl_escape(i["label"])}"@fr ;')
        if i["note"]:
            p(f'    rdfs:comment "{ttl_escape(i["note"])}"@fr ;')
        p(f"    crm:P2_has_type thsna:{i['type']} ;")
        for s in i["sujets_iri"]:
            p(f"    crm:P129_is_about nar:{s} ;")
        if i.get("zotero_id_iri"):
            # raccord Zotero : identité de l'inscription par sa clé d'item
            p(f"    crm:P48_has_preferred_identifier nar:{i['zotero_id_iri']} ;")
        p(f"{ann()} .")
        p("")

    # --- Inscriptions du registre Zotero non extraites par le LLM (miroir) ---
    if donnees.get("inscriptions_registre"):
        p("# ---------------------------------------------------------------------------")
        p("# Inscriptions du registre Zotero non extraites par le LLM (miroir complet)")
        p("# ---------------------------------------------------------------------------")
        for i in donnees["inscriptions_registre"]:
            p(f"nar:{i['iri']} a crm:E73_Information_Object ;")
            p(f'    rdfs:label "{ttl_escape(i["label"])}"@fr ;')
            p(f'    rdfs:comment "{ttl_escape(i["note"])}"@fr ;')
            if i.get("type"):
                p(f"    crm:P2_has_type thsna:{i['type']} ;")
            if i.get("zotero_id_iri"):
                p(f"    crm:P48_has_preferred_identifier nar:{i['zotero_id_iri']} ;")
            p(f"{ann()} .")
            p("")

    # --- Narrative de la vague (nar:Narrative) ---
    p("# ---------------------------------------------------------------------------")
    p("# Narrative de la vague (nar:Narrative)")
    p("# ---------------------------------------------------------------------------")
    p(f"nar:{donnees['iri_narrative']} a :Narrative ;")
    p(f'    rdfs:label "{ttl_escape(donnees["narrative"]["titre"])}"@fr ;')
    p(f'    rdfs:comment "{ttl_escape(donnees["narrative"]["description"])}"@fr ;')
    p(f'    crm:P3_has_note "{ttl_escape(note_narration)}"@fr ;')
    p(f"    :hasText nar:{donnees['iri_fragment']} ;")
    if donnees["narrative"]["lieu_principal_iri"]:
        p(f"    :isAboutLAU nar:{donnees['narrative']['lieu_principal_iri']} ;")
    p(f"{ann()} .")
    p("")

    # --- Fragments (nar:TextFragment) ---
    p("# ---------------------------------------------------------------------------")
    p("# Fragments (nar:TextFragment)")
    p("# ---------------------------------------------------------------------------")
    p(f"nar:{donnees['iri_fragment']} a :TextFragment ;")
    p(f'    rdfs:label "Narration source — {ttl_escape(id_vague)}"@fr ;')
    p(f'    rdfs:comment "Fichier markdown source de la vague : {ttl_escape(chemin_narration)}"@fr ;')
    p(f'    :hasLocator "file://{ttl_escape(os.path.abspath(chemin_narration))}"^^xsd:anyURI ;')
    p(f"{ann()} .")
    p("")

    # --- Fragments Zotero (raccord, :TextFragment peuplés du registre) ---
    # Distincts du « Narration source » ci-dessus : ceux-ci portent la
    # citation exacte (P190), la localisation (P3_has_note) et l'identité
    # Zotero (P48 vers un nœud E42) — cf. docstring, section RACCORD ZOTERO.
    zot = donnees.get("zotero") or {}
    if zot.get("fragments"):
        p("# ---------------------------------------------------------------------------")
        p("# Fragments Zotero (raccord :TextFragment — citation exacte, localisation,")
        p("# identité par clé Zotero en canonique CRM P48/E42)")
        p("# ---------------------------------------------------------------------------")
        for frag in zot["fragments"]:
            p(f"nar:{frag['iri']} a :TextFragment ;")
            p(f'    rdfs:label "{ttl_escape(frag["titre"])} — {ttl_escape(frag["inscription_titre"])}"@fr ;')
            p(f'    crm:P190_has_symbolic_content "{ttl_escape(frag["citation"])}"^^xsd:string ;')
            p(f'    crm:P3_has_note "Localisation : {ttl_escape(frag["localisation"])}"@fr ;')
            if frag.get("inscription_iri"):
                p(f"    crm:P106i_forms_part_of nar:{frag['inscription_iri']} ;")
            id_iri = (zot.get("id_iri") or {}).get(frag["cle"])
            if id_iri:
                p(f"    crm:P48_has_preferred_identifier nar:{id_iri} ;")
            p(f"{ann()} .")
            p("")

    # --- Identifiants Zotero (raccord, nœuds crm:E42_Identifier) ---
    if zot.get("identifiants"):
        p("# ---------------------------------------------------------------------------")
        p("# Identifiants Zotero (raccord, nœuds crm:E42_Identifier — plomberie")
        p("# d'identité par clé d'item, hors export Kumu)")
        p("# ---------------------------------------------------------------------------")
        for ident in zot["identifiants"]:
            p(f"nar:{ident['iri']} a crm:E42_Identifier ;")
            p(f'    rdfs:label "Clé Zotero {ttl_escape(ident["cle"])}"@fr ;')
            p(f'    crm:P190_has_symbolic_content "uri {ttl_escape(ident["uri"] or "")}"^^xsd:string ;')
            p(f"{ann()} .")
            p("")

    # --- ActorWithRole + Role ---
    p("# ---------------------------------------------------------------------------")
    p("# ActorWithRole + Role (réification participant-événement)")
    p("# ---------------------------------------------------------------------------")
    roles_deja = set()
    for e in donnees["evenements"]:
        for part in e["participants_ok"]:
            if part["iri_role"] not in roles_deja:
                roles_deja.add(part["iri_role"])
                p(f"nar:{part['iri_role']} a :Role ;")
                p(f'    rdfs:label "{ttl_escape(part["role"])} ({ttl_escape(id_vague)})"@fr ;')
                p(f"    crm:P2_has_type thnar:{part['role']} ;")
                p(f"{ann()} .")
                p("")
            p(f"nar:{part['iri_part']} a :ActorWithRole ;")
            acteur = next((a for a in acteurs if a["iri"] == part["acteur_iri"]), None)
            lab = f"{acteur['label']} — {part['role']}" if acteur else f"{part['acteur_iri']} — {part['role']}"
            p(f'    rdfs:label "{ttl_escape(lab)}"@fr ;')
            p(f'    rdfs:comment "Réification : {ttl_escape(acteur["label"] if acteur else part["acteur_iri"])} participe à « {ttl_escape(e["label"])} » en tant que {ttl_escape(part["role"])}."@fr ;')
            p(f"    :hasSubject nar:{part['acteur_iri']} ;")
            p(f"    :hasRole nar:{part['iri_role']} ;")
            p(f"{ann()} .")
            p("")

    # --- Propositions ---
    p("# ---------------------------------------------------------------------------")
    p("# Propositions (nar:Proposition, réification sujet-prédicat-objet)")
    p("# ---------------------------------------------------------------------------")
    for pr in donnees["propositions"]:
        p(f"nar:{pr['iri']} a :Proposition ;")
        p(f'    rdfs:label "{ttl_escape(pr["label"])}"@fr ;')
        if pr["texte"]:
            p(f'    rdfs:comment "{ttl_escape(pr["texte"])}"@fr ;')
        p(f"    :propSubject nar:{pr['sujet_iri']} ;")
        p(f"    :propPredicate <{PREDICATS_PROPOSITION[pr['predicat']]}> ;")
        p(f"    :propObject nar:{pr['objet_iri']} ;")
        if pr.get("source_iri"):
            p(f"    :hasSource nar:{pr['source_iri']} ;")
        # raccord Zotero : le(s) fragment(s) qui source(nt) l'affirmation. En
        # sus de :hasSource (décision du professionnel : plus verbeux assumé).
        # Après la dédup P2, une proposition unique peut porter plusieurs
        # fragments (un :hasFragment par fragment_key cumulé).
        for frag_iri in pr.get("fragments_iri") or ([pr["fragment_iri"]]
                                                    if pr.get("fragment_iri") else []):
            p(f"    :hasFragment nar:{frag_iri} ;")
        p(f"{ann()} .")
        p("")

    # --- Time-Spans (E52) ---
    p("# ---------------------------------------------------------------------------")
    p("# Spans temporels (E52)")
    p("# ---------------------------------------------------------------------------")
    for e in donnees["evenements"]:
        b1, b2, lab = parse_span(e["date_debut"], e["date_fin"])
        if not b1:
            continue
        p(f"nar:{e['iri_ts']} a crm:E52_Time-Span ;")
        p(f'    rdfs:label "{ttl_escape(lab)}"@fr ;')
        p(f'    crm:P82a_begin_of_the_begin "{b1}"^^xsd:dateTime ;')
        p(f'    crm:P82b_end_of_the_end "{b2}"^^xsd:dateTime ;')
        p(f"{ann()} .")
        p("")
    return "\n".join(lignes).rstrip() + "\n"


# --------------------------------------------------------------------------- #
# Export Kumu (équivalence EXACTE du fichier ttl, re-parsé)
# --------------------------------------------------------------------------- #
def nom_court(iri):
    s = str(iri)
    for base, pref in PREFIXES_COURTS.items():
        if s.startswith(base):
            return pref + s[len(base):]
    return s


def export_kumu(chemin_ttl, chemin_xlsx):
    """Re-parse individus.ttl et écrit le xlsx Kumu équivalent (2 feuilles)."""
    g = rdflib.Graph()
    g.parse(chemin_ttl, format="turtle")
    nar_ns = rdflib.Namespace(NAR)

    individus = {}  # IRI -> {types:set, label, comment, tags, vague}
    rdf_type = rdflib.RDF.type
    for s, _, o in g.triples((None, rdf_type, None)):
        if (isinstance(s, rdflib.URIRef) and str(s).startswith(NAR)
                and str(o) in CLASSES_INDIVIDUS):
            individus.setdefault(s, {"types": set(), "label": "", "comment": "",
                                     "tags": [], "vague": ""})["types"].add(str(o))
    for s in individus:
        for lab in g.objects(s, rdflib.RDFS.label):
            if individus[s]["label"] == "" or (getattr(lab, "language", "") or "") == "fr":
                individus[s]["label"] = str(lab)
        for c in g.objects(s, rdflib.RDFS.comment):
            if individus[s]["comment"] == "":
                individus[s]["comment"] = str(c)
        for t in g.objects(s, rdflib.Namespace(CRM).P2_has_type):
            individus[s]["tags"].append(str(t).rsplit("#", 1)[-1].rsplit("/", 1)[-1])
        for v in g.objects(s, nar_ns.deVague):
            individus[s]["vague"] = str(v)

    def type_kumu(types, iri=None):
        # Ossature de vague avant le mapping général : la période de vague
        # (E4_Period d'IRI nar:vague<N>) et les rôles réifiés (:Role d'IRI
        # nar:role-…) s'exportent « Narragora », indépendamment de leur
        # classe — c'est l'IRI qui fait l'ossature, pas le typage.
        frags = [str(t).rsplit("#", 1)[-1].rsplit("/", 1)[-1] for t in types]
        local = str(iri or "").rsplit("#", 1)[-1].rsplit("/", 1)[-1] if iri else ""
        if local.startswith("role-") or (local.startswith("vague")
                                          and "E4_Period" in frags):
            return "Narragora"
        for frag, kumu in KUMU_TYPES:
            if frag in frags:
                return kumu
        return "Individu"

    elements = sorted(
        ({"Label": d["label"], "Type": type_kumu(d["types"], iri=s),
          "Tags": ", ".join(sorted(set(d["tags"]))), "Description": d["comment"],
          "Source": d["vague"]} for s, d in individus.items()),
        key=lambda r: (r["Source"], r["Type"], r["Label"]))

    connexions = []
    NONT_PROPOSITION = rdflib.URIRef(NONT + "Proposition")
    propositions_iri = {s for s in individus
                        if NONT_PROPOSITION in individus[s]["types"]}
    for s, pr, o in g:
        if pr == rdflib.RDF.type or not isinstance(o, rdflib.URIRef):
            continue
        if s in individus and o in individus:
            nom = nom_court(pr)
            # Source de la connexion : vague du sujet, SAUF pour les
            # connexions issues de propositions (sujet ou objet du triplet =
            # nœud :Proposition réifiée) : la Source est alors la vague du
            # NŒUD PROPOSITION. Avec le rapprochement P7, une proposition de
            # la nouvelle vague peut avoir un sujet réutilisé (vague
            # d'origine) : la Source doit rester la vague qui émet la
            # proposition. Sur des données sans réutilisation, sujet et
            # proposition portent la même vague : comportement inchangé.
            source = individus[s]["vague"]
            if s not in propositions_iri and o in propositions_iri:
                # triplet dont seul l'OBJET est une proposition réifiée :
                # la vague porteuse est celle du nœud proposition
                source = individus[o]["vague"]
            elif s in propositions_iri:
                source = individus[s]["vague"]
            connexions.append({"From": individus[s]["label"], "To": individus[o]["label"],
                               "Direction": "directed", "Label": nom, "Type": nom,
                               "Description": "", "Source": source})
    connexions.sort(key=lambda r: (r["Source"], r["From"], r["To"], r["Label"]))

    wb = openpyxl.Workbook()
    ws_el = wb.active
    ws_el.title = "Elements"
    ws_el.append(["Label", "Type", "Tags", "Description", "Source"])
    for el in elements:
        ws_el.append([el["Label"], el["Type"], el["Tags"], el["Description"], el["Source"]])
    ws_co = wb.create_sheet("Connections")
    ws_co.append(["From", "To", "Direction", "Label", "Type", "Description", "Source"])
    for co in connexions:
        ws_co.append([co["From"], co["To"], co["Direction"], co["Label"],
                      co["Type"], co["Description"], co["Source"]])
    wb.save(chemin_xlsx)
    return len(individus), len(connexions)


def verifier_kumu(chemin_xlsx):
    """Ré-ouvre le xlsx et vérifie les deux feuilles + lignes attendues."""
    wb = openpyxl.load_workbook(chemin_xlsx)
    ok = "Elements" in wb.sheetnames and "Connections" in wb.sheetnames
    n_el = n_co = 0
    if ok:
        ws_el, ws_co = wb["Elements"], wb["Connections"]
        ent_el = [c.value for c in ws_el[1]]
        ent_co = [c.value for c in ws_co[1]]
        ok = (ent_el == ["Label", "Type", "Tags", "Description", "Source"]
              and ent_co == ["From", "To", "Direction", "Label", "Type", "Description", "Source"])
        n_el = max(0, ws_el.max_row - 1)
        n_co = max(0, ws_co.max_row - 1)
        ok = ok and n_el > 0
    return ok, n_el, n_co


def verif_convention_vague(chemin_ttl, id_vague):
    """Auto-vérification (pré-verifier-individus.py) : chaque individu (nouveau
    ou réutilisé) porte au moins une nar:deVague — un individu RÉUTILISÉ
    d'une vague antérieure garde celle de sa vague d'origine et c'est LÉGAL
    (aucune seconde annotation, cf. docstring CONVENTION DE VAGUE). Le
    contrôle porte sur le fichier complet : il ne peut pas se déclencher sur
    une réutilisation, qui ne redéclare pas l'individu."""
    g = rdflib.Graph()
    g.parse(chemin_ttl, format="turtle")
    nar_ns = rdflib.Namespace(NAR)
    sujets = {s for s, _, o in g.triples((None, rdflib.RDF.type, None))
              if isinstance(s, rdflib.URIRef) and str(s).startswith(NAR)
              and str(o) in CLASSES_INDIVIDUS}
    manquants = sorted(str(s) for s in sujets
                       if not list(g.objects(s, nar_ns.deVague)))
    cible = rdflib.Literal(id_vague, datatype=rdflib.XSD.string)
    n_annots = sum(1 for _ in g.triples((None, nar_ns.deVague, cible)))
    return (not manquants), manquants, n_annots


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(
        prog="peupler-individus.py",
        description="Peuplement additif de individus.ttl depuis une narration (Narragora).")
    ap.add_argument("narration", help="fichier markdown de la narration")
    ap.add_argument("--vague", required=True, help="identifiant de la vague, ex. 'vague 1'")
    ap.add_argument("--ttl", default=None, help="individus.ttl cible (défaut : ./individus.ttl)")
    ap.add_argument("--kumu", default=None, help="xlsx Kumu à produire (défaut : <ttl>.kumu.xlsx)")
    ap.add_argument("--fragments", default=None,
                    help="sortie --json de creer-fragments.py (registre des fragments "
                         "Zotero de la vague) — raccord Zotero-ABox")
    ap.add_argument("--dry-run", action="store_true", help="n'écrire ni ttl ni xlsx")
    ap.add_argument("--force-llm", action="store_true",
                    help="ignorer le cache LLM (P4) de la vague et rappeler le LLM")
    ap.add_argument("--sections", action="store_true",
                    help="FORCER l'extraction par sections (P5) quel que soit "
                         f"le seuil (défaut : automatique au-delà de "
                         f"{SEUIL_SECTIONS} caractères)")
    ap.add_argument("--gleaning", action="store_true",
                    help="relance « qu'as-tu manqué » après la passe unique "
                         "(P6) — ignorée en mode sections (avertissement)")
    ap.add_argument("--json", action="store_true",
                    help="Sortir le bilan final en JSON au lieu de la prose "
                         "(l'extraction reste identique, seules les "
                         "avertissements techniques restent en prose sur "
                         "stderr/stdout au fil de l'eau)")
    args = ap.parse_args()

    chemin_ttl = args.ttl or os.path.join(os.path.dirname(os.path.abspath(args.narration)),
                                         "individus.ttl")
    chemin_kumu = args.kumu or re.sub(r"\.ttl$", "", chemin_ttl) + ".kumu.xlsx"
    date_jour = datetime.date.today().isoformat()

    try:
        with open(args.narration, encoding="utf-8") as f:
            narration = f.read()
    except OSError as e:
        raise SystemExit(f"ERREUR : narration illisible ({e}).")
    if not narration.strip():
        raise SystemExit("ERREUR : narration vide.")

    # Registre des fragments Zotero (--fragments) : sortie --json de
    # creer-fragments.py. Sans registre : comportement inchangé, les
    # propositions sans fragment_key restent acceptées.
    registre, ordre_registre = {}, []
    if args.fragments:
        registre, ordre_registre = charger_registre(args.fragments)
        print(f"Raccord Zotero : {len(registre)} fragment(s) du registre "
              f"({args.fragments}).")
        # décodage des chips EN MÉMOIRE : le LLM voit des marqueurs
        # [[FRAGMENT:CLE]], le fichier narration n'est jamais modifié
        avertissements_chips = []
        narration, cles_vues = decoder_chips(narration, registre, avertissements_chips)
        for a in avertissements_chips:
            print(f"AVERTISSEMENT : {a}")
        print(f"Chips décodées : {len(cles_vues)} clé(s) citée(s) dans la narration.")
    else:
        print("AVERTISSEMENT : raccord Zotero absent (pas de --fragments) : "
              "fragments et identifiants non peuplés.")

    try:
        with open(chemin_ttl, encoding="utf-8") as f:
            texte_ttl = f.read()
    except FileNotFoundError:
        texte_ttl = ""
    except OSError as e:
        raise SystemExit(f"ERREUR : ttl cible illisible ({e}).")

    marqueur = f"# =========== VAGUE {args.vague} ("
    if marqueur in texte_ttl:
        print(f"IDEMPOTENT : « {args.vague} » déjà enregistrée dans {chemin_ttl} — aucun ajout.")
        if args.dry_run:
            return
        n_ind, n_con = export_kumu(chemin_ttl, chemin_kumu)
        print(f"Export Kumu régénéré : {chemin_kumu} ({n_ind} éléments, {n_con} connexions).")
        return

    # 1) Extraction P5 : découpage en sections si la narration décodée
    #    dépasse SEUIL_SECTIONS (ou --sections) ; sinon une seule passe,
    #    comportement inchangé. Gleaning P6 : relance « qu'as-tu manqué »
    #    après la passe unique — IGNORÉ en mode sections (une relance par
    #    section serait trop cher, décision du professionnel).
    sections = None
    if args.sections or len(narration) > SEUIL_SECTIONS:
        sections = decouper_sections(narration)
        print(f"Mode sections (P5) : {len(sections)} section(s) "
              f"(narration décodée de {len(narration)} caractères"
              + (f", seuil {SEUIL_SECTIONS} dépassé" if len(narration) > SEUIL_SECTIONS
                 else "")
              + (", --sections" if args.sections and len(narration) <= SEUIL_SECTIONS
                 else "") + ").")
    else:
        print(f"Passe unique (P5) : narration décodée de {len(narration)} "
              f"caractères, sous le seuil de {SEUIL_SECTIONS} — une seule "
              f"passe LLM.")
    gleaning_actif = bool(args.gleaning)
    if args.gleaning and sections is not None:
        gleaning_actif = False
        print("AVERTISSEMENT : --gleaning IGNORÉ en mode sections (P5) — une "
              "relance de complément par section serait trop cher "
              "(décision tranchée par le professionnel).")

    n_appels_llm = 0
    avertissements = []  # collectés dès l'extraction (normaliser/P5/P6)

    def appel_principal(texte):
        """Une passe LLM principale (comptée au bilan)."""
        nonlocal n_appels_llm, duree, usage
        print(f"Appel {MODELE} sur {ENDPOINT} …")
        contenu_i, duree_i, usage_i = appeler_llm(texte, cle, registre=registre)
        n_appels_llm += 1
        duree, usage = duree_i, usage_i
        print(f"LLM : {duree_i:.1f} s, usage="
              f"{usage_i.get('prompt_tokens', '?')}+"
              f"{usage_i.get('completion_tokens', '?')} tokens")
        return contenu_i

    contenu, duree, usage = None, None, {}
    chemin_cache = chemin_cache_llm(chemin_ttl, args.vague)
    bruts_sections = None  # mode sections (P5) : JSON bruts, par section
    if sections is None:
        # ---- passe unique : cache P4 d'un seul JSON brut (inchangé) ----
        if args.force_llm:
            print(f"Cache LLM {chemin_cache} IGNORÉ (--force-llm) — rappel du LLM.")
        else:
            contenu = lire_cache_llm(chemin_ttl, args.vague)
            if contenu is not None:
                print(f"Cache LLM réutilisé : {chemin_cache} "
                      f"({len(contenu)} caractères, aucun appel réseau, "
                      f"aucune lecture de clé).")
        if contenu is None:
            cle = lire_cle_api()
            contenu = appel_principal(narration)
            chemin_cache = ecrire_cache_llm(chemin_ttl, args.vague, contenu)
            print(f"Cache LLM écrit : {chemin_cache}")
    else:
        # ---- mode sections : cache P4 = CONCATÉNATION des JSON bruts ----
        if args.force_llm:
            print(f"Cache LLM {chemin_cache} IGNORÉ (--force-llm) — rappel du LLM par section.")
        else:
            cache_sections = lire_cache_llm(chemin_ttl, args.vague)
            if cache_sections is not None:
                bruts_sections = decouper_cache_sections(cache_sections)
                if bruts_sections is not None and len(bruts_sections) == len(sections):
                    print(f"Cache LLM réutilisé (mode sections) : {chemin_cache} "
                          f"({len(bruts_sections)} sections, aucun appel réseau, "
                          f"aucune lecture de clé).")
                else:
                    bruts_sections = None
                    print(f"AVERTISSEMENT : cache LLM {chemin_cache} inadapté au "
                          f"découpage courant ({len(sections)} sections "
                          f"attendues) — purge et rappel du LLM par section.")
                    os.remove(chemin_cache)
        if bruts_sections is None:
            cle = lire_cle_api()
            bruts_sections = []
            for i, (titre, texte_section) in enumerate(sections, 1):
                print(f"Section {i}/{len(sections)}"
                      + (f" « {titre} »" if titre else " (ouverture)")
                      + " :")
                brut_i = appel_principal(message_section(titre, texte_section))
                bruts_sections.append(brut_i)
            contenu = SEPARATEUR_SECTIONS.join(bruts_sections)
            chemin_cache = ecrire_cache_llm(chemin_ttl, args.vague, contenu)
            print(f"Cache LLM écrit (concaténation de {len(bruts_sections)} "
                  f"sections) : {chemin_cache}")

    # 2) Validation / normalisation (aucune classe git, que du vocabulaire autorisé)
    def valider_json(brut, etiquette, git_fatal=False):
        """extraire_json + garde anti-git: ; ValueError (git_fatal=False,
        purge/rappel possibles en amont) ou SystemExit si invalide."""
        data_i, brut_i = extraire_json(brut)
        if re.search(r"\bgit:", brut_i):
            if git_fatal:
                raise SystemExit(f"ERREUR : le JSON LLM ({etiquette}) mentionne "
                                 f"des classes git: (interdit).")
            raise ValueError(f"le JSON LLM ({etiquette}) mentionne des "
                             f"classes git: (interdit).")
        return data_i

    def brut_de_section(s):
        """Une section du cache peut être un objet déjà parsé (cache relu)
        ou une chaîne brute (réponse LLM fraîche) : extraire_json attend
        une chaîne."""
        return s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)

    if sections is None:
        try:
            data = valider_json(contenu, "passe unique")
        except (ValueError, json.JSONDecodeError) as e:
            # cache corrompu/tronqué (P4) : purge et UN SEUL rappel du LLM —
            # le cache ne doit jamais bloquer l'exécution. Le contenu frais
            # écrase le cache ; un contenu frais lui-même invalide arrête.
            if os.path.isfile(chemin_cache) and not args.force_llm \
                    and duree is None:
                os.remove(chemin_cache)
                print(f"AVERTISSEMENT : cache LLM {chemin_cache} invalide "
                      f"({e}) — purge et rappel du LLM.")
                cle = lire_cle_api()
                contenu = appel_principal(narration)
                chemin_cache = ecrire_cache_llm(chemin_ttl, args.vague, contenu)
                print(f"Cache LLM écrit : {chemin_cache}")
                data = valider_json(contenu, "passe unique", git_fatal=True)
            else:
                if os.path.isfile(chemin_cache) and args.force_llm:
                    os.remove(chemin_cache)
                    print(f"AVERTISSEMENT : réponse LLM fraîche invalide ({e}) — "
                          f"cache {chemin_cache} purgé, exécution arrêtée.")
                raise SystemExit(f"ERREUR : JSON LLM non parsable ({e}).")
        donnees_liste = [normaliser(data, avertissements)]
    else:
        # cache lu (objets déjà parsés) ou JSON bruts fraîchement reçus :
        # validation section par section, assemblage P5, PUIS la fusion P1
        # (en aval) dédoublonne les entités multi-sections.
        if bruts_sections is None:  # cache relu : re-découper SANS rappeler
            bruts_sections = decouper_cache_sections(contenu) or []
        try:
            donnees_liste = [normaliser(
                valider_json(brut_de_section(s), f"section {i + 1}"),
                avertissements) for i, s in enumerate(bruts_sections)]
        except (ValueError, json.JSONDecodeError) as e:
            if os.path.isfile(chemin_cache) and not args.force_llm \
                    and n_appels_llm == 0:
                os.remove(chemin_cache)
                print(f"AVERTISSEMENT : cache LLM {chemin_cache} invalide "
                      f"en mode sections ({e}) — purge et rappel du LLM "
                      f"par section.")
                cle = lire_cle_api()
                bruts_sections = []
                for i, (titre, texte_section) in enumerate(sections, 1):
                    print(f"Section {i}/{len(sections)}"
                          + (f" « {titre} »" if titre else " (ouverture)")
                          + " :")
                    brut_i = appel_principal(message_section(titre, texte_section))
                    bruts_sections.append(brut_i)
                contenu = SEPARATEUR_SECTIONS.join(bruts_sections)
                chemin_cache = ecrire_cache_llm(chemin_ttl, args.vague, contenu)
                print(f"Cache LLM écrit (concaténation de {len(bruts_sections)} "
                      f"sections) : {chemin_cache}")
                donnees_liste = [normaliser(
                    valider_json(brut_de_section(s), f"section {i + 1}",
                                  git_fatal=True), avertissements)
                    for i, s in enumerate(bruts_sections)]
            else:
                raise SystemExit(f"ERREUR : JSON LLM non parsable ({e}).")
    donnees = assembler_extractions(donnees_liste)

    # -- Gleaning (P6) : relance unique « qu'as-tu manqué », passe unique
    #    uniquement ; réponse CONCATÉNÉE au principal AVANT la fusion P1 ;
    #    jamais cachée (elle se repaye à chaque --gleaning).
    if gleaning_actif:
        print("Gleaning (P6) : relance « qu'as-tu manqué » …")
        contenu_g, duree_g, usage_g = appeler_gleaning(
            narration, lire_cle_api(), donnees, avertissements)
        if contenu_g is not None:
            n_appels_llm += 1
            print(f"Gleaning : {duree_g:.1f} s, usage="
                  f"{usage_g.get('prompt_tokens', '?')}+"
                  f"{usage_g.get('completion_tokens', '?')} tokens")
            data_g = valider_json(contenu_g, "gleaning")
            donnees_g = normaliser(data_g, avertissements)
            donnees = assembler_extractions([donnees, donnees_g])
            print(f"Gleaning : complément assemblé "
                  f"({len(donnees_g['acteurs'])} acteurs, "
                  f"{len(donnees_g['lieux'])} lieux, "
                  f"{len(donnees_g['inscriptions'])} inscriptions, "
                  f"{len(donnees_g['evenements'])} événements, "
                  f"{len(donnees_g['propositions'])} propositions) — "
                  f"la fusion P1 dédoublonne avec la passe principale.")
    # Fusion intra-extraction (P1) AVANT la résolution des IRI : deux entités
    # de la même vague partageant slugify(label) sont un seul individu.
    fusions = []
    fusionner_intra(donnees, avertissements, fusions)
    # Rapprochement inter-vagues (P7) : slugify(rdfs:label) -> IRI chargé
    # depuis l'ABox existant (parse rdflib, pas un regex de lignes).
    rapprochement = charger_rapprochement(texte_ttl)
    # Suspects de quasi-doublons (P3) : balayage difflib des labels contre
    # l'ABox existant, APRÈS la fusion P1 et AVANT l'allocation —
    # avertissements d'information uniquement, jamais de fusion.
    n_suspects = suspects_quasi_doublons(donnees, rapprochement[0], avertissements)
    reutilisations = []
    espace = EspaceSlugs(iris_existants(texte_ttl), args.vague, avertissements)
    donnees, _ = resoudre(donnees, espace, avertissements,
                          registre=registre, ordre_registre=ordre_registre,
                          rapprochement=rapprochement, fusions=fusions,
                          reutilisations=reutilisations)
    for a in avertissements:
        print(f"AVERTISSEMENT : {a}")
    for f in fusions:
        print(f"FUSION (intra-extraction) : {f}")
    if reutilisations:
        n_enrichies = sum(1 for r in reutilisations if r["enrichie"])
        print(f"Rapprochement inter-vagues : {len(reutilisations)} "
              f"réutilisation(s) d'IRI ({n_enrichies} enrichie(s) d'une note) :")
        for r in reutilisations:
            print(f"  - {r['categorie']} « {r['label']} » -> nar:{r['iri']}"
                  + (" (note appendée)" if r["enrichie"] else ""))
    else:
        print("Rapprochement inter-vagues : aucune réutilisation d'IRI.")
    print(f"Suspects de quasi-doublons (P3) : {n_suspects} "
          f"avertissement(s) émis(s) — à vérifier dans Kumu."
          if n_suspects else
          "Suspects de quasi-doublons (P3) : aucun.")
    n_sources = (len(donnees["acteurs"]) + len(donnees["lieux"])
                 + len(donnees["inscriptions"]) + len(donnees["evenements"])
                 + len(donnees["propositions"]))
    print(f"Extraction : {len(donnees['acteurs'])} acteurs, {len(donnees['lieux'])} lieux, "
          f"{len(donnees['inscriptions'])} inscriptions, {len(donnees['evenements'])} événements, "
          f"{len(donnees['propositions'])} propositions.")
    # Coût affiché (P5/P6) : nombre de sections et nombre d'appels LLM.
    bilan = {
        "sections": (len(sections) if sections is not None else None),
        "appels_llm": n_appels_llm,
        "gleaning": ("ignore_mode_sections" if args.gleaning and sections is not None
                     else ("actif" if gleaning_actif else None)),
        "acteurs": len(donnees["acteurs"]),
        "lieux": len(donnees["lieux"]),
        "inscriptions": len(donnees["inscriptions"]),
        "evenements": len(donnees["evenements"]),
        "propositions": len(donnees["propositions"]),
        "fusions": len(fusions),
        "reutilisations": len(reutilisations),
        "suspects_quasi_doublons": n_suspects,
    }
    if not args.json:
        print(f"Bilan extraction : "
              + (f"{len(sections)} sections (P5), " if sections is not None
                 else "passe unique, ")
              + f"{n_appels_llm} appel(s) LLM"
              + (", gleaning (P6) ignoré en mode sections"
                 if args.gleaning and sections is not None else
                 (", gleaning (P6) actif" if gleaning_actif else "")) + ".")
    if n_sources == 0:
        raise SystemExit("ERREUR : rien d'exploitable extrait de la narration.")

    # 3) Émission du bloc (préfixes manquants seulement, aucune écriture avant validation)
    bloc = emettre_bloc(donnees, args.vague, args.narration, date_jour,
                        declarer_devague=("nar:deVague a owl:AnnotationProperty" not in texte_ttl))
    entete = ""
    if "@prefix :" not in texte_ttl:
        entete = ("\n@prefix : <https://dlnarratives.eu/ontology#> .   "
                  "# module NOnt local (préfixe vide, cf. narrative-ontology.ttl)\n")
    essai = texte_ttl + entete + bloc
    g_test = rdflib.Graph()
    g_test.parse(data=essai, format="turtle", publicID=NAR)  # validation syntaxique AVANT écriture
    n_tripl = len(g_test)
    if args.dry_run:
        if args.json:
            print(json.dumps({**bilan, "dry_run": True,
                              "lignes_blocl": len(bloc.splitlines()),
                              "triplets_cumules": n_tripl,
                              "note": "bloc validé (syntaxe TTL OK), rien n'a été écrit."},
                             ensure_ascii=False))
        else:
            print(f"DRY-RUN : bloc de {len(bloc.splitlines())} lignes validé (syntaxe TTL OK, {n_tripl} triplets cumulés), rien n'a été écrit.")
        return

    # 4) Append strictement additif
    if not texte_ttl.endswith("\n"):
        bloc = "\n" + bloc
    with open(chemin_ttl, "a", encoding="utf-8") as f:
        f.write(entete + bloc)
    if args.json:
        print(json.dumps({**bilan, "appended": True, "ttl": chemin_ttl,
                          "lignes_ajoutees": len((entete + bloc).splitlines())},
                         ensure_ascii=False))
    else:
        print(f"APPEND : {chemin_ttl} (+{len((entete + bloc).splitlines())} lignes, mode additif pur).")

    # 5) Auto-vérifications : convention de vague + export Kumu équivalent
    ok_vague, manquants, n_annots = verif_convention_vague(chemin_ttl, args.vague)
    if ok_vague:
        print(f"Convention de vague OK : {n_annots} individus portent nar:deVague « {args.vague} ».")
    else:
        print(f"ATTENTION : individus sans nar:deVague : {manquants}")
    n_ind, n_con = export_kumu(chemin_ttl, chemin_kumu)
    ok_x, n_el, n_co = verifier_kumu(chemin_kumu)
    print(f"Export Kumu : {chemin_kumu} — {n_el} éléments / {n_co} connexions "
          f"(ttl : {n_ind} individus / {n_con} triplets objets entre individus).")
    if not (ok_x and n_el == n_ind and n_co == n_con):
        raise SystemExit("ERREUR : l'export Kumu n'est pas équivalent au ttl.")
    print("Équivalence Kumu vérifiée (relecture openpyxl : deux feuilles, lignes conformes).")


if __name__ == "__main__":
    main()
