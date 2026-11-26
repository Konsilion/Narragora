#!/usr/bin/env python3
"""commits_population.py : consigne la clôture d'une vague d'enquête dans commits.ttl (Narragora).

UNIQUEMENT ce script écrit dans commits.ttl. Il est utilisé à la clôture d'une
vague, quand verif_individus.py est au vert. Il enregistre ce que la vague
apporte à la branche principale du dépôt Git de l'enquête :

  - un individu git:Branch (la vague, E4_Period) ;
  - un individu git:Commit par commit propre à la vague (git log
    merge-base..vague, les commits ramenés sur la branche principale au merge,
    ou présents dans la branche si elle n'est pas encore fusionnée) ;
  - un individu git:Merge si la vague est déjà fusionnée (le commit de merge
    sur la branche principale, relié à la vague par P134_continued).

Ne sont PAS enregistrés : le travail interne à la vague (réunions,
allers-retours, négociations propres au travail de groupe), ni les échanges
d'une réunion, sauf si les enquêteurs en font une vague en tant que telle —
et alors seule sa production finale (le compte rendu, la narration de la
réunion) vit dans individus.ttl, pas dans ce fichier.

Doctrine du module git-crm (TBox/Imports/Imports_Locaux/git-crm.ttl) :
  - les vagues sont additives, le merge est union de graphes ;
  - chaque commit : message -> crm:P3_has_note, auteur -> git:auteur
    (subPropertyOf P14_carried_out_by), date -> git:le (subPropertyOf
    P4_has_time-span, P82a/P82b en xsd:dateTime), dépôt -> git:dansDepot
    (subPropertyOf P12_occurred_in_the_presence_of) vers un crmdig:D1,
    vague -> crm:P9i_forms_part_of (P10_falls_within a pour domaine E92,
    inutilisable pour un commit, qui est un E7) ; un commit déjà consigné
    par git2commits.py ne reçoit QUE ce rattachement.

MODE ADDITIF STRICT : le fichier n'est jamais réécrit ni nettoyé, les nouveaux
blocs s'ajoutent à la suite. L'idempotence vient des IRIs stables (dérivés du
hash Git et du nom de branche) : un re-run ne duplique rien, les individus déjà
présents sont sautés. Si le fichier n'existe pas encore, l'en-tête de préfixes
est écrit d'abord.

Usage :
  python commits_population.py <depot> <branche_principale> <branche_vague> [sortie]
  ex. python commits_population.py /chemin/depot-enquete master vague-1 ABox/commits.ttl
"""
import os
import re
import subprocess
import sys
import datetime

DEPOT_DEFAUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../.."))
BRANCHE_PRINCIPALE_DEFAUT = "master"
SORTIE_DEFAUT = os.path.join(DEPOT_DEFAUT, "ABox", "commits.ttl")

PREFIXES = """@prefix git:  <https://konsilion.github.io/Narragora/git#> .
@prefix nar:  <https://konsilion.github.io/narragora-ontologie/abox#> .
@prefix crm:  <http://www.cidoc-crm.org/cidoc-crm/> .
@prefix crmdig: <http://www.cidoc-crm.org/extensions/crmdig/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

# ---------------------------------------------------------------------------
# Proprietes maison de l'ABox (sous-proprietes des P officielles du CRM,
# aucune contrainte sur les termes officiels, cf. regle anti-hijacking)
# ---------------------------------------------------------------------------
git:auteur a owl:ObjectProperty ;
    rdfs:subPropertyOf crm:P14_carried_out_by ;
    rdfs:domain git:Commit ;
    rdfs:comment "L'auteur du commit, acteur de la saisie"@fr .

git:le a owl:ObjectProperty ;
    rdfs:subPropertyOf crm:P4_has_time-span ;
    rdfs:domain git:Commit ;
    rdfs:comment "La date de prise du commit"@fr .

git:dansDepot a owl:ObjectProperty ;
    rdfs:subPropertyOf crm:P12_occurred_in_the_presence_of ;
    rdfs:comment "Le depot Git dans lequel le commit a ete pris"@fr .

git:hash a owl:DatatypeProperty ;
    rdfs:comment "L'empreinte SHA-1 du commit, identifiant natif Git"@fr .

"""


def ttl_escape(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def slug(s):
    """IRI lisible : lettres/chiffres seulement, minuscule."""
    return re.sub(r"[^a-z0-9]", "", s.lower())


def iri_existantes(fichier):
    """IRIs nar: déjà déclarées dans le fichier (mode additif : on saute)."""
    iri = set()
    try:
        with open(fichier, encoding="utf-8") as f:
            contenu = f.read()
        for m in re.finditer(r"^\s*nar:([A-Za-z0-9\-_]+)\s+a\s", contenu, re.M):
            iri.add(m.group(1))
    except FileNotFoundError:
        pass
    return iri


def rattachements_existants(fichier):
    """IRIs de commits déjà rattachés à une vague par P9i_forms_part_of.

    Le rattachement est écrit même pour un individu déjà déclaré (cas d'un
    commit consigné par git2commits.py, qui ne consigne jamais P9i) : on ne
    saute que s'il porte déjà le rattachement.
    """
    try:
        with open(fichier, encoding="utf-8") as f:
            contenu = f.read()
    except FileNotFoundError:
        return set()
    return set(re.findall(r"nar:(commit[A-Za-z0-9]+)\s+crm:P9i_forms_part_of\s+",
                          contenu))


def git(depot, *args):
    r = subprocess.run(["git", "-C", depot, *args],
                       capture_output=True, text=True, check=True)
    return r.stdout.strip()


def commits_de_la_vague(depot, principale, vague):
    """Commits propres à la vague : ce qu'elle apporte à la branche principale.

    Vague fusionnée : les commits entre le premier et le second parent du commit
    de merge (merge^1..merge^2), le merge-base ayant glissé au sommet de la vague.
    Vague non fusionnée : les commits depuis le merge-base avec la branche
    principale.
    """
    merge = commit_merge(depot, principale, vague)
    if merge:
        out = git(depot, "log", "--reverse", f"{merge['h']}^1..{merge['h']}^2",
                  "--format=%H%x1f%an%x1f%ae%x1f%cI%x1f%s")
    else:
        try:
            base = git(depot, "merge-base", principale, vague)
        except subprocess.CalledProcessError:
            base = ""
        if not base:
            # branches sans ancêtre commun : toute la branche est la vague
            out = git(depot, "log", "--reverse", vague,
                      "--format=%H%x1f%an%x1f%ae%x1f%cI%x1f%s")
        else:
            out = git(depot, "log", "--reverse", f"{base}..{vague}",
                      "--format=%H%x1f%an%x1f%ae%x1f%cI%x1f%s")
    commits = []
    for l in out.splitlines():
        if not l.strip():
            continue
        h, an, ae, date, sujet = l.split("\x1f", 4)
        commits.append(dict(h=h, an=an, ae=ae, date=date, sujet=sujet))
    return commits


def commit_merge(depot, principale, vague):
    """Le commit de merge sur la branche principale, si la vague est fusionnée."""
    tip = git(depot, "rev-parse", vague)
    out = git(depot, "log", "--merges", "--first-parent", principale,
              "--format=%H%x1f%an%x1f%ae%x1f%cI%x1f%s%x1f%P")
    for l in out.splitlines():
        h, an, ae, date, sujet, parents = l.split("\x1f", 5)
        if tip in parents.split():
            return dict(h=h, an=an, ae=ae, date=date, sujet=sujet)
    return None


def main():
    depot = sys.argv[1] if len(sys.argv) > 1 else DEPOT_DEFAUT
    principale = sys.argv[2] if len(sys.argv) > 2 else BRANCHE_PRINCIPALE_DEFAUT
    vague_nom = sys.argv[3] if len(sys.argv) > 3 else None
    sortie = sys.argv[4] if len(sys.argv) > 4 else SORTIE_DEFAUT

    if not vague_nom:
        sys.exit("Usage : commits_population.py <depot> <branche_principale> "
                 "<branche_vague> [sortie]")

    commits = commits_de_la_vague(depot, principale, vague_nom)
    merge = commit_merge(depot, principale, vague_nom)
    if not commits and not merge:
        print(f"Aucun commit de {vague_nom} hors de {principale}, rien à consigner.")
        return

    nouveau_fichier = not os.path.exists(sortie)
    existantes = iri_existantes(sortie)

    acteurs = {}
    for c in commits + ([merge] if merge else []):
        if c["ae"] not in acteurs:
            acteurs[c["ae"]] = ("acteur" + slug(c["ae"])[:40], c["an"])

    DEPOT_IRI = "depotNarragora"   # même IRI que git2commits.py, jamais de doublon
    vague_iri = "vague" + slug(vague_nom)

    ajoutes_commits = ajoutes_acteurs = 0
    bloc = []
    bloc.append("# ===========================================================================")
    bloc.append(f"# VAGUE {vague_nom} — clôture consignée le {datetime.date.today().isoformat()}")
    bloc.append(f"# (commits_population.py, {len(commits)} commit(s) propres à la vague,")
    bloc.append("# vers la branche principale" + (", merge effectué)" if merge
                 else ", pas encore fusionnée)"))
    bloc.append("# ===========================================================================")
    bloc.append("")

    # dépôt de l'enquête (crmdig:D1, aucune classe git, cf. module git-crm) :
    # IRI fixe partagée avec git2commits.py, sautée si déjà déclarée
    if DEPOT_IRI not in existantes:
        bloc.append("# ---------------------------------------------------------------------------")
        bloc.append("# Dépôt Git de l'enquête (crmdig:D1, aucune classe git)")
        bloc.append("# ---------------------------------------------------------------------------")
        bloc.append(f"nar:{DEPOT_IRI} a crmdig:D1_Digital_Object ;")
        bloc.append(f'    rdfs:label "Dépôt Git {ttl_escape(depot)}"@fr ;')
        bloc.append(f'    rdfs:comment "Le dépôt Git de l\'enquête, {ttl_escape(depot)}, clôturé par commits_population.py le {datetime.date.today().isoformat()}."@fr .')
        bloc.append("")

    # la vague elle-même (git:Branch, E4_Period)
    if vague_iri not in existantes:
        bloc.append("# ---------------------------------------------------------------------------")
        bloc.append("# La vague d'enquête (git:Branch)")
        bloc.append("# ---------------------------------------------------------------------------")
        bloc.append(f"nar:{vague_iri} a git:Branch ;")
        bloc.append(f'    rdfs:label "Vague {ttl_escape(vague_nom)}"@fr ;')
        bloc.append(f'    rdfs:comment "La vague d\'enquête {ttl_escape(vague_nom)}, branche Git ramenée sur {ttl_escape(principale)} à sa clôture."@fr .')
        bloc.append("")

    # acteurs nouveaux
    nouveaux_acteurs = {ae: v for ae, v in acteurs.items() if v[0] not in existantes}
    if nouveaux_acteurs:
        bloc.append("# ---------------------------------------------------------------------------")
        bloc.append("# Acteurs de la vague (E39)")
        bloc.append("# ---------------------------------------------------------------------------")
        for ae, (iri, an) in sorted(nouveaux_acteurs.items()):
            bloc.append(f"nar:{iri} a crm:E39_Actor ;")
            bloc.append(f'    rdfs:label "{ttl_escape(an)}"@fr .')
        bloc.append("")
        ajoutes_acteurs = len(nouveaux_acteurs)

    # commits propres à la vague
    rataches = rattachements_existants(sortie)
    rataches_a_ecrire = [c for c in commits if "commit" + c["h"][:12] not in rataches]

    # idempotence : si rien à écrire (tout déjà consigné et rattaché), on sort
    # sans toucher au fichier (même le bandeau commentaire, sinon il se
    # duplique à chaque re-run)
    if (DEPOT_IRI in existantes and vague_iri in existantes
            and not rataches_a_ecrire
            and (not merge or "merge" + merge["h"][:12] in existantes)
            and all("acteur" + slug(ae)[:40] in existantes
                    for ae in acteurs)):
        print(f"{sortie} : vague {vague_nom} déjà consignée, rien à ajouter.")
        return

    bloc.append("# ---------------------------------------------------------------------------")
    bloc.append(f"# Commits de la vague ({len(commits)})")
    bloc.append("# ---------------------------------------------------------------------------")
    for c in commits:
        iri = "commit" + c["h"][:12]
        if iri in rataches:
            # déjà consigné ET déjà rattaché (par un run précédent de ce script)
            continue
        acteur_iri, _ = acteurs[c["ae"]]
        if iri not in existantes:
            bloc.append(f"nar:{iri} a git:Commit ;")
            bloc.append(f'    rdfs:label "{ttl_escape(c["sujet"][:80])}"@fr ;')
            bloc.append(f'    git:hash "{c["h"]}"^^xsd:string ;')
            bloc.append(f'    crm:P3_has_note "{ttl_escape(c["sujet"])}"@fr ;')
            bloc.append(f"    git:auteur nar:{acteur_iri} ;")
            bloc.append(f"    git:le nar:ts-{iri} ;")
            bloc.append(f"    git:dansDepot nar:{DEPOT_IRI} ;")
            bloc.append(f"nar:ts-{iri} a crm:E52_Time-Span ;")
            bloc.append(f'    crm:P82a_begin_of_the_begin "{c["date"]}"^^xsd:dateTime ;')
            bloc.append(f'    crm:P82b_end_of_the_end "{c["date"]}"^^xsd:dateTime .')
            bloc.append("")
        # sinon : commit déjà consigné par git2commits.py, on ajoute UNIQUEMENT
        # le rattachement à la vague (P9i, la raison d'être de la clôture)
        bloc.append(f"nar:{iri} crm:P9i_forms_part_of nar:{vague_iri} .")
        bloc.append("")
        ajoutes_commits += 1

    # le merge, s'il existe (git:Merge, P134_continued vers la vague fusionnée)
    if merge:
        iri = "merge" + merge["h"][:12]
        if iri not in existantes:
            acteur_iri, _ = acteurs[merge["ae"]]
            bloc.append("# ---------------------------------------------------------------------------")
            bloc.append("# Merge de la vague vers la branche principale (git:Merge)")
            bloc.append("# ---------------------------------------------------------------------------")
            bloc.append(f"nar:{iri} a git:Merge ;")
            bloc.append(f'    rdfs:label "Merge {ttl_escape(vague_nom)} vers {ttl_escape(principale)}"@fr ;')
            bloc.append(f'    crm:P3_has_note "{ttl_escape(merge["sujet"])}"@fr ;')
            # P14/P4 officiels sur le merge (git:auteur/git:le ont pour
            # domaine déclaré git:Commit, le module n'exige que P14 ici)
            bloc.append(f"    crm:P14_carried_out_by nar:{acteur_iri} ;")
            bloc.append(f"    crm:P4_has_time-span nar:ts-{iri} ;")
            bloc.append(f"    git:dansDepot nar:{DEPOT_IRI} ;")
            # P134_continued pointe le sommet de la vague (merge^2, un E7 par
            # l'axiome du module git-crm), pas la branche ; absent si la vague
            # n'a pas de commit propre (plage merge^1..merge^2 vide)
            if commits:
                bloc.append(f"    crm:P134_continued nar:commit{commits[-1]['h'][:12]} .")
            else:
                bloc.append(f'    rdfs:comment "Vague sans commit propre, P134_continued omis (plage merge^1..merge^2 vide)."@fr .')
            bloc.append(f"nar:ts-{iri} a crm:E52_Time-Span ;")
            bloc.append(f'    crm:P82a_begin_of_the_begin "{merge["date"]}"^^xsd:dateTime ;')
            bloc.append(f'    crm:P82b_end_of_the_end "{merge["date"]}"^^xsd:dateTime .')
            bloc.append("")

    # MODE ADDITIF : append à la suite, jamais de réécriture du contenu existant
    with open(sortie, "a", encoding="utf-8") as f:
        if nouveau_fichier:
            f.write(PREFIXES)
        f.write("\n".join(bloc) + "\n")

    # re-parse du fichier COMPLET après append : le succès n'est déclaré que
    # si le Turtle produit est valide (doctrine du mode additif)
    import rdflib
    g = rdflib.Graph()
    g.parse(sortie, format="turtle")

    print(f"{sortie} : vague {vague_nom} consignée, "
          f"{ajoutes_commits} rattachement(s)/commit(s), {ajoutes_acteurs} acteur(s) nouveaux"
          + (", merge enregistré." if merge else ", vague non fusionnée (pas de merge).")
          + f" ({len(g)} triplets re-parsés)")


if __name__ == "__main__":
    main()
