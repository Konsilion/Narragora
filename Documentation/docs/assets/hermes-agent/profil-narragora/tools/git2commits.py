#!/usr/bin/env python3
"""git2commits.py : synchronise l'ABox commits.ttl avec git log (Narragora).

Doctrine du module git-crm v2 (https://konsilion.github.io/Narragora/TBox/Imports/Imports_Locaux/git-crm.ttl) :
  - un individu git:Commit par commit du dépôt
  - message  -> crm:P3_has_note
  - auteur   -> git:auteur (rdfs:subPropertyOf crm:P14_carried_out_by), vers un individu E39_Actor
  - date     -> git:le (rdfs:subPropertyOf crm:P4_has_time-span), vers un individu E52_Time-Span
    portant crm:P82a_begin_of_the_begin / P82b_end_of_the_end (xsd:dateTime, la seule
    date du OWL 2 datatype map acceptée par HermiT/Pellet)
  - dépôt    -> git:dansDepot vers un individu crmdig:D1_Digital_Object (le repo
    Narragora, aucune classe git, cf. note de conception du module)

Idempotent : le fichier est régénéré intégralement à chaque exécution, l'IRI de
chaque individu est stable (dérivé du hash Git), un re-run ne duplique rien.
Sans argument : dépôt officiel de Narragora par défaut, sortie dans `ABox/commits.ttl` à la racine du dépôt.
"""
import subprocess, sys, os, datetime

DEPOT_DEFAUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../.."))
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

def slug(h): return "commit" + h[:12]

def ttl_escape(s): return s.replace("\\", "\\\\").replace('"', '\\"')

def main():
    depot = sys.argv[1] if len(sys.argv) > 1 else DEPOT_DEFAUT
    sortie = sys.argv[2] if len(sys.argv) > 2 else SORTIE_DEFAUT
    # garde anti-écrasement : ce script régénère le fichier en mode « w »,
    # il ne doit jamais effacer des clôtures de vague consignées par
    # commits_population.py (blocs « VAGUE », git:Branch, git:Merge, P9i)
    if os.path.exists(sortie):
        with open(sortie, encoding="utf-8") as f:
            deja = f.read()
        if ("VAGUE" in deja or "git:Branch" in deja
                or "git:Merge" in deja or "P9i_forms_part_of" in deja):
            sys.exit(f"REFUS : {sortie} contient déjà des clôtures de vague "
                     "(blocs VAGUE, git:Branch/git:Merge ou rattachements P9i) "
                     "consignées par commits_population.py. Ce script les "
                     "écraserait. Si c'est vraiment voulu, régénérer "
                     "commits.ttl ailleurs puis réutiliser commits_population.py.")
    r = subprocess.run(
        ["git", "-C", depot, "log", "--reverse",
         "--format=%H%x1f%an%x1f%ae%x1f%cI%x1f%s"],
        capture_output=True, text=True, check=True)
    lignes = [l for l in r.stdout.splitlines() if l.strip()]
    commits = []
    for l in lignes:
        h, an, ae, date, sujet = l.split("\x1f", 4)
        commits.append(dict(h=h, an=an, ae=ae, date=date, sujet=sujet))

    acteurs = {}   # email -> (nom, iri)
    for c in commits:
        if c["ae"] not in acteurs:
            acteurs[c["ae"]] = (c["an"], "acteur" + "".join(ch if ch.isalnum() else "" for ch in c["ae"])[:40])

    out = [PREFIXES]
    out.append("# ---------------------------------------------------------------------------")
    out.append("# Depot Narragora (crmdig:D1, aucune classe git, cf. module git-crm)")
    out.append("# ---------------------------------------------------------------------------")
    out.append("nar:depotNarragora a crmdig:D1_Digital_Object ;")
    out.append('    rdfs:label "Depot Git de la documentation Narragora"@fr ;')
    out.append(f'    rdfs:comment "Le depot Git {depot}, generé par git2commits.py le {datetime.date.today().isoformat()}."@fr .')
    out.append("")
    # acteurs
    out.append("# ---------------------------------------------------------------------------")
    out.append("# Acteurs (E39)")
    out.append("# ---------------------------------------------------------------------------")
    for ae, (an, iri) in sorted(acteurs.items()):
        out.append(f"nar:{iri} a crm:E39_Actor ;")
        out.append(f'    rdfs:label "{ttl_escape(an)}"@fr .')
    out.append("")
    # commits
    out.append("# ---------------------------------------------------------------------------")
    out.append(f"# Commits ({len(commits)}), synchronisés depuis git log")
    out.append("# ---------------------------------------------------------------------------")
    for c in commits:
        iri = slug(c["h"])
        an, acteur_iri = acteurs[c["ae"]]
        out.append(f"nar:{iri} a git:Commit ;")
        out.append(f'    rdfs:label "{ttl_escape(c["sujet"][:80])}"@fr ;')
        out.append(f'    git:hash "{c["h"]}"^^xsd:string ;')
        out.append(f'    crm:P3_has_note "{ttl_escape(c["sujet"])}"@fr ;')
        out.append(f"    git:auteur nar:{acteur_iri} ;")
        out.append(f'    git:le nar:ts-{iri} ;')
        out.append(f"    git:dansDepot nar:depotNarragora .")
        out.append(f"nar:ts-{iri} a crm:E52_Time-Span ;")
        out.append(f'    crm:P82a_begin_of_the_begin "{c["date"]}"^^xsd:dateTime ;')
        out.append(f'    crm:P82b_end_of_the_end "{c["date"]}"^^xsd:dateTime .')
        out.append("")

    with open(sortie, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"{sortie} : {len(commits)} commits, {len(acteurs)} acteur(s)")

if __name__ == "__main__":
    main()
