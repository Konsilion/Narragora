#!/usr/bin/env python3
"""miroir.py — le dossier Zotero « RAG » est la télécommande du corpus LightRAG.

Adaptation Narragora du miroir du VPS konsilion (instance rag.konsilion.fr,
export 28/11/26). Le cœur de la logique VPS est conservé tel quel : le slug
(nom de fichier sans extension) identifie le document des deux côtés, le
script relit l'état réel de Zotero et de LightRAG puis rejoue les écarts.
IDEMPOTENT : à froid, ne fait rien si les deux côtés sont d'accord.

Seules les entrées changent par rapport au VPS :
- la bibliothèque Zotero est celle du profil, lue dans l'environnement
  (ZOTERO_GROUP_ID), plus celle du VPS codée en dur ;
- le dossier « RAG » de cette bibliothèque est la source de vérité, résolu
  par NOM (la clé change d'une bibliothèque à l'autre) ;
- l'activation est la PRÉSENCE dans le dossier : plus de tag, plus de
  champ extra. Retirer la pièce jointe du dossier désactive le document ;
- l'instance LightRAG est LOCALE (http://127.0.0.1:<port>), l'URL du VPS
  disparaît. Le port est celui attribué à l'instance (défaut 9621,
  l'instance de la Documentation).

MODÈLE (hérité du VPS, à conserver) :
- une pièce jointe .md = un document, la pièce jointe fait foi, jamais le
  PDF binaire (un PDF passe d'abord par la conversion MinerU) ;
- seuls des MARKDOWN sont joints dans Zotero ;
- désactivation ≠ destruction : delete_file false, delete_llm_cache false,
  la source et le cache d'extraction LLM survivent, réactiver est gratuit ;
- le DELETE et la réactivation LightRAG sont ASYNCHRONES : le script
  poller jusqu'à disparition/réapparition réelle, ne pas couper ce
  polling sinon les écarts fantômes s'accumulent.

Usage :
  python3 miroir.py [--port N] [--rag-dir RAG/]     # dry-run, rien n'est écrit
  python3 miroir.py sync [--port N] [--rag-dir RAG/]  # applique les écarts

Environnement :
  ZOTERO_API_KEY    clé API Zotero (lecture/écriture sur le groupe)
  ZOTERO_GROUP_ID   ID de la bibliothèque de groupe du profil
  LIGHTRAG_API_KEY  clé de l'instance (sinon lue dans RAG/.env du dépôt,
                    trouvé via --rag-dir ou le dossier courant)
  LIGHTRAG_PORT     port de l'instance (défaut 9621)
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ZAPI = "https://api.zotero.org"
COLLECTION_NAME = os.environ.get("RAG_COLLECTION_NAME", "RAG")


def env(name):
    v = os.environ.get(name)
    if not v:
        sys.exit(f"variable d'environnement manquante : {name}")
    return v


ZKEY = env("ZOTERO_API_KEY")
ZGROUP = env("ZOTERO_GROUP_ID")
ZLIB = f"{ZAPI}/groups/{ZGROUP}"
ZH = {"Zotero-API-Key": ZKEY, "Zotero-API-Version": "3"}


def lr_key(rag_dir):
    """Clé de l'instance : LIGHTRAG_API_KEY, sinon le .env privé du dépôt.

    Candidats : --rag-dir, le dossier courant, puis le clone officiel
    doctrine (~/.narragora/narragora/narragora-documentation/narragora-documentation/narragora-documentation/RAG), présent sur tout poste installé.
    Une instance locale sans authentification (ni LIGHTRAG_API_KEY ni
    AUTH_ACCOUNTS dans son .env) tourne sans clé : None est alors légitime,
    aucune requête n'enverra d'en-tête X-API-Key.
    """
    v = os.environ.get("LIGHTRAG_API_KEY")
    if v:
        return v
    candidats = []
    if rag_dir:
        candidats.append(rag_dir)
    candidats.append(os.getcwd())
    candidats.append(os.path.expanduser("~/.narragora/narragora/narragora-documentation/narragora-documentation/narragora-documentation/RAG"))
    for base in candidats:
        p = os.path.join(base, ".env") if os.path.basename(base) != ".env" else base
        if not os.path.isfile(p):
            continue
        m = re.search(r"^LIGHTRAG_API_KEY=(.+)$", open(p).read(), re.M)
        if m:
            k = m.group(1).strip().strip('"').strip("'")
            if k and not k.startswith("#"):
                return k
    return None


def main_cli():
    sync = False
    port = os.environ.get("LIGHTRAG_PORT", "9621")
    rag_dir = None
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        a = args[i]
        if a == "sync":
            sync = True
        elif a == "--port":
            i += 1
            port = args[i]
        elif a == "--rag-dir":
            i += 1
            rag_dir = args[i]
        else:
            sys.exit(f"argument inconnu : {a}")
        i += 1
    return sync, f"http://127.0.0.1:{port}", lr_key(rag_dir)


SYNC, LR_BASE, LRKEY = main_cli()
LR_SOURCES = None  # archive locale optionnelle : --rag-dir sert de préfixe de repli


# ---------------- Zotero : lecture ----------------

def zget(url):
    req = urllib.request.Request(url, headers=ZH)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def zpaged(path, params=""):
    out, start = [], 0
    while True:
        rep = zget(f"{ZLIB}{path}?limit=100&start={start}&format=json{params}")
        if not rep:
            break
        out.extend(rep)
        if len(rep) < 100:
            break
        start += 100
    return out


def cle_collection():
    """Le dossier « RAG » de la bibliothèque, résolu par NOM.

    La clé de collection change d'une bibliothèque à l'autre (une par
    enquête), le nom est porté par la doctrine. Résolu à chaque exécution.
    """
    for c in zpaged("/collections"):
        if c["data"]["name"] == COLLECTION_NAME:
            return c["key"]
    sys.exit(f"dossier « {COLLECTION_NAME} » introuvable dans groups/{ZGROUP}")


def etat_zotero():
    """{slug: {'fichier':, 'key':, 'item':}} — PRÉSENCE = ACTIVATION.

    Une seule passe sur /collections/<key>/items (les attachments enfants
    y sont inclus). Seules les pièces jointes .md comptent, la pièce jointe
    fait foi. Un slug vu deux fois est un doublon signalé, le premier gagne.
    """
    etat = {}
    for it in zpaged(f"/collections/{cle_collection()}/items"):
        d = it["data"]
        if d.get("itemType") != "attachment" or d.get("deleted"):
            continue
        fn = d.get("filename") or ""
        if not fn.lower().endswith(".md"):
            continue
        slug = os.path.splitext(fn)[0]
        if slug in etat:
            print(f"! doublon ignoré dans « {COLLECTION_NAME} » : {fn}")
            continue
        etat[slug] = {"fichier": fn, "key": it["key"], "item": it}
    return etat


def ztelecharge_md(ent, fichier_cible):
    """Télécharge la pièce jointe .md de Zotero sur le disque local."""
    req = urllib.request.Request(f"{ZLIB}/items/{ent['key']}/file", headers=ZH)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with open(fichier_cible, "wb") as f:
        f.write(data)
    return fichier_cible


# ---------------- LightRAG : état + actions ----------------

def lr_req(path, payload=None, method=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(LR_BASE + path, data=data, method=method or ("POST" if data else "GET"))
    if LRKEY:
        req.add_header("X-API-Key", LRKEY)
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=300) as fp:
            return fp.status, json.loads(fp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode() or "{}")
        except Exception:
            return e.code, {}


def etat_lightrag():
    """{slug: info} — inventaire réel de l'instance (source de vérité)."""
    c, rep = lr_req("/documents/paginated", {"page": 1, "limit": 1000})
    if c != 200:
        sys.exit(f"inventaire LightRAG KO {c} sur {LR_BASE} : {rep}")
    return {os.path.splitext(os.path.basename(d["file_path"]))[0]: d
            for d in rep.get("documents", [])}


def lr_desactive(slug, doc):
    c, r = lr_req("/documents/delete_document",
                  {"doc_ids": [doc["id"]], "delete_file": False, "delete_llm_cache": False},
                  method="DELETE")
    if c != 200:
        sys.exit(f"delete KO {c}: {r}")
    print(f"DÉSACTIVÉ : {doc['file_path']} (source et cache LLM préservés)")


def lr_reactive(slug, zentree):
    """Réactive = réinjecte le texte, téléchargé depuis la pièce jointe Zotero."""
    fn = os.path.basename(zentree["fichier"])
    tmp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_miroir_tmp.md")
    source = ztelecharge_md(zentree, tmp)
    with open(source, "r", encoding="utf-8") as f:
        c, r = lr_req("/documents/texts", {"texts": [f.read()], "file_sources": [fn]})
    os.remove(tmp)
    if c != 200:
        sys.exit(f"réactivation KO {c}: {r}")
    track = r.get("track_id") or (r.get("data") or {}).get("track_id")
    print(f"RÉACTIVÉ : {fn} — extraction en cours (track {track})")


# ---------------- orchestration ----------------

def main(sync=False):
    z = etat_zotero()
    lr = etat_lightrag()
    a_activer = sorted(s for s in z if s not in lr)
    a_desactiver = sorted(s for s in lr if s not in z)
    print(f"Instance : {LR_BASE}")
    print(f"Zotero groups/{ZGROUP} « {COLLECTION_NAME} » : {len(z)} pièces jointes .md")
    print(f"LightRAG : {len(lr)} documents servis")
    print(f"Écarts : {len(a_activer)} à activer, {len(a_desactiver)} à désactiver")
    if not sync:
        for s in a_activer:
            print(f"  + activer    {s} ({z[s]['fichier']})")
        for s in a_desactiver:
            print(f"  - désactiver {s} ({lr[s]['file_path']})")
        return 0
    for s in a_activer:
        print(f"→ activation {s} ...")
        lr_reactive(s, z[s])
        for _ in range(12):  # réactivation ASYNCHRONE : poller
            time.sleep(10)
            if s in etat_lightrag():
                print(f"  réapparition confirmée ({_ * 10 + 10}s)")
                break
        else:
            print("  ! réapparition non confirmée après 120s")
    for s in a_desactiver:
        print(f"→ désactivation {s} ...")
        lr_desactive(s, lr[s])
        for _ in range(30):  # le DELETE est ASYNCHRONE : poller jusqu'à purge réelle
            time.sleep(10)
            if s not in etat_lightrag():
                print(f"  purge confirmée ({_ * 10 + 10}s)")
                break
        else:
            print("  ! purge non confirmée après 300s")
    z2, lr2 = etat_zotero(), etat_lightrag()
    restants = [s for s in z2 if s not in lr2] + [s for s in lr2 if s not in z2]
    print(f"ECARTS RESTANTS APRÈS SYNC : {len(restants)}")
    for s in restants:
        print(f"  ! {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sync=SYNC))
