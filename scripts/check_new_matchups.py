#!/usr/bin/env python3
"""Watchdog no_agent — signale quand un match de phase finale (knockouts) devient
réel (TBD -> équipes fixées) et qu'aucune page pronostic n'existe encore.

Flux (100 % déterministe, stdlib uniquement) :
  1. lit le live.json frais servi par le site (curl -4, robuste même VPN actif)
  2. repère les matchs knockouts désormais réels (plus de TBD)
  3. ignore ceux qui ont déjà une page pronostic OU déjà signalés (état persistant)
  4. alerte (stdout) les nouveaux matchups + mémorise

Sortie : message d'alerte si nouveau matchup, RIEN sinon (silencieux -> cron no_agent).
"""
import json
import os
import subprocess
from datetime import datetime, timezone, timedelta

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
CONTENT = os.path.join(ROOT, "content")
STATE = os.path.join(ROOT, "data", "seen_matchups.json")
LIVE_URL = "https://esport-lol.com/live.json"


def get_live():
    # 1) live.json frais servi par le site (curl -4 : fiable même quand le VPN est actif)
    try:
        r = subprocess.run(
            ["curl", "-4", "-s", "--max-time", "20", LIVE_URL],
            capture_output=True, text=True, timeout=30,
        )
        if r.returncode == 0 and r.stdout.strip():
            d = json.loads(r.stdout)
            if d.get("stages"):
                return d
    except Exception:
        pass
    # 2) fallback : copie locale
    lp = os.path.join(ROOT, "data", "live.json")
    if os.path.exists(lp):
        try:
            with open(lp, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return None


def load_state():
    if os.path.exists(STATE):
        try:
            with open(STATE, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"seen": {}}


def save_state(st):
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=2)


def pronostic_exists(a, b):
    for x, y in ((a, b), (b, a)):
        p = os.path.join(CONTENT, f"{x.lower()}-vs-{y.lower()}-pronostic.json")
        if os.path.exists(p):
            return True
    return False


def fmt_date(iso):
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        dt = dt.astimezone(timezone(timedelta(hours=1)))  # heure de Paris
        months = ["janvier", "février", "mars", "avril", "mai", "juin",
                  "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
        return f"{dt.day} {months[dt.month - 1]} à {dt.hour:02d}h{dt.minute:02d}"
    except Exception:
        return ""


def main():
    live = get_live()
    if not live:
        return  # pas de données -> silencieux
    st = load_state()
    alerts = []
    for s in live.get("stages", []):
        if s.get("slug") != "knockouts":
            continue
        for m in s.get("matches", []):
            if m.get("state") not in ("unstarted", "inProgress"):
                continue  # match terminé -> géré par les récaps, pas par un pronostic
            teams = m.get("teams", [])
            codes = [t.get("code") for t in teams]
            if len(codes) != 2:
                continue
            if any(not c or c == "TBD" for c in codes):
                continue  # encore indéterminé
            mid = str(m.get("id"))
            if st.get("seen", {}).get(mid):
                continue
            if pronostic_exists(codes[0], codes[1]):
                st.setdefault("seen", {})[mid] = True  # déjà couvert
                continue
            alerts.append((codes[0], codes[1], m.get("startTime")))
            st.setdefault("seen", {})[mid] = True
    save_state(st)

    if not alerts:
        return  # silencieux

    lines = ["🔥 Match de phase finale fixé — page pronostic à créer :"]
    for a, b, t in alerts:
        date = f" ({fmt_date(t)})" if fmt_date(t) else ""
        lines.append(f"• {a} vs {b}{date}")
        lines.append(f"    python3 scripts/new_pronostic.py --a {a} --b {b}")
    lines.append("Puis envoie les cotes BetNinja pour compléter.")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
