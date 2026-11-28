#!/usr/bin/env python3
"""miroir_cron.py — wrapper à croner (sans LLM, zéro token), hérité du VPS.

Lance miroir.py sync sous verrou flock (un seul sync à la fois, une
réactivation peut durer des minutes). Sortie VIDE si l'état est sain,
exit 1 + journal si échec ou écarts restants. À brancher sur un job cron
Hermes no_agent, failure-deliver all : on n'est alerté que sur l'écart.

Chaque profil vise SA bibliothèque (ZOTERO_GROUP_ID de son environnement)
et SON instance (LIGHTRAG_PORT du job), le script reste le même pour tous.
"""
import fcntl
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOCK = os.path.join(HERE, "miroir.lock")
MIROIR = os.path.join(HERE, "miroir.py")

lock = open(LOCK, "w")
try:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    sys.exit(0)  # un sync tourne encore : ne rien doubler

p = subprocess.run([sys.executable, MIROIR, "sync"], env=os.environ.copy(),
                   capture_output=True, text=True, timeout=3500)
out = (p.stdout or "") + (p.stderr or "")

if p.returncode != 0 or "ECARTS RESTANTS APRÈS SYNC : 0" not in out:
    print(out[-2000:])
    sys.exit(1)

# sync saine : ne journaliser que les actions réellement jouées (souvent rien)
for l in out.splitlines():
    if l.startswith(("→", "  purge", "  réapp")):
        print(l)
sys.exit(0)
