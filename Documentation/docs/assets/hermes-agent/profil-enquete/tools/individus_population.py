#!/usr/bin/env python3
"""individus_population.py — peuplement additif de individus.ttl depuis une narration (Narragora).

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
modèle « zai-glm-5-3-flash », clé HERMES_CUSTOM_API_MISTRAL_AI_API_KEY chargée
depuis l'environnement ou ~/.hermes/.env) extrait entités et relations de la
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

CONVENTION DE VAGUE (LA convention, vérifiable par verif_individus.py)
-----------------------------------------------------------------------
Chaque exécution porte un ID de vague (--vague, ex. « vague 1 ») :
  1. un individu crm:E4_Period nar:vague<N> (N = alphanumériques de l'ID) est
     créé une seule fois, avec rdfs:label @fr ;
  2. CHAQUE nouvel individu porte l'annotation maison
     nar:deVague "<ID de vague>"^^xsd:string  (ex. nar:deVague "vague 1") ;
  3. en sus, sémantiquement légale, chaque événement/période (E5 ⊑ E4) porte
     crm:P10_falls_within nar:vague<N>.
verif_individus.py peut donc vérifier que tout individu ajouté par la vague
porte nar:deVague = l'ID exact. La propriété nar:deVague (owl:AnnotationProperty)
est déclarée une seule fois (dans le premier bloc qui l'utilise, seulement si
elle n'existe pas déjà dans le fichier — append pur).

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
    réputée enregistrée : RIEN n'est appendé (l'API n'est même pas appelée),
    l'export Kumu est simplement régénéré depuis le fichier ;
  - sinon, tout nouvel IRI entrant en collision avec un IRI existant (relu par
    balayage regex du fichier, sans le modifier) reçoit un suffixe -2, -3, …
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
    Direction = directed, Source = vague du sujet.

USAGE
-----
    python individus_population.py NARRATION.md --vague "vague 1" \
        [--ttl individus.ttl] [--kumu kumu-individus.xlsx] \
        [--fragments fragments.json] [--dry-run]

--fragments : sortie --json de creer-fragments.py (registre des fragments
Zotero de la vague) — active le raccord Zotero-ABox (fragments :TextFragment,
identifiants E42, hasFragment sur les propositions).

Interpréteur cible : ~/miniconda3/envs/sna-docs/bin/python (rdflib + openpyxl).
Aucune écriture hors du fichier ttl (append) et du fichier xlsx demandés.
"""
import argparse
import calendar
import datetime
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
MODELE = "zai-glm-5-3-flash"
ENV_CLE = "HERMES_CUSTOM_API_MISTRAL_AI_API_KEY"
FICHIER_ENV = os.path.expanduser("~/.hermes/.env")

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
    """Échappement TTL selon le style maison (git2commits.py) + aplatissement."""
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


def lire_cle_api():
    """Clé API : environnement d'abord, sinon ~/.hermes/.env (lecture seule)."""
    cle = os.environ.get(ENV_CLE, "")
    if cle:
        return cle.strip()
    if os.path.isfile(FICHIER_ENV):
        with open(FICHIER_ENV, encoding="utf-8") as f:
            for ligne in f:
                m = re.match(rf"^\s*{ENV_CLE}\s*=\s*(.+?)\s*$", ligne)
                if m:
                    return m.group(1).strip().strip("'\"")
    raise SystemExit(f"ERREUR : clé API absente ({ENV_CLE} ni environnement ni {FICHIER_ENV}).")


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
    """Garantit l'unicité des IRI nar: contre le fichier existant (append pur)."""

    def __init__(self, existants, id_vague):
        self.utilises = set(existants)
        self.id_vague = id_vague

    def unique(self, base):
        s = slugify(base)
        if not s:
            s = "individu"
        cand, i = s, 2
        while cand in self.utilises:
            cand = f"{s}-{i}"
            i += 1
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
# Résolution des slugs → IRI uniques
# --------------------------------------------------------------------------- #
def resoudre(donnees, espace, av, registre=None, ordre_registre=None):
    """Attribue un IRI unique à chaque entrée et traduit toutes les références.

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
    """
    ids = {}  # slug LLM -> IRI (sans le préfixe nar:)
    registre = registre or {}
    ordre_registre = ordre_registre or list(registre)

    def iri_de(base):
        return espace.unique(base)

    for a in donnees["acteurs"]:
        a["iri"] = ids[a["slug"]] = iri_de(a["slug"])
    for l in donnees["lieux"]:
        l["iri"] = ids[l["slug"]] = iri_de(l["slug"])
    for i in donnees["inscriptions"]:
        i["iri"] = ids[i["slug"]] = iri_de(i["slug"])
    for e in donnees["evenements"]:
        e["iri"] = ids[e["slug"]] = iri_de(e["slug"])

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
    p(f"# Généré par individus_population.py depuis {os.path.basename(chemin_narration)}")
    p(f"# (extraction LLM {MODELE}). Mode strictement additif : rien n'est réécrit ni retiré.")
    p("# Convention de vague : chaque individu ci-dessous porte nar:deVague ; les")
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
        p('    rdfs:comment "Portée par chaque individu ajouté par une vague ; valeur = l\'identifiant de vague (ex. \\"vague 1\\"). Convention de individus_population.py, vérifiable par verif_individus.py."@fr .')

    def ann():
        return f'    nar:deVague "{ttl_escape(id_vague)}"^^xsd:string'

    # --- Période de vague (E4) ---
    p("")
    p("# --- Période de la vague (E4) ---")
    p(f"nar:{donnees['iri_vague']} a crm:E4_Period ;")
    p(f'    rdfs:label "{ttl_escape(id_vague)}"@fr ;')
    p(f'    rdfs:comment "Période de saisie additive correspondant à la {ttl_escape(id_vague)} (script individus_population.py, {date_jour})."@fr ;')
    p(f'    crm:P3_has_note "{ttl_escape(note_narration)}"@fr ;')
    p(f"{ann()} .")

    # --- Acteurs (E21/E74, typage fin par « nature » ; E39 pour les hérités) ---
    acteurs = donnees["acteurs"]
    p("")
    p("# ---------------------------------------------------------------------------")
    p("# Acteurs (E21_Person / E74_Group ; E39_Actor pour les vagues antérieures)")
    p("# ---------------------------------------------------------------------------")
    for a in acteurs:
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
        if pr.get("fragment_iri"):
            # raccord Zotero : le fragment qui source l'affirmation. En sus
            # de :hasSource (décision du professionnel : plus verbeux assumé).
            p(f"    :hasFragment nar:{pr['fragment_iri']} ;")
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
    for s, pr, o in g:
        if pr == rdflib.RDF.type or not isinstance(o, rdflib.URIRef):
            continue
        if s in individus and o in individus:
            nom = nom_court(pr)
            connexions.append({"From": individus[s]["label"], "To": individus[o]["label"],
                               "Direction": "directed", "Label": nom, "Type": nom,
                               "Description": "", "Source": individus[s]["vague"]})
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
    """Auto-vérification (pré-verif_individus.py) : chaque individu porte deVague."""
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
        description="Peuplement additif de individus.ttl depuis une narration (Narragora).")
    ap.add_argument("narration", help="fichier markdown de la narration")
    ap.add_argument("--vague", required=True, help="identifiant de la vague, ex. 'vague 1'")
    ap.add_argument("--ttl", default=None, help="individus.ttl cible (défaut : ./individus.ttl)")
    ap.add_argument("--kumu", default=None, help="xlsx Kumu à produire (défaut : <ttl>.kumu.xlsx)")
    ap.add_argument("--fragments", default=None,
                    help="sortie --json de creer-fragments.py (registre des fragments "
                         "Zotero de la vague) — raccord Zotero-ABox")
    ap.add_argument("--dry-run", action="store_true", help="n'écrire ni ttl ni xlsx")
    args = ap.parse_args()

    chemin_ttl = args.ttl or os.path.join(os.path.dirname(os.path.abspath(args.narration)),
                                         "individus.ttl")
    chemin_kumu = args.kumu or re.sub(r"\.ttl$", "", chemin_ttl) + ".kumu.xlsx"
    date_jour = datetime.date.today().isoformat()

    with open(args.narration, encoding="utf-8") as f:
        narration = f.read()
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

    with open(chemin_ttl, encoding="utf-8") as f:
        texte_ttl = f.read()

    marqueur = f"# =========== VAGUE {args.vague} ("
    if marqueur in texte_ttl:
        print(f"IDEMPOTENT : « {args.vague} » déjà enregistrée dans {chemin_ttl} — aucun ajout.")
        if args.dry_run:
            return
        n_ind, n_con = export_kumu(chemin_ttl, chemin_kumu)
        print(f"Export Kumu régénéré : {chemin_kumu} ({n_ind} éléments, {n_con} connexions).")
        return

    # 1) Appel LLM
    cle = lire_cle_api()
    print(f"Appel {MODELE} sur {ENDPOINT} …")
    contenu, duree, usage = appeler_llm(narration, cle, registre=registre)
    print(f"LLM : {duree:.1f} s, usage={usage.get('prompt_tokens', '?')}+{usage.get('completion_tokens', '?')} tokens")

    # 2) Validation / normalisation (aucune classe git, que du vocabulaire autorisé)
    data, brut = extraire_json(contenu)
    if re.search(r"\bgit:", brut):
        raise SystemExit("ERREUR : le JSON LLM mentionne des classes git: (interdit).")
    avertissements = []
    donnees = normaliser(data, avertissements)
    espace = EspaceSlugs(iris_existants(texte_ttl), args.vague)
    donnees, _ = resoudre(donnees, espace, avertissements,
                          registre=registre, ordre_registre=ordre_registre)
    for a in avertissements:
        print(f"AVERTISSEMENT : {a}")
    n_sources = (len(donnees["acteurs"]) + len(donnees["lieux"])
                 + len(donnees["inscriptions"]) + len(donnees["evenements"])
                 + len(donnees["propositions"]))
    print(f"Extraction : {len(donnees['acteurs'])} acteurs, {len(donnees['lieux'])} lieux, "
          f"{len(donnees['inscriptions'])} inscriptions, {len(donnees['evenements'])} événements, "
          f"{len(donnees['propositions'])} propositions.")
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
        print(f"DRY-RUN : bloc de {len(bloc.splitlines())} lignes validé (syntaxe TTL OK, {n_tripl} triplets cumulés), rien n'a été écrit.")
        return

    # 4) Append strictement additif
    if not texte_ttl.endswith("\n"):
        bloc = "\n" + bloc
    with open(chemin_ttl, "a", encoding="utf-8") as f:
        f.write(entete + bloc)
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
