#!/usr/bin/env python3
"""Lit un fichier Turtle (classes Git alignées sur CIDOC CRM) et génère une page HTML
avec un graphe en réseau (simulation de forces d3).

Arêtes extraites :
  - classe Git  rdfs:subClassOf  classe CRM                      -> arête "classe" (trait plein)
  - classe Git  rdfs:subClassOf  [owl:Restriction                -> arête "propriété" (pointillés)
                                   owl:onProperty    propriété CRM
                                   owl:someValuesFrom classe CRM]
Les cibles hors espace de noms CRM (par exemple prov:Activity) sont ignorées.

Usage :
    pip install rdflib
    python ttl_to_graph.py git_crm.ttl -o git_crm_graph.html
"""
import argparse
import json
import sys
from pathlib import Path

from rdflib import BNode, Graph, OWL, RDFS, URIRef

CRM_NS = "http://www.cidoc-crm.org/cidoc-crm/"


def local_name(uri):
    return str(uri).rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def crm_label(uri):
    return local_name(uri).replace("_", " ")


def git_label(graph, uri, lang):
    labels = list(graph.objects(uri, RDFS.label))
    for lab in labels:
        if getattr(lab, "language", None) == lang:
            return str(lab)
    return str(labels[0]) if labels else local_name(uri)


def is_crm(term, crm_ns):
    return isinstance(term, URIRef) and str(term).startswith(crm_ns)


def extract(graph, crm_ns, lang):
    nodes, edges = {}, set()

    def add_git(uri):
        nodes[local_name(uri)] = {
            "id": local_name(uri), "label": git_label(graph, uri, lang), "t": "g"}

    def add_crm(uri):
        nodes[local_name(uri)] = {
            "id": local_name(uri), "label": crm_label(uri), "t": "c"}

    for sub, obj in graph.subject_objects(RDFS.subClassOf):
        if not isinstance(sub, URIRef) or str(sub).startswith(crm_ns):
            continue
        if is_crm(obj, crm_ns):
            add_git(sub)
            add_crm(obj)
            edges.add((local_name(sub), local_name(obj), "rdfs:subClassOf", "c"))
        elif isinstance(obj, BNode):
            prop = graph.value(obj, OWL.onProperty)
            target = graph.value(obj, OWL.someValuesFrom) or graph.value(obj, OWL.allValuesFrom)
            if is_crm(prop, crm_ns) and is_crm(target, crm_ns):
                add_git(sub)
                add_crm(target)
                edges.add((local_name(sub), local_name(target), crm_label(prop), "p"))

    node_list = sorted(nodes.values(), key=lambda n: (n["t"], n["label"].lower()))
    edge_list = [{"s": s, "t": t, "label": lab, "kind": k}
                 for s, t, lab, k in sorted(edges, key=lambda e: (e[0], e[3], e[2]))]
    return node_list, edge_list


TEMPLATE = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
  :root { --bg:#ffffff; --fg:#1f1f1e; --muted:#73726c; --line:#9c9a92; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#1f1f1e; --fg:#e8e6df; --muted:#a3a198; --line:#73726c; }
  }
  body { font:14px system-ui,sans-serif; background:var(--bg); color:var(--fg); margin:0; padding:16px; }
  main { max-width:560px; margin:0 auto; }
  h1 { font-size:16px; font-weight:500; margin:0 0 8px; }
  .legend { display:flex; gap:14px; flex-wrap:wrap; font-size:12px; color:var(--muted); padding:4px 0 8px; }
  #info { font-size:13px; color:var(--muted); min-height:80px; padding:8px 0; line-height:1.6; }
</style>
</head>
<body>
<main>
<h1>__TITLE__</h1>
<div class="legend">
  <span><svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="#D85A30"/></svg> action Git</span>
  <span><svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="#7F77DD"/></svg> classe CRM</span>
  <span><svg width="24" height="12"><line x1="0" y1="6" x2="24" y2="6" stroke="var(--muted)" stroke-width="1.6"/></svg> sous-classe de</span>
  <span><svg width="24" height="12"><line x1="0" y1="6" x2="24" y2="6" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 3"/></svg> propriété</span>
</div>
<svg id="g" width="100%" viewBox="0 0 380 __H__" role="img" aria-label="Réseau reliant des actions Git à des classes CIDOC CRM"></svg>
<div id="info">Touchez un nœud pour voir ses liens.</div>
</main>
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js"></script>
<script>
const D = __DATA__;
const H = __H__, gitX = 105, crmX = 200, NS = 'http://www.w3.org/2000/svg';
const nodes = [];
D.nodes.filter(n => n.t === 'g').forEach((n, i) => nodes.push({...n, x: gitX, y: 20 + i * 40}));
D.nodes.filter(n => n.t === 'c').forEach((n, i) => nodes.push({...n, x: crmX, y: 20 + i * 36}));
const byId = Object.fromEntries(nodes.map(n => [n.id, n]));
const links = D.edges.map(e => ({source: e.s, target: e.t, label: e.label, kind: e.kind}));

const sim = d3.forceSimulation(nodes)
  .force('link', d3.forceLink(links).id(d => d.id).distance(60).strength(0.15))
  .force('x', d3.forceX(d => d.t === 'g' ? gitX : crmX).strength(1))
  .force('y', d3.forceY(H / 2).strength(0.02))
  .force('col', d3.forceCollide(14))
  .stop();
for (let i = 0; i < 500; i++) sim.tick();
const ys = nodes.map(n => n.y), mn = Math.min(...ys), mx = Math.max(...ys);
nodes.forEach(n => { n.y = 28 + (n.y - mn) / ((mx - mn) || 1) * (H - 56); n.x = n.t === 'g' ? gitX : crmX; });

const svg = document.getElementById('g'), info = document.getElementById('info');
const mk = (tag, attrs, parent) => {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  parent.appendChild(e);
  return e;
};
const lines = links.map(l => {
  const s = byId[l.source.id], t = byId[l.target.id];
  const e = mk('line', {x1: s.x, y1: s.y, x2: t.x, y2: t.y,
    'stroke-width': l.kind === 'c' ? 1.6 : 1.2, 'stroke-dasharray': l.kind === 'c' ? '' : '4 3'}, svg);
  e.style.stroke = 'var(--line)'; e.style.opacity = 0.7;
  return {e, l, s, t};
});
const groups = nodes.map(n => {
  const g = mk('g', {}, svg); g.style.cursor = 'pointer';
  mk('circle', {cx: n.x, cy: n.y, r: 15, fill: 'transparent'}, g);
  mk('circle', {cx: n.x, cy: n.y, r: 7, fill: n.t === 'g' ? '#D85A30' : '#7F77DD'}, g);
  const tx = mk('text', {x: n.t === 'g' ? n.x - 13 : n.x + 13, y: n.y,
    'text-anchor': n.t === 'g' ? 'end' : 'start', 'dominant-baseline': 'central'}, g);
  tx.textContent = n.label; tx.style.fill = 'var(--fg)'; tx.style.fontSize = '12px';
  g.addEventListener('click', ev => { ev.stopPropagation(); pick(n.id); });
  return {g, n};
});
function reset() {
  lines.forEach(o => { o.e.style.opacity = 0.7; o.e.style.stroke = 'var(--line)'; });
  groups.forEach(o => o.g.style.opacity = 1);
  info.textContent = 'Touchez un nœud pour voir ses liens.';
}
function pick(id) {
  const on = new Set([id]); info.textContent = '';
  lines.forEach(o => {
    const hit = o.s.id === id || o.t.id === id;
    if (hit) {
      on.add(o.s.id); on.add(o.t.id);
      const d = document.createElement('div');
      d.textContent = o.s.label + '  —  ' + o.l.label + '  →  ' + o.t.label;
      info.appendChild(d);
    }
    o.e.style.opacity = hit ? 1 : 0.07;
    o.e.style.stroke = hit ? '#378ADD' : 'var(--line)';
  });
  groups.forEach(o => o.g.style.opacity = on.has(o.n.id) ? 1 : 0.25);
}
svg.addEventListener('click', reset);
</script>
</body>
</html>
"""


def build_html(nodes, edges, title):
    n_git = sum(1 for n in nodes if n["t"] == "g")
    n_crm = sum(1 for n in nodes if n["t"] == "c")
    height = max(n_git * 44, n_crm * 40, 200) + 40
    data = json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False).replace("</", "<\\/")
    return (TEMPLATE.replace("__TITLE__", title)
                    .replace("__H__", str(height))
                    .replace("__DATA__", data))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ttl", help="fichier Turtle d'entrée")
    p.add_argument("-o", "--output", default="git_crm_graph.html")
    p.add_argument("--crm-ns", default=CRM_NS, help="espace de noms CRM (défaut : %(default)s)")
    p.add_argument("--lang", default="fr", help="langue préférée des libellés Git")
    p.add_argument("--title", default="Actions Git et classes CIDOC CRM")
    args = p.parse_args()

    graph = Graph()
    graph.parse(args.ttl, format="turtle")
    nodes, edges = extract(graph, args.crm_ns, args.lang)
    if not edges:
        sys.exit("Aucune arête trouvée : vérifiez l'espace de noms CRM (--crm-ns).")
    Path(args.output).write_text(build_html(nodes, edges, args.title), encoding="utf-8")
    n_git = sum(1 for n in nodes if n["t"] == "g")
    print(f"{len(nodes)} nœuds ({n_git} Git, {len(nodes) - n_git} CRM), "
          f"{len(edges)} arêtes -> {args.output}")


if __name__ == "__main__":
    main()
