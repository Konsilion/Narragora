#!/usr/bin/env python3
"""Rendu HTML statique du thésaurus de Narragora.

Le thésaurus est du CIDOC CRM pur (individus crm:E55_Type reliés par
crm:P127_has_broader_term, du terme étroit vers le terme générique).
pyLODE ne sait pas le rendre (son profil SKOS exige un skos:ConceptScheme,
son profil OWL ignore les individus E55). Ce script lit le Turtle avec
rdflib et produit une page HTML autonome, sans JavaScript, embarquée en
iframe dans la documentation (même principe que graphe.html).

Chaque arbre part d'une racine (E55 sans P127) et descend par les
termes génériques. Sortie par défaut à côté de ce script.

Usage :
    python thesaurus_to_html.py [entree.ttl] [-o sortie.html]
"""

import argparse
import html
import sys
from pathlib import Path

import rdflib
from rdflib.namespace import RDF, RDFS

CRM = rdflib.Namespace("http://www.cidoc-crm.org/cidoc-crm/")
E55 = CRM.E55_Type
BROADER = CRM.P127_has_broader_term

ICI = Path(__file__).resolve().parent
# Source de vérité : ABox du dépôt Narragora (ICI = Bases de connaissance/Documentation/docs/assets/apps/thesaurus_html)
DEFAUT_ENTREE = ICI.parents[4] / "ABox" / "Thesaurus" / "thesaurus-narragora.ttl"
DEFAUT_SORTIE = ICI / "thesaurus.html"


def charger(ttl):
    g = rdflib.Graph()
    g.parse(str(ttl), format="turtle")
    return g


def arborescence(g):
    """Construit les arbres (racines et enfants) depuis le graphe."""
    enfants = {}  # terme générique -> [termes étroits]
    racines = []
    tous = set(g.subjects(RDF.type, E55))
    for t in tous:
        parents = list(g.objects(t, BROADER))
        if not parents:
            racines.append(t)
        for p in parents:
            enfants.setdefault(p, []).append(t)

    def cle(t):  # tri alphabétique sur le label français, sinon l'IRI
        for label in g.objects(t, RDFS.label):
            if label.language and label.language.startswith("fr"):
                return (0, str(label).lower())
        return (1, str(t))

    for v in enfants.values():
        v.sort(key=cle)
    racines.sort(key=cle)

    orphelins = tous - set(racines) - {e for v in enfants.values() for e in v}
    for o in sorted(orphelins, key=cle):
        racines.append(o)  # E55 sans label fr classé à part, jamais perdu
    return racines, enfants


def libelle(g, t):
    """Label français (repli anglais, puis IRI), + commentaire et altLabel."""
    label, alt = None, []
    for l in g.objects(t, RDFS.label):
        if l.language and l.language.startswith("fr"):
            label = str(l)
        else:
            alt.append(str(l))
    if label is None:
        label = str(t)
    comm = next(g.objects(t, RDFS.comment), None)
    return label, comm, alt


def noeud(g, t, enfants, profond=0):
    """Rend un terme et ses descendants en listes imbriquées <details>."""
    label, comm, alt = libelle(g, t)
    sous = enfants.get(t, [])
    h = []
    titre = html.escape(label)
    if alt:
        titre += ' <span class="alt">' + html.escape(", ".join(alt)) + "</span>"
    ouvre = " open" if profond < 2 and sous else ""
    if sous:
        h = [f'<li class="terme"><details{ouvre}><summary>{titre}</summary>']
        if comm:
            h.append(f'<span class="def">{html.escape(str(comm))}</span>')
        h.append('<ul class="branche">')
        for e in sous:
            h.append(noeud(g, e, enfants, profond + 1))
        h.append("</ul></details></li>")
    else:
        def_ = f'<span class="def">{html.escape(str(comm))}</span>' if comm else ""
        h = [f'<li class="terme feuille">{titre}{def_}</li>']
    return "\n".join(h)


def arbre_html(g, racine, enfants, numero):
    label, comm, _ = libelle(g, racine)
    h = [f'<section class="arbre">']
    tete = f'<h2><span class="pastille">{numero}</span> {html.escape(label)}</h2>'
    if comm:
        tete += f'<p class="descr">{html.escape(str(comm))}</p>'
    h.append(tete)
    h.append('<ul class="tronc">')
    for e in enfants.get(racine, []):
        h.append(noeud(g, e, enfants, 1))
    h.append("</ul></section>")
    return "\n".join(h)


CSS = """\
:root { --fg:#1f1f1e; --muted:#73726c; --bleu:#4a7ba6; --bord:rgba(120,120,130,.25); color-scheme: light; }
@media (prefers-color-scheme: dark) {
  :root { --fg:#e8e6df; --muted:#a3a198; --bleu:#6b9cc7; --bord:rgba(163,161,152,.3); color-scheme: dark; }
}
body { font:14px/1.65 system-ui,sans-serif; background:transparent; color:var(--fg); margin:0; padding:20px 24px; }
h1 { font-size:17px; font-weight:700; margin:0 0 4px; color:var(--bleu); }
.soustitre { font-size:12px; color:var(--muted); margin:0 0 20px; }
h2 { font-size:14px; font-weight:700; color:var(--bleu); margin:22px 0 6px; }
.pastille { display:inline-block; min-width:18px; padding:1px 6px; margin-right:6px;
            border:1px solid var(--bord); border-radius:9px; font-size:11px; text-align:center; }
.descr { font-size:12.5px; color:var(--muted); margin:0 0 8px; }
ul { list-style:none; margin:0; padding-left:0; }
ul.branche { padding-left:20px; }
li.terme { margin:2px 0; }
details { display:block; }
summary { cursor:pointer; list-style:none; padding:1px 4px; border-radius:6px; }
summary::-webkit-details-marker { display:none; }
summary::before { content:"▸"; display:inline-block; width:14px; color:var(--muted); transition:transform .15s; }
details[open] > summary::before { transform:rotate(90deg); }
li.feuille::before { content:"·"; display:inline-block; width:14px; color:var(--muted); text-align:center; }
details[open] > summary { color:var(--bleu); }
.alt { font-size:12px; color:var(--muted); font-style:italic; }
.def { display:block; font-size:12px; color:var(--muted); margin:1px 0 3px 18px; }
.foot { margin-top:26px; padding-top:10px; border-top:1px solid var(--bord);
        font-size:11px; color:var(--muted); }
"""


def main():
    ap = argparse.ArgumentParser(description="Rendu HTML du thésaurus de Narragora")
    ap.add_argument("entree", nargs="?", default=str(DEFAUT_ENTREE),
                    help=f"fichier Turtle (défaut : {DEFAUT_ENTREE})")
    ap.add_argument("-o", "--output", default=str(DEFAUT_SORTIE),
                    help=f"fichier HTML de sortie (défaut : {DEFAUT_SORTIE})")
    ap.add_argument("--titre", default="Thésaurus de Narragora")
    args = ap.parse_args()

    g = charger(args.entree)
    racines, enfants = arborescence(g)
    if not racines:
        sys.exit("Aucun crm:E55_Type trouvé, vérifiez le fichier d'entrée.")

    n_e55 = len(set(g.subjects(RDF.type, E55)))
    parties = []
    for i, r in enumerate(racines, 1):
        parties.append(arbre_html(g, r, enfants, i))

    page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(args.titre)}</title>
<style>
{CSS}</style>
</head>
<body>
<h1>{html.escape(args.titre)}</h1>
<p class="soustitre">{n_e55} termes (crm:E55_Type) organisés par crm:P127_has_broader_term.
Cliquez sur un terme pour déplier ses termes étroits.</p>
{chr(10).join(parties)}
<p class="foot">Source : thesaurus-narragora.ttl (ABox de Narragora), page régénérée par
thesaurus_to_html.py (rdflib {rdflib.__version__}). Le thésaurus est un fichier de
données, jamais importé par le pont.</p>
</body>
</html>
"""
    Path(args.output).write_text(page, encoding="utf-8")
    print(f"{n_e55} termes, {len(racines)} arbres -> {args.output}")


if __name__ == "__main__":
    main()
