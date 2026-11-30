#!/usr/bin/env python3
"""creer-fragments.py : crée les fragments de citation d'une vague d'enquête (Narragora).

Les narrations citent des « fragments » — items Zotero dédiés, itemType
document, liés par dc:relation aux inscriptions du corpus final — au lieu
de citer les inscriptions directement. Ce script est le pivot déterministe
de la chaîne affirmation, fait, fragment, chip de citation : invoqué par la
skill d'enquête avec le JSON de faits produit par l'extraction, il crée les
fragments dans la collection Fragments de la vague, une note enfant portant
la citation exacte en blockquote et la localisation, et la relation
symétrique côté inscription.

Logique, déterministe, dans l'ordre :

  1. Validation structurelle du lot AVANT tout appel d'écriture : chaque
     fait doit porter inscription_key, citation et localisation non vides.
     Un seul fait fautif rejette le lot entier (exit 1, liste des faits
     fautifs), aucune création partielle.
  2. Pour chaque fait : GET de l'inscription, refus si introuvable (404) ou
     si elle n'appartient pas à la collection du corpus final passée par
     --corpus (paramètre obligatoire) — erreur du fait, exit 1 au bilan.
  3. Déduplication exacte : un fragment existe déjà pour le couple
     (inscription, citation identique au texte près — normalisation
     d'espaces, aucun fuzzy) dans la collection Fragments → fait
     « déjà ancré », aucun nouveau fragment, sortie idempotente.
     Approche retenue pour relire la citation d'un fragment existant :
     le champ extra du fragment porte une ligne dédiée
     « Citation Narragora : <citation exacte> » (posée à la création).
     Elle se lit dans le même GET que le balayage de numérotation, sans
     parsing HTML ni requête supplémentaire par fragment — plus robuste
     que relire la note enfant blockquote, qui reste le support de
     lecture humaine. La note enfant n'est jamais relue pour dédupliquer.
     Les fragments créés dans la même passe comptent pour la déduplication.
  4. Création : POST /items d'un document « Fragment N » — N = max des
     numéros existants de la collection + 1, jamais depuis zéro —,
     creators copiés de l'inscription, champ extra = ligne « Type
     Narragora : Document (thsna:Document) » + ligne Citation Narragora,
     date et publisher copiés si présents, collections = [Fragments],
     relations dc:relation vers l'URI de l'inscription
     (http://zotero.org/groups/<id>/items/<clé>).
  5. Relation symétrique : GET de l'inscription, ajout de la relation vers
     le fragment, PUT avec If-Unmodified-Since-Version — reproduit le
     « connexe » natif de Zotero, visible des deux côtés. Échec de ce PUT :
     avertissement non bloquant, la chaîne tient par le côté fragment.
  6. Note enfant : POST d'une note (parentItem = le fragment) dont le HTML
     porte la citation exacte en blockquote et « Localisation : … » en
     paragraphe.
  7. Vérification après création : GET du fragment (titre, type, extra,
     collection, dc:relation) et GET de sa note enfant (blockquote +
     localisation) — tout écart remonte en erreur du fait.

Aucun fait local dans ce script : groupe, collections et clé API viennent
des arguments et de l'environnement (ZOTERO_API_KEY ou --api-key), jamais
d'un chemin codé dur.

Usage :
  python3 creer-fragments.py faits.json --group <id-du-groupe> \
      --collection <clé-Fragments> --corpus <clé-corpus-final> \
      [--api-key <clé-API>] [--json]

Entrée : JSON liste plate de faits {inscription_key, citation,
localisation, fait} (l'objet {"faits": [...]} est aussi accepté).
Sortie prose par défaut : une ligne par fait (créé / déjà ancré / erreur),
puis bilan. --json : même contenu structuré, clés des fragments comprises ;
chaque resume (statuts « cree » et « deja_ancre ») porte en sus les champs
du raccord ABox, tous issus des données déjà fetchées (aucun appel API
supplémentaire) :
  - inscription_titre : data.title de l'inscription, déjà GETtée pour la
    validation du corpus ;
  - inscription_uri : http://zotero.org/groups/<id>/items/<clé-inscription>
    (fonction uri_item) ;
  - inscription_type : terme thsna: parsé de la ligne « Type Narragora :
    LIBELLE (thsna:TERME) » du champ extra de l'inscription — la valeur
    rendue est TERME, sans le préfixe thsna: (ex. « JournalArticle ») ;
    null si la ligne est absente ;
  - fragment_uri : uri_item(group, fragment_key) ;
  - fragment_titre : le titre du fragment, y compris pour « deja_ancre »
    (le titre se lit dans l'item fragment existant déjà balayé).
individus_population.py --fragments consomme cette sortie telle quelle
(raccord Zotero-ABox : identité fragment ABox / fragment Zotero par clé
Zotero, canonique CRM P48/E42).
Codes de sortie : 0 = réussite (créations ou idempotent, zéro erreur),
1 = échec (fait fautif, inscription introuvable, hors corpus final, écart
de vérification, erreur API), 2 = erreur d'usage.
"""
import argparse
import copy
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html import escape

API_BASE = "https://api.zotero.org"
TYPE_NARRAGORA_DOCUMENT = "Type Narragora : Document (thsna:Document)"
PREF_CITATION = "Citation Narragora : "
RE_TITRE_FRAGMENT = re.compile(r"^Fragment\s+(\d+)$")
RE_TYPE_NARRAGORA = re.compile(
    r"^\s*Type Narragora\s*:\s*.*?\(thsna:([A-Za-z0-9_]+)\)\s*$")
DEFAUT_TIMEOUT = 60
TENTATIVES_MAX = 4


class ErreurZotero(Exception):
    """Erreur d'appel API, message sans jamais la clé."""


def _appel_api(methode, chemin, cle_api, corps=None, version=None):
    """Un appel API Zotero, retries sur 429 selon Retry-After."""
    url = API_BASE + chemin
    entetes = {"Zotero-API-Key": cle_api, "Content-Type": "application/json"}
    if version is not None:
        entetes["If-Unmodified-Since-Version"] = str(version)
    donnees = None
    if corps is not None:
        donnees = json.dumps(corps, ensure_ascii=False).encode("utf-8")
    for tentative in range(1, TENTATIVES_MAX + 1):
        requete = urllib.request.Request(url, data=donnees, headers=entetes, method=methode)
        try:
            with urllib.request.urlopen(requete, timeout=DEFAUT_TIMEOUT) as reponse:
                corps_rep = reponse.read().decode("utf-8")
                return reponse.status, corps_rep
        except urllib.error.HTTPError as err:
            texte = err.read().decode("utf-8", errors="replace")
            if err.code == 429 and tentative < TENTATIVES_MAX:
                delai = err.headers.get("Retry-After")
                time.sleep(float(delai) if delai else 2 * tentative)
                continue
            raise ErreurZotero(
                "HTTP %d sur %s %s : %s" % (err.code, methode, chemin, texte[:300])
            ) from err
        except urllib.error.URLError as err:
            if tentative < TENTATIVES_MAX:
                time.sleep(2 * tentative)
                continue
            raise ErreurZotero("Réseau indisponible sur %s %s : %s" % (methode, chemin, err)) from err
    raise ErreurZotero("Trop de tentatives sur %s %s" % (methode, chemin))


def _json_api(methode, chemin, cle_api, corps=None, version=None):
    statut, texte = _appel_api(methode, chemin, cle_api, corps=corps, version=version)
    return statut, json.loads(texte) if texte.strip() else None


def normaliser(texte):
    """Normalisation d'espaces, la seule tolérance de la comparaison."""
    return " ".join((texte or "").split())


def relations_vers_liste(valeur):
    """dc:relation arrive en chaîne simple ou en liste selon le cardinal."""
    if not valeur:
        return []
    if isinstance(valeur, list):
        return list(valeur)
    return [valeur]


def uri_item(group_id, cle):
    return "http://zotero.org/groups/%s/items/%s" % (group_id, cle)


def lire_item(group_id, cle, cle_api):
    """GET d'un item ; None si 404."""
    try:
        _, item = _json_api("GET", "/groups/%s/items/%s" % (group_id, cle), cle_api)
        return item
    except ErreurZotero as err:
        if "HTTP 404" in str(err):
            return None
        raise


def balayer_fragments(group_id, cle_collection, cle_api):
    """Tous les items de la collection Fragments (pagination incluse)."""
    items, debut = [], 0
    while True:
        chemin = "/groups/%s/collections/%s/items?limit=100&start=%d" % (
            group_id, cle_collection, debut)
        _, page = _json_api("GET", chemin, cle_api)
        items.extend(page)
        if len(page) < 100:
            return items
        debut += 100


def citation_depuis_extra(item):
    for ligne in item["data"].get("extra", "").split("\n"):
        if ligne.startswith(PREF_CITATION):
            return ligne[len(PREF_CITATION):]
    return None


def type_narragora_depuis_extra(item):
    """Terme thsna: de la ligne « Type Narragora : LIBELLE (thsna:TERME) ».

    Renvoie TERME (sans le préfixe thsna:), ou None si la ligne est absente.
    Fonction pure, testable sans réseau.
    """
    for ligne in item["data"].get("extra", "").split("\n"):
        m = RE_TYPE_NARRAGORA.match(ligne)
        if m:
            return m.group(1)
    return None


def numero_suivant(fragments):
    """Max des numéros existants + 1, jamais depuis zéro."""
    max_num = 0
    for item in fragments:
        m = RE_TITRE_FRAGMENT.match(item["data"].get("title", "") or "")
        if m:
            max_num = max(max_num, int(m.group(1)))
    return max_num + 1


def fragment_duplon(fragments, citation_norm, uri_inscription):
    """Fragment existant pour le couple (inscription, citation exacte)."""
    for item in fragments:
        if citation_depuis_extra(item) is None:
            continue
        if normaliser(citation_depuis_extra(item)) != citation_norm:
            continue
        relations = relations_vers_liste(item["data"].get("relations", {}).get("dc:relation"))
        if uri_inscription in relations:
            return item
    return None


def creer_fragment(group_id, cle_collection, cle_api, numero, inscription,
                   citation):
    gabarit = {
        "itemType": "document",
        "title": "Fragment %d" % numero,
        "creators": copy.deepcopy(inscription["data"].get("creators", [])),
        "extra": TYPE_NARRAGORA_DOCUMENT + "\n" + PREF_CITATION + citation,
        "collections": [cle_collection],
        "relations": {"dc:relation": uri_item(group_id, inscription["key"])},
        "tags": [],
    }
    for champ in ("date", "publisher"):
        valeur = inscription["data"].get(champ)
        if valeur:
            gabarit[champ] = valeur
    _, reponse = _json_api("POST", "/groups/%s/items" % group_id, cle_api, [gabarit])
    if reponse.get("failed") or not reponse.get("successful"):
        raise ErreurZotero("POST fragment refusé : %s" % json.dumps(reponse, ensure_ascii=False)[:300])
    return reponse["successful"]["0"]["key"]


def lier_inscription(group_id, cle_api, inscription, uri_fragment):
    """GET, ajout de la relation, PUT versionné. Renvoie (ok, message)."""
    cle = inscription["key"]
    actuel = lire_item(group_id, cle, cle_api)
    if actuel is None:
        return False, "inscription %s disparue pendant le traitement" % cle
    relations = copy.deepcopy(actuel["data"].get("relations", {}))
    existantes = relations_vers_liste(relations.get("dc:relation"))
    if uri_fragment not in existantes:
        existantes.append(uri_fragment)
    relations["dc:relation"] = existantes[0] if len(existantes) == 1 else existantes
    donnees = copy.deepcopy(actuel["data"])
    donnees["relations"] = relations
    try:
        _appel_api("PUT", "/groups/%s/items/%s" % (group_id, cle), cle_api,
                   corps=donnees, version=actuel["version"])
    except ErreurZotero as err:
        return False, str(err)
    return True, None


def creer_note(group_id, cle_api, cle_fragment, citation, localisation):
    html = ("<blockquote><p>%s</p></blockquote>"
            "<p>Localisation : %s</p>") % (escape(citation), escape(localisation))
    gabarit = {"itemType": "note", "note": html, "parentItem": cle_fragment,
               "tags": [], "collections": []}
    _, reponse = _json_api("POST", "/groups/%s/items" % group_id, cle_api, [gabarit])
    if reponse.get("failed") or not reponse.get("successful"):
        raise ErreurZotero("POST note refusé : %s" % json.dumps(reponse, ensure_ascii=False)[:300])
    return reponse["successful"]["0"]["key"]


def verifier(group_id, cle_api, cle_collection, cle_fragment, uri_inscription,
             numero, citation, localisation):
    """Contrôles post-création ; renvoie la liste des écarts."""
    ecarts = []
    fragment = lire_item(group_id, cle_fragment, cle_api)
    if fragment is None:
        return ["fragment %s introuvable après création" % cle_fragment]
    donnees = fragment["data"]
    attendus = {
        "titre": (donnees.get("title"), "Fragment %d" % numero),
        "type": (donnees.get("itemType"), "document"),
        "collection": (cle_collection in donnees.get("collections", []), True),
    }
    for nom, (obtenu, attendu) in attendus.items():
        if obtenu != attendu:
            ecarts.append("%s du fragment inattendu : %r" % (nom, obtenu))
    if uri_inscription not in relations_vers_liste(donnees.get("relations", {}).get("dc:relation")):
        ecarts.append("dc:relation du fragment ne vise pas l'inscription")
    if PREF_CITATION + citation not in (donnees.get("extra") or ""):
        ecarts.append("ligne Citation Narragora absente du champ extra")
    _, enfants = _json_api("GET", "/groups/%s/items/%s/children" % (group_id, cle_fragment), cle_api)
    html_attendu = ("<blockquote><p>%s</p></blockquote>"
                    "<p>Localisation : %s</p>") % (escape(citation), escape(localisation))
    if not any(e["data"].get("itemType") == "note" and html_attendu in (e["data"].get("note") or "")
               for e in enfants):
        ecarts.append("note enfant (blockquote + localisation) introuvable")
    return ecarts


def charger_faits(chemin):
    try:
        with open(chemin, encoding="utf-8") as fic:
            contenu = json.load(fic)
    except (OSError, json.JSONDecodeError) as err:
        raise SystemExit(2)
    if isinstance(contenu, dict) and "faits" in contenu:
        contenu = contenu["faits"]
    if not isinstance(contenu, list):
        raise SystemExit(2)
    return contenu


def main(argv=None):
    parseur = argparse.ArgumentParser(
        prog="creer-fragments.py",
        description="Crée les fragments de citation d'une vague (items Zotero "
                    "liés aux inscriptions du corpus final).",
        add_help=True)
    parseur.add_argument("faits", help="fichier JSON de faits (liste plate)")
    parseur.add_argument("--group", required=True,
                         help="identifiant du groupe Zotero")
    parseur.add_argument("--collection", required=True,
                         help="clé de la collection Fragments de la vague")
    parseur.add_argument("--corpus", required=True,
                         help="clé de la collection corpus final")
    parseur.add_argument("--api-key", default=os.environ.get("ZOTERO_API_KEY"),
                         help="clé API Zotero (défaut : $ZOTERO_API_KEY)")
    parseur.add_argument("--json", action="store_true",
                         help="sortie JSON pour l'agent")
    arguments = parseur.parse_args(argv)

    cle_api = arguments.api_key
    if not cle_api:
        print("Clé API absente : passez --api-key ou définissez ZOTERO_API_KEY.",
              file=sys.stderr)
        return 2

    faits = charger_faits(arguments.faits)
    resultats, bilan = [], {"crees": 0, "ancres": 0, "erreurs": 0}

    # -- 1. Validation structurelle : un fait fautif rejette le lot entier.
    fautifs = []
    for indice, fait in enumerate(faits, 1):
        if not isinstance(fait, dict):
            fautifs.append((indice, "fait %d : pas un objet" % indice))
            continue
        manques = [champ for champ in ("inscription_key", "citation", "localisation")
                   if not normaliser(fait.get(champ, ""))]
        if manques:
            fautifs.append((indice, "fait %d : champ(s) manquant(s) %s"
                            % (indice, ", ".join(manques))))
    if fautifs:
        bilan["erreurs"] = len(fautifs)
        for _, message in fautifs:
            resultats.append({"statut": "erreur", "message": message})
        rendu = {"bilan": bilan, "faits": resultats,
                 "erreur": "lot rejeté : %d fait(s) fautif(s)" % len(fautifs)}
        print(json.dumps(rendu, ensure_ascii=False, indent=2) if arguments.json
              else "\n".join([r["message"] for r in resultats])
              + "\nLot rejeté : %d fait(s) fautif(s), rien n'a été créé." % len(fautifs))
        return 1

    try:
        fragments = balayer_fragments(arguments.group, arguments.collection, cle_api)
        inscriptions = {}
        for fait in faits:
            cle_inscription = fait["inscription_key"]
            citation = fait["citation"]
            localisation = fait["localisation"]
            resume = {"inscription_key": cle_inscription,
                      "citation": citation,
                      "localisation": localisation}
            resultats.append(resume)
            uri = uri_item(arguments.group, cle_inscription)
            citation_norm = normaliser(citation)

            # -- 2. Inscription existante et dans le corpus final.
            if cle_inscription not in inscriptions:
                inscriptions[cle_inscription] = lire_item(arguments.group, cle_inscription, cle_api)
            inscription = inscriptions[cle_inscription]
            if inscription is None:
                resume.update(statut="erreur",
                              message="inscription %s introuvable" % cle_inscription)
                bilan["erreurs"] += 1
                continue
            if arguments.corpus not in inscription["data"].get("collections", []):
                resume.update(statut="erreur",
                              message="inscription %s hors du corpus final %s"
                                      % (cle_inscription, arguments.corpus))
                bilan["erreurs"] += 1
                continue

            # -- 3. Déduplication exacte (fragments existants + créés dans la passe).
            existant = fragment_duplon(fragments, citation_norm, uri)
            if existant is not None:
                resume.update(statut="deja_ancre", fragment_key=existant["key"],
                              inscription_titre=inscription["data"].get("title"),
                              inscription_uri=uri,
                              inscription_type=type_narragora_depuis_extra(inscription),
                              fragment_uri=uri_item(arguments.group, existant["key"]),
                              fragment_titre=existant["data"].get("title"))
                bilan["ancres"] += 1
                continue

            # -- 4. Création du fragment.
            numero = numero_suivant(fragments)
            try:
                cle_fragment = creer_fragment(arguments.group, arguments.collection,
                                              cle_api, numero, inscription, citation)
            except ErreurZotero as err:
                resume.update(statut="erreur", message=str(err))
                bilan["erreurs"] += 1
                continue
            resume["fragment_key"] = cle_fragment
            resume["fragment_titre"] = "Fragment %d" % numero
            resume["inscription_titre"] = inscription["data"].get("title")
            resume["inscription_uri"] = uri
            resume["inscription_type"] = type_narragora_depuis_extra(inscription)
            resume["fragment_uri"] = uri_item(arguments.group, cle_fragment)

            # -- 5. Relation symétrique : avertissement si échec, non bloquant.
            ok, message = lier_inscription(arguments.group, cle_api, inscription,
                                           uri_item(arguments.group, cle_fragment))
            avertissement = None if ok else "relation symétrique non posée : %s" % message

            # -- 6. Note enfant.
            try:
                creer_note(arguments.group, cle_api, cle_fragment, citation, localisation)
            except ErreurZotero as err:
                resume.update(statut="erreur",
                              message="fragment créé mais note enfant en échec : %s" % err)
                bilan["erreurs"] += 1
                continue

            # -- 7. Vérification.
            ecarts = verifier(arguments.group, cle_api, arguments.collection,
                              cle_fragment, uri, numero, citation, localisation)
            if ecarts:
                resume.update(statut="erreur",
                              message="fragment %s créé mais écart(s) : %s"
                                      % (cle_fragment, " ; ".join(ecarts)))
                bilan["erreurs"] += 1
                continue

            resume["statut"] = "cree"
            if avertissement:
                resume["avertissement"] = avertissement
            bilan["crees"] += 1
            fragments.append({"key": cle_fragment,
                              "data": {"title": "Fragment %d" % numero,
                                       "extra": TYPE_NARRAGORA_DOCUMENT + "\n"
                                                + PREF_CITATION + citation,
                                       "relations": {"dc:relation": uri}}})
    except ErreurZotero as err:
        rendu = {"bilan": bilan, "faits": resultats, "erreur": str(err)}
        print(json.dumps(rendu, ensure_ascii=False, indent=2) if arguments.json
              else "Erreur API : %s" % err)
        return 1

    code = 0 if bilan["erreurs"] == 0 else 1
    if arguments.json:
        print(json.dumps({"bilan": bilan, "faits": resultats}, ensure_ascii=False, indent=2))
    else:
        for resume in resultats:
            if resume["statut"] == "cree":
                ligne = ("créé : Fragment %s pour %s (%s)" % (resume["fragment_key"],
                          resume["inscription_key"], resume["citation"][:50]))
                if resume.get("avertissement"):
                    ligne += " — avertissement : " + resume["avertissement"]
            elif resume["statut"] == "deja_ancre":
                ligne = ("déjà ancré : %s (fragment %s)" % (resume["inscription_key"],
                                                           resume["fragment_key"]))
            else:
                ligne = "erreur : %s" % resume["message"]
            print(ligne)
        print("Bilan : %d créé(s), %d déjà ancré(s), %d erreur(s)."
              % (bilan["crees"], bilan["ancres"], bilan["erreurs"]))
    return code


if __name__ == "__main__":
    sys.exit(main())
