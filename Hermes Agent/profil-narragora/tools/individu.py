#!/usr/bin/env python3
"""individu.py : individus d'une vague (Narragora) depuis les assertions —
extraction, registration, kumu (export, import, evaluation), fusion, evaluation.

individus.ttl est le fichier de l'agent, référence canonique, déposé en git :
UN SEUL item Zotero (le fichier joint) contenant de nombreux items internes,
géré exclusivement par l'agent — l'humain ne le touche pas, il ne peut que
supprimer des items Zotero (assertions, chunks), l'agent reconstruit.

Chaîne unique : individu → assertion sourcée → chunk → corpus final. La chaîne
vit dans l'ABox : un individu est relié à un nœud :Proposition (NOnt, le terme
ontologique de l'assertion : :propSubject / :propObject), la proposition porte
:hasChunk vers un nar:chunk-<clé> (:TextChunk, P190 citation, P106i vers
l'inscription E73, P48 vers un E42 d'URI Zotéro) ; l'inscription vit dans le
corpus final. PLUS AUCUN LIEN DIRECT individu-chunk : le TextChunk « Narration
source » de l'ancien peuplement n'est plus émis.

SOUS-COMMANDES
  extraction   des assertions vers les individus : même logique que
               peupler-individus.py (chargé par chemin, jamais modifié) — les
               assertions de assertion.json forment le texte soumis au modèle
               (« [[CHUNK:CLÉ]] texte », table des chunks en tête), le registre
               des chunks est chunk.json ; normalisation, fusion intra-extraction
               (P1), rapprochement inter-vagues (P7), résolution des IRI inclus.
  registration  écrire individus.ttl : bloc de vague appendé (mode additif,
               validation TTL avant écriture, idempotence par bandeau de vague).
  kumu         export (format existant : feuilles Elements + Connections, tout
               individu non traçable EXCLU), import (différences import-kumu.xlsx
               ↔ export-kumu.xlsx : ajouts appendés, corrections de description
               appliquées, retraits signalés jamais appliqués), evaluation
               (équivalence ttl ↔ export, individus importés non traçables listés).
  fusion        logique proche de l'actuel : au niveau du ttl, un individu B est
               absorbé par A (labels et types de A conservés, notes de B
               ajoutées si absentes, toutes les références à B re-pointées sur A).
  evaluation    contrôle de traçabilité : chaîne individu → assertion sourcée →
               chunk → item corpus complet ; supprime automatiquement tout
               individu dont aucune assertion n'est sourcée (l'ossature — période
               de vague, rôles, participations, récit, propositions, chunks,
               identifiants — n'est jamais supprimée ; les inscriptions visées par
               un chunk d'une assertion sourcée sont conservées). --dry-run liste
               sans écrire.

ORDRE DE FABRICATION (ordre humain) :
  assertion extraction → chunk localisation → chunk extraction → chunk
  registration → assertion registration → individu extraction → individu
  registration → individu kumu export

PIPELINE OBLIGATOIRE (ordre machine, à chaque vague) :
  chunk evaluation → assertion evaluation → individu evaluation → individu
  kumu evaluation
Le tag « non-sourcée » n'est posé qu'après un passage réel de chunk
localisation (évitée ainsi la suppression prématurée d'individus entre
l'enregistrement de l'assertion et son sourcement).

Interpréteur cible : ~/miniconda3/envs/sna-docs/bin/python (rdflib + openpyxl).
Usage :
  python3 individu.py extraction --vague "vague 2" [--ttl ABox/individus.ttl]
  python3 individu.py registration --vague "vague 2"
  python3 individu.py kumu export|import|evaluation --vague "vague 2" [--kumu import-kumu.xlsx] [--export export-kumu.xlsx]
  python3 individu.py fusion --a nar:x --b nar:y
  python3 individu.py evaluation [--dry-run]
Codes de sortie : 0 réussite, 1 échec, 2 erreur d'usage.
"""
import argparse
import datetime
import importlib.util
import json
import os
import re
import sys

CHEMIN_OUTILS = os.path.dirname(os.path.abspath(__file__))
if CHEMIN_OUTILS not in sys.path:
    sys.path.insert(0, CHEMIN_OUTILS)

from chunk import lire_json, normaliser  # noqa: E402

NAR = "https://konsilion.github.io/narragora-ontologie/abox#"
NONT = "https://dlnarratives.eu/ontology#"
CRM = "http://www.cidoc-crm.org/cidoc-crm/"
CRMDIG = "http://www.cidoc-crm.org/extensions/crmdig/"
RDFS = "http://www.w3.org/2000/01/rdf-schema#"
MARQUEUR_VAGUE = "# =========== VAGUE %s ("
SCRATCH = os.path.join(os.path.expanduser("~"), ".hermes", "cache", "scratch", "individu")

# Classes du terrain soumises au contrôle de traçabilité
CLASSES_TERRAIN = {CRM + c for c in ("E21_Person", "E74_Group", "E39_Actor", "E53_Place",
                                     "E52_Time-Span", "E4_Period", "E5_Event",
                                     "E73_Information_Object")} | {
    CRMDIG + "D1_Digital_Object", NONT + "Event"}
# Ossature de l'enquête : jamais supprimée
CLASSES_OSSATURE = {NONT + c for c in ("ActorWithRole", "Role", "Narrative", "Proposition",
                                       "MediaChunk", "TextChunk", "ImageChunk", "AudioChunk",
                                       "VideoChunk")} | {CRM + "E42_Identifier"}
# Type Kumu → classe (reverse du mapping de peupler-individus.py)
TYPE_VERS_CLASSE = {
    "Personne": CRM + "E21_Person", "Organisation": CRM + "E74_Group",
    "Lieu": CRM + "E53_Place", "Période": CRM + "E4_Period", "Document": CRM + "E73_Information_Object",
    "Récit": NONT + "Narrative", "Événement": NONT + "Event", "Proposition": NONT + "Proposition",
    "Participation": NONT + "ActorWithRole", "Rôle": NONT + "Role", "Chunk": NONT + "TextChunk",
}
PREFIXES = {"crm": CRM, "crmdig": CRMDIG, "": NONT, "nar": NAR, "rdfs": RDFS,
            "owl": "http://www.w3.org/2002/07/owl#", "xsd": "http://www.w3.org/2001/XMLSchema#",
            "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
            "thsna": "http://example.org/sna-ant/thesaurus/sna-ant#",
            "thnar": "http://example.org/sna-ant/thesaurus/narratif#"}


# --------------------------------------------------------------------------- #
# Chargements paresseux (rdflib, openpyxl, peupler-individus.py par chemin)
# --------------------------------------------------------------------------- #
def charger_peupler():
    """Module peupler-individus.py chargé par chemin (le fichier n'est jamais modifié)."""
    chemin = os.path.join(CHEMIN_OUTILS, "peupler-individus.py")
    spec = importlib.util.spec_from_file_location("peupler_individus", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rdflib_():
    """Module rdflib (import paresseux : la logique pure reste testable sans lui)."""
    try:
        import rdflib
    except ImportError:
        raise SystemExit("ERREUR : rdflib absent — interpréteur cible ~/miniconda3/envs/sna-docs/bin/python.")
    return rdflib


def chemin_ttl_defaut():
    """ABox/individus.ttl du dépôt (recherché en remontant depuis tools/), sinon ./individus.ttl."""
    dossier = CHEMIN_OUTILS
    for _ in range(6):
        candidat = os.path.join(dossier, "ABox", "individus.ttl")
        if os.path.isfile(candidat):
            return candidat
        dossier = os.path.dirname(dossier)
    return os.path.join(os.getcwd(), "individus.ttl")


def lire_ttl_texte(chemin):
    try:
        with open(chemin, encoding="utf-8") as fic:
            return fic.read()
    except FileNotFoundError:
        return ""


def charger_graphe(texte_ou_chemin):
    """Graphe rdflib d'un texte TTL ou d'un fichier (publicID = espace nar:)."""
    rdflib = rdflib_()
    g = rdflib.Graph()
    if "\n" in str(texte_ou_chemin) or not os.path.isfile(str(texte_ou_chemin)):
        g.parse(data=str(texte_ou_chemin), format="turtle", publicID=NAR)
    else:
        g.parse(texte_ou_chemin, format="turtle", publicID=NAR)
    return g


def lier_prefixes(g):
    """Lie les préfixes du projet pour une sérialisation lisible."""
    for prefixe, base in PREFIXES.items():
        g.bind(prefixe, base)
    g.bind("thsna", "http://example.org/sna-ant/thesaurus/sna-ant#")
    g.bind("thnar", "http://example.org/sna-ant/thesaurus/narratif#")


def ecrire_graphe(g, chemin):
    """Sérialise le graphe en Turtle (préfixes liés)."""
    lier_prefixes(g)
    g.serialize(destination=chemin, format="turtle")


# --------------------------------------------------------------------------- #
# Logique pure : entrées de l'extraction
# --------------------------------------------------------------------------- #
def registre_depuis_chunks(chunks):
    """Registre au format attendu par resoudre : {chunk_key: assertion du registre}."""
    registre, ordre = {}, []
    for chunk in chunks:
        cle = (chunk.get("chunk_key") or "").strip()
        if cle and cle not in registre and chunk.get("statut") in ("cree", "deja_present", "deja_ancre"):
            registre[cle] = chunk
            ordre.append(cle)
    return registre, ordre


def texte_assertions(assertions, registre):
    """Texte soumis au modèle : table des chunks cités, puis une ligne par assertion."""
    lignes = ["Table des chunks cités ci-dessous (clé du marqueur -> titre EXACT de l'inscription Zotero source)."]
    for cle in sorted(registre):
        lignes.append("  [[CHUNK:%s]] -> %s" % (cle, registre[cle].get("inscription_titre") or ""))
    lignes.append("")
    for assertion in assertions:
        if assertion.get("tri") == "rejetee":
            continue
        marqueurs = " ".join("[[CHUNK:%s]]" % k for k in assertion.get("chunk_keys") or [])
        lignes.append("- %s %s" % (marqueurs, normaliser(assertion.get("texte"))))
    return "\n".join(lignes)


# --------------------------------------------------------------------------- #
# Extraction
# --------------------------------------------------------------------------- #
def extraire(args):
    """Extraction des individus depuis les assertions (logique peupler-individus.py)."""
    peupler = charger_peupler()
    assertions = lire_json(args.assertion_json, defaut=[])
    registre, ordre = registre_depuis_chunks(lire_json(args.chunk_json, defaut=[]))
    texte = texte_assertions(assertions, registre)
    if not texte.strip():
        raise SystemExit("ERREUR : aucune assertion à extraire.")
    cache = peupler.chemin_cache_llm(args.ttl, args.vague)
    contenu = None
    if not args.force_llm:
        contenu = peupler.lire_cache_llm(args.ttl, args.vague)
        if contenu is not None:
            print("Cache LLM réutilisé : %s" % cache)
    if contenu is None:
        contenu, duree, usage = peupler.appeler_llm(texte, peupler.lire_cle_api(), registre=registre)
        peupler.ecrire_cache_llm(args.ttl, args.vague, contenu)
        print("Appel LLM : %.1f s, cache écrit : %s" % (duree, cache))
    if re.search(r"\bgit:", contenu):
        raise SystemExit("ERREUR : le JSON LLM mentionne des classes git: (interdit).")
    donnees, _ = peupler.extraire_json(contenu)
    avertissements = []
    donnees = peupler.normaliser(donnees, avertissements)
    fusions, reutilisations = [], []
    peupler.fusionner_intra(donnees, avertissements, fusions)
    texte_ttl = lire_ttl_texte(args.ttl)
    rapprochement = peupler.charger_rapprochement(texte_ttl)
    peupler.suspects_quasi_doublons(donnees, rapprochement[0], avertissements)
    espace = peupler.EspaceSlugs(peupler.iris_existants(texte_ttl), args.vague, avertissements)
    donnees, _ = peupler.resoudre(donnees, espace, avertissements, registre=registre,
                                 ordre_registre=ordre, rapprochement=rapprochement,
                                 fusions=fusions, reutilisations=reutilisations)
    return donnees, {"acteurs": len(donnees["acteurs"]), "lieux": len(donnees["lieux"]),
                     "inscriptions": len(donnees["inscriptions"]), "evenements": len(donnees["evenements"]),
                     "assertions": len(donnees["propositions"]), "fusions": len(fusions),
                     "reutilisations": len(reutilisations), "avertissements": avertissements}


# --------------------------------------------------------------------------- #
# Registration
# --------------------------------------------------------------------------- #
def retirer_chunk_narration(bloc):
    """Retire le TextChunk « Narration source » et le lien :hasText du récit.

    Chaîne unique individu → assertion → chunk : plus aucun lien direct
    individu-chunk n'est émis ; le bloc de la narration source (trois
    commentaires, une déclaration) et la ligne :hasText disparaissent.
    """
    bloc = re.sub(r"\n    :hasText nar:[A-Za-z0-9_-]+ ;", "", bloc)
    bloc = re.sub(
        r"\n# -{10,}\n# Chunks \(nar:TextChunk\)\n# -{10,}\n"
        r"nar:[A-Za-z0-9_-]+ a :TextChunk ;\n(?:    [^\n]*\n)+?(?=    nar:deVague[^\n]*\.\n)",
        "\n", bloc)
    return bloc


def emettre(donnees, id_vague, chemin_source, date_jour, texte_ttl):
    """Bloc TTL de la vague (sans chunk de narration source) et en-tête de préfixes."""
    peupler = charger_peupler()
    bloc = retirer_chunk_narration(peupler.emettre_bloc(
        donnees, id_vague, chemin_source, date_jour,
        declarer_devague=("nar:deVague a owl:AnnotationProperty" not in texte_ttl)))
    bloc = bloc.replace("Fichier markdown source de la vague :", "Assertions source de la vague :")
    entete = ""
    if "@prefix :" not in texte_ttl:
        entete = "\n@prefix : <https://dlnarratives.eu/ontology#> .   # module NOnt local\n"
    return entete, bloc


def enregistrer(args, donnees=None):
    """Append du bloc de vague dans individus.ttl (validation avant écriture)."""
    texte_ttl = lire_ttl_texte(args.ttl)
    if MARQUEUR_VAGUE % args.vague in texte_ttl:
        return {"idempotent": True, "message": "vague déjà enregistrée, aucun ajout"}
    if donnees is None:
        donnees, _ = extraire(args)
    date_jour = datetime.date.today().isoformat()
    entete, bloc = emettre(donnees, args.vague, args.assertion_json, date_jour, texte_ttl)
    rdflib = rdflib_()
    g_test = rdflib.Graph()
    g_test.parse(data=texte_ttl + entete + bloc, format="turtle", publicID=NAR)
    if args.dry_run:
        return {"dry_run": True, "lignes": len(bloc.splitlines()), "triplets": len(g_test)}
    if texte_ttl and not texte_ttl.endswith("\n"):
        entete = "\n" + entete
    with open(args.ttl, "a", encoding="utf-8") as fic:
        fic.write(entete + bloc)
    return {"append": True, "ttl": args.ttl, "lignes": len((entete + bloc).splitlines()),
            "triplets": len(g_test)}


# --------------------------------------------------------------------------- #
# Traçabilité (chaîne individu → assertion sourcée → chunk → corpus final)
# --------------------------------------------------------------------------- #
def assertions_sourcees(g):
    """:Proposition sourcées : :hasChunk → :TextChunk → P106i → E73/D1 → P48 → E42 (P190 uri Zotéro)."""
    rdflib = rdflib_()
    has_chunk, p106i, p48, p190 = (rdflib.URIRef(NONT + "hasChunk"), rdflib.URIRef(CRM + "P106i_forms_part_of"),
                                   rdflib.URIRef(CRM + "P48_has_preferred_identifier"),
                                   rdflib.URIRef(CRM + "P190_has_symbolic_content"))
    inscriptions = {rdflib.URIRef(CRM + "E73_Information_Object"), rdflib.URIRef(CRMDIG + "D1_Digital_Object")}
    sourcees = set()
    for prop in g.subjects(rdflib.RDF.type, rdflib.URIRef(NONT + "Proposition")):
        for chunk in g.objects(prop, has_chunk):
            for e in g.objects(chunk, p48):
                if not any(str(u).startswith("uri http://zotero.org/") for u in g.objects(e, p190)):
                    continue
                for inscription in g.objects(chunk, p106i):
                    if set(g.objects(inscription, rdflib.RDF.type)) & inscriptions:
                        sourcees.add(prop)
    return sourcees


def est_ossature(iri, types):
    """IRI d'ossature : classe d'ossature, période de vague ou rôle réifié."""
    local = str(iri)[len(NAR):] if str(iri).startswith(NAR) else ""
    return bool({str(t) for t in types} & CLASSES_OSSATURE) or local.startswith("vague") or local.startswith("role-")


def non_traceables(g):
    """(individus du terrain sans assertion sourcée, détail {iri: raisons})."""
    rdflib = rdflib_()
    prop_s, prop_o = rdflib.URIRef(NONT + "propSubject"), rdflib.URIRef(NONT + "propObject")
    has_chunk, p106i = rdflib.URIRef(NONT + "hasChunk"), rdflib.URIRef(CRM + "P106i_forms_part_of")
    sourcees = assertions_sourcees(g)
    references, inscriptions_vivantes = set(), set()
    for prop in sourcees:
        references |= set(g.objects(prop, prop_s)) | set(g.objects(prop, prop_o))
        for chunk in g.objects(prop, has_chunk):
            inscriptions_vivantes |= set(g.objects(chunk, p106i))
    sans, detail = set(), {}
    for sujet, _, classe in g.triples((None, rdflib.RDF.type, None)):
        if not str(sujet).startswith(NAR) or str(classe) not in CLASSES_TERRAIN:
            continue
        if est_ossature(sujet, set(g.objects(sujet, rdflib.RDF.type))):
            continue
        if sujet in references or sujet in inscriptions_vivantes:
            continue
        sans.add(sujet)
        detail[str(sujet)] = ("aucune assertion sourcée ne la référence (%d assertion(s) sourcée(s) dans le fichier)"
                              % len(sourcees))
    return sans, detail


def retirer_orphelins(g):
    """Retire les nœuds d'ossature devenus sans référence entrante (participations, spans, rôles)
    et les participations dont l'acteur a disparu."""
    rdflib = rdflib_()
    candidates = {NONT + "ActorWithRole", NONT + "Role", CRM + "E52_Time-Span"}
    has_subject = rdflib.URIRef(NONT + "hasSubject")
    while True:
        orphelins = set()
        for classe in candidates:
            for nœud in g.subjects(rdflib.RDF.type, rdflib.URIRef(classe)):
                sans_entree = not any(g.triples((None, None, nœud)))
                sans_acteur = classe == NONT + "ActorWithRole" and not any(g.triples((nœud, has_subject, None)))
                if sans_entree or sans_acteur:
                    orphelins.add(nœud)
        if not orphelins:
            return
        for nœud in orphelins:
            for triplet in list(g.triples((nœud, None, None))) + list(g.triples((None, None, nœud))):
                g.remove(triplet)


def retirer_individus(g, iris):
    """Retire du graphe tout triplet touchant les individus, puis les orphelins d'ossature."""
    for iri in iris:
        for triplet in list(g.triples((iri, None, None))) + list(g.triples((None, None, iri))):
            g.remove(triplet)
    retirer_orphelins(g)


def evaluation(args):
    """Contrôle de traçabilité ; suppression automatique des individus non traçables."""
    g = charger_graphe(args.ttl)
    sans, detail = non_traceables(g)
    bilan = {"individus": len({s for s in g.subjects(rdflib_().RDF.type, None) if str(s).startswith(NAR)}),
            "assertions_sourcees": len(assertions_sourcees(g)),
            "non_traceables": sorted(str(s) for s in sans), "detail": detail}
    if args.dry_run or not sans:
        bilan["supprimes"] = 0 if not sans else None
        return bilan
    retirer_individus(g, sans)
    ecrire_graphe(g, args.ttl)
    bilan["supprimes"] = len(sans)
    return bilan


# --------------------------------------------------------------------------- #
# Fusion (niveau ttl)
# --------------------------------------------------------------------------- #
def fusionner_individus(g, iri_a, iri_b):
    """Absorbe B dans A : références re-pointées, notes de B ajoutées, types de A conservés."""
    rdflib = rdflib_()
    a, b = rdflib.URIRef(iri_a if str(iri_a).startswith("http") else NAR + iri_a), \
        rdflib.URIRef(iri_b if str(iri_b).startswith("http") else NAR + iri_b)
    rapport = {"a": str(a), "b": str(b), "avertissements": [], "references": 0, "notes": 0}
    types_a, types_b = set(g.objects(a, rdflib.RDF.type)), set(g.objects(b, rdflib.RDF.type))
    if types_a and types_b and types_a != types_b:
        rapport["avertissements"].append("types divergents (%s / %s) : ceux de A sont conservés"
                                         % (sorted(types_a), sorted(types_b)))
    for _, predicat, objet in list(g.triples((b, None, None))):
        if predicat == rdflib.RDF.type:
            continue
        if (a, predicat, objet) not in g:
            g.add((a, predicat, objet))
            if predicat in (rdflib.RDFS.comment, rdflib.URIRef(CRM + "P3_has_note")):
                rapport["notes"] += 1
    for sujet, predicat, objet in list(g.triples((None, None, b))):
        g.remove((sujet, predicat, objet))
        if (sujet, predicat, a) not in g and sujet != a:
            g.add((sujet, predicat, a))
            rapport["references"] += 1
    for triplet in list(g.triples((b, None, None))):
        g.remove(triplet)
    retirer_orphelins(g)
    return g, rapport


def fusion(args):
    """Fusion de deux individus du ttl (IRI nar: ou locales)."""
    g = charger_graphe(args.ttl)
    _, rapport = fusionner_individus(g, args.a, args.b)
    if not args.dry_run:
        ecrire_graphe(g, args.ttl)
    return rapport


# --------------------------------------------------------------------------- #
# Kumu : export, import, evaluation
# --------------------------------------------------------------------------- #
def lire_xlsx(chemin):
    """Feuilles Elements et Connections d'un classeur Kumu : liste de dicts par feuille."""
    import openpyxl
    wb = openpyxl.load_workbook(chemin)
    resultat = {}
    for feuille in ("Elements", "Connections"):
        ws = wb[feuille]
        entetes = [c.value for c in ws[1]]
        resultat[feuille] = [dict(zip(entetes, [c.value for c in ligne]))
                             for ligne in ws.iter_rows(min_row=2) if any(c.value for c in ligne)]
    return resultat


def graphe_traçable(g):
    """Sous-graphe sans les individus non traçables (export Kumu)."""
    rdflib = rdflib_()
    sans, _ = non_traceables(g)
    h = rdflib.Graph()
    for triplet in g:
        s, _, o = triplet
        if s in sans or o in sans:
            continue
        h.add(triplet)
    return h, sans


def kumu_export(args):
    """Export Kumu : format existant, individus non traçables exclus."""
    peupler = charger_peupler()
    g = charger_graphe(args.ttl)
    h, sans = graphe_traçable(g)
    os.makedirs(SCRATCH, exist_ok=True)
    temp = os.path.join(SCRATCH, "individus-traçables.ttl")
    ecrire_graphe(h, temp)
    n_ind, n_con = peupler.export_kumu(temp, args.kumu)
    ok, n_el, n_co = peupler.verifier_kumu(args.kumu)
    return {"xlsx": args.kumu, "elements": n_el, "connexions": n_co,
            "exclus": len(sans), "equivalent": bool(ok and n_el == n_ind and n_co == n_con)}


def iri_pour_label(g, label):
    """IRI nar: d'un individu par son rdfs:label exact (None si absent ou ambigu)."""
    rdflib = rdflib_()
    candidats = ({s for s in g.subjects(rdflib.RDFS.label, rdflib.Literal(label))}
                 | {s for s in g.subjects(rdflib.RDFS.label, rdflib.Literal(label, lang="fr"))})
    return next(iter(candidats)) if len(candidats) == 1 else None


def resoudre_predicat(nom):
    """IRI d'un prédicat depuis son nom court Kumu (crm:P7_took_place_at, :hasEntity…)."""
    if not nom:
        return None
    if nom.startswith(":"):
        return NONT + nom[1:]
    prefixe, _, local = nom.partition(":")
    return PREFIXES.get(prefixe, "") + local if prefixe in PREFIXES else None


def prefixes_manquants(texte_ttl, prefixes):
    """Déclarations @prefix absentes du fichier pour les préfixes utilisés par un bloc appendé."""
    lignes = []
    for prefixe in prefixes:
        base = PREFIXES[prefixe]
        if ("@prefix %s: <%s>" % (prefixe, base)) not in texte_ttl and ("@prefix %s:<%s>" % (prefixe, base)) not in texte_ttl:
            lignes.append("@prefix %s: <%s> ." % (prefixe, base))
    return ("\n".join(lignes) + "\n") if lignes else ""


def bloc_kumu(nouveaux, connexions, id_vague, texte_ttl=""):
    """Bloc TTL des ajouts issus du retour Kumu (append), préfixes manquants déclarés."""
    lignes = ["", prefixes_manquants(texte_ttl, ("nar", "rdfs", "crm", "xsd", "thsna")).rstrip(),
              MARQUEUR_VAGUE % id_vague + "retour Kumu)",
              "# Individus et relations saisis dans Kumu, importés par individu.py"]
    for element in nouveaux:
        iri, type_kumu = element["_iri"], element["Type"]
        lignes.append("%s a <%s> ;" % (iri, TYPE_VERS_CLASSE[type_kumu]))
        lignes.append('    rdfs:label "%s"@fr ;' % element["Label"].replace('"', '\\"'))
        if element.get("Tags"):
            for tag in str(element["Tags"]).split(","):
                if tag.strip():
                    lignes.append("    crm:P2_has_type thsna:%s ;" % tag.strip())
        if element.get("Description"):
            lignes.append('    rdfs:comment "%s"@fr ;' % str(element["Description"]).replace('"', '\\"'))
        lignes.append('    nar:deVague "%s"^^xsd:string .' % id_vague)
    for c in connexions:
        lignes.append("%s %s %s ." % (c["_from"], c["_predicat"], c["_to"]))
    return "\n".join(lignes) + "\n"


def ttl_escape(s):
    """Échappement TTL selon le style maison (commun/abox_git.py) + aplatissement."""
    s = (s or "").replace("\\", "\\\\").replace('"', '\\"')
    return re.sub(r"\s+", " ", s).strip()


def remplacer_commentaire(texte_ttl, ancien, nouveau):
    """Remplace, dans le texte du ttl, le premier rdfs:comment égal à « ancien » par « nouveau ».

    Correction ciblée : le reste du fichier (commentaires de blocs compris)
    reste byte-identique. Renvoie (texte, appliqué).
    """
    motif = re.compile(r'(rdfs:comment\s+")%s(")' % re.escape(ttl_escape(ancien)))
    if not motif.search(texte_ttl or ""):
        return texte_ttl, False
    return motif.sub(lambda m: m.group(1) + ttl_escape(nouveau) + m.group(2), texte_ttl, count=1), True


def kumu_import(args):
    """Import : différences import-kumu.xlsx ↔ export-kumu.xlsx reportées dans individus.ttl.

    Ajouts appendés (bloc « retour Kumu ») ; corrections de description appliquées
    par remplacement ciblé du littéral rdfs:comment ; retraits signalés, jamais
    appliqués (le peuplement reste additif).
    """
    peupler = charger_peupler()
    avant, apres = lire_xlsx(args.kumu), lire_xlsx(args.export)
    g = charger_graphe(args.ttl)
    texte_ttl = lire_ttl_texte(args.ttl)
    elements_avant = {e["Label"]: e for e in avant["Elements"]}
    elements_apres = {e["Label"]: e for e in apres["Elements"]}
    rapport = {"ajouts": [], "corrections": [], "corrections_non_appliquees": [], "retraits": [],
               "connexions": [], "ignorees": []}
    nouveaux, connexions = [], []
    for label, element in elements_apres.items():
        if label in elements_avant:
            ancien = elements_avant[label].get("Description") or ""
            if (element.get("Description") or "") != ancien:
                texte_ttl, appliquee = remplacer_commentaire(texte_ttl, ancien, element["Description"] or "")
                rapport["corrections" if appliquee else "corrections_non_appliquees"].append(label)
            continue
        if element.get("Type") not in TYPE_VERS_CLASSE:
            rapport["ignorees"].append("%s (type %s)" % (label, element.get("Type")))
            continue
        base = peupler.slugify(label) or "individu"
        iri = peupler.EspaceSlugs(peupler.iris_existants(texte_ttl), args.vague).unique(base)
        element["_iri"] = "nar:%s" % iri
        nouveaux.append(element)
        rapport["ajouts"].append(label)
    connexions_avant = {(c["From"], c["To"], c.get("Label")) for c in avant["Connections"]}
    iris_nouveaux = {e["Label"]: rdflib_().URIRef(NAR + e["_iri"][4:]) for e in nouveaux}
    for c in apres["Connections"]:
        if (c["From"], c["To"], c.get("Label")) in connexions_avant:
            continue
        source = iris_nouveaux.get(c["From"]) or iri_pour_label(g, c["From"])
        cible = iris_nouveaux.get(c["To"]) or iri_pour_label(g, c["To"])
        predicat = resoudre_predicat(c.get("Label") or c.get("Type"))
        if source is None or cible is None or predicat is None:
            rapport["ignorees"].append("connexion %s — %s (%s)" % (c["From"], c["To"], c.get("Label")))
            continue
        c.update(_from="<%s>" % source, _to="<%s>" % cible, _predicat="<%s>" % predicat)
        connexions.append(c)
        rapport["connexions"].append("%s %s %s" % (source, predicat, cible))
    for label in elements_avant:
        if label not in elements_apres:
            rapport["retraits"].append(label)
    for c in connexions_avant:
        if c not in {(x["From"], x["To"], x.get("Label")) for x in apres["Connections"]}:
            rapport["retraits"].append("connexion %s — %s" % (c[0], c[1]))
    if args.dry_run or not (nouveaux or connexions or rapport["corrections"]):
        return rapport
    bloc = bloc_kumu(nouveaux, connexions, args.vague, texte_ttl)
    if nouveaux or connexions:
        if not texte_ttl.endswith("\n"):
            bloc = "\n" + bloc
        texte_ttl += bloc
    rdflib_().Graph().parse(data=texte_ttl, format="turtle", publicID=NAR)  # validation avant écriture
    with open(args.ttl, "w", encoding="utf-8") as fic:
        fic.write(texte_ttl)
    return rapport


def kumu_evaluation(args):
    """Evaluation Kumu : équivalence ttl ↔ export, individus importés non traçables."""
    peupler = charger_peupler()
    g = charger_graphe(args.ttl)
    sans, _ = non_traceables(g)
    os.makedirs(SCRATCH, exist_ok=True)
    temp = os.path.join(SCRATCH, "reexport-kumu.xlsx")
    kumu_export(argparse.Namespace(ttl=args.ttl, kumu=temp))
    refait = lire_xlsx(temp)
    reference = lire_xlsx(args.kumu) if os.path.isfile(args.kumu) else {"Elements": [], "Connections": []}
    labels_ref = {(e["Label"], e["Type"]) for e in reference["Elements"]}
    labels_refaits = {(e["Label"], e["Type"]) for e in refait["Elements"]}
    connexions_ref = {(c["From"], c["To"], c.get("Label")) for c in reference["Connections"]}
    connexions_refaites = {(c["From"], c["To"], c.get("Label")) for c in refait["Connections"]}
    return {"equivalent": bool(labels_ref == labels_refaits and connexions_ref == connexions_refaites),
            "elements_export": len(labels_refaits), "elements_import": len(labels_ref),
            "connexions_export": len(connexions_refaites), "connexions_import": len(connexions_ref),
            "non_traceables": sorted(str(s) for s in sans)}


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main(argv=None):
    """Point d'entrée : extraction, registration, kumu (export|import|evaluation), fusion, evaluation."""
    parseur = argparse.ArgumentParser(prog="individu.py", description=__doc__.split("\n")[0])
    communs = argparse.ArgumentParser(add_help=False)
    communs.add_argument("--ttl", default=chemin_ttl_defaut(), help="individus.ttl (défaut : ABox/individus.ttl du dépôt)")
    communs.add_argument("--vague", default=None, help="identifiant de la vague, ex. 'vague 2'")
    communs.add_argument("--assertion-json", default="assertion.json", help="cache des assertions")
    communs.add_argument("--chunk-json", default="chunk.json", help="cache des chunks")
    communs.add_argument("--kumu", default=None, help="xlsx Kumu d'import (défaut : <ttl>.kumu.xlsx)")
    communs.add_argument("--export", default=None, help="xlsx Kumu d'export fourni par l'enquêteur (défaut : export-kumu.xlsx à côté du ttl)")
    communs.add_argument("--force-llm", action="store_true", help="ignorer le cache LLM et rappeler le modèle")
    communs.add_argument("--dry-run", action="store_true", help="ne rien écrire")
    communs.add_argument("--json", action="store_true", help="sortie JSON pour l'agent")
    sous = parseur.add_subparsers(dest="commande", required=True)
    sous.add_parser("extraction", help="individus depuis les assertions (LLM, logique peupler-individus.py)", parents=[communs])
    sous.add_parser("registration", help="écrire individus.ttl (append du bloc de vague)", parents=[communs])
    p_k = sous.add_parser("kumu", help="export, import ou evaluation Kumu", parents=[communs])
    p_k.add_argument("action", choices=["export", "import", "evaluation"])
    p_f = sous.add_parser("fusion", help="fusionner deux individus du ttl", parents=[communs])
    p_f.add_argument("--a", required=True, help="individu conservé (IRI nar: ou locale)")
    p_f.add_argument("--b", required=True, help="individu absorbé")
    sous.add_parser("evaluation", help="traçabilité et suppression des individus sans assertion sourcée", parents=[communs])
    args = parseur.parse_args(argv)
    args.kumu = args.kumu or re.sub(r"\.ttl$", "", args.ttl) + ".kumu.xlsx"
    args.export = args.export or os.path.join(os.path.dirname(os.path.abspath(args.ttl)), "export-kumu.xlsx")
    if args.commande in ("extraction", "registration") or (args.commande == "kumu" and args.action == "import"):
        if not args.vague:
            print("--vague requis pour %s%s." % (args.commande, " " + args.action if args.commande == "kumu" else ""),
                  file=sys.stderr)
            return 2
    try:
        if args.commande == "extraction":
            donnees, bilan = extraire(args)
            if args.dry_run:
                resultat = bilan
            else:
                resultat = enregistrer(args, donnees)
                resultat.update(bilan)
        elif args.commande == "registration":
            resultat = enregistrer(args)
        elif args.commande == "kumu":
            resultat = {"export": kumu_export, "import": kumu_import, "evaluation": kumu_evaluation}[args.action](args)
        elif args.commande == "fusion":
            resultat = fusion(args)
        else:
            resultat = evaluation(args)
    except SystemExit as err:
        print(str(err), file=sys.stderr)
        return 1
    print(json.dumps(resultat, ensure_ascii=False, indent=2) if args.json else json.dumps(resultat, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
