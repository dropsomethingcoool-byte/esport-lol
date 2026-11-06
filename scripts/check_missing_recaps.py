#!/usr/bin/env python3
"""Diff : liste les matchs terminés (live.json) sans récap FR/DE.

Convention de slug : <winner>-vs-<loser>-resume (fr) / -zusammenfassung (de),
winner = outcome "win". Matching insensible aux variantes de code (c9/cloud9, fur/furia…).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

# code API -> tokens de slug possibles
TOKENS = {
    "TES": ["tes"], "IG": ["ig"], "BLG": ["blg"], "HLE": ["hle"], "KC": ["kc"],
    "MKOI": ["mkoi"], "LYON": ["lyon"], "LYN": ["lyon"], "LOS": ["los"], "TSW": ["tsw"],
    "TLAW": ["tlaw", "tl"], "TL": ["tlaw", "tl"], "GEN": ["gen"], "G2": ["g2"],
    "DK": ["dk"], "T1": ["t1"], "CFO": ["cfo"], "AL": ["al"], "MVK": ["mvk"],
    "FUR": ["fur", "furia"], "C9": ["cloud9", "c9"],
}


def main():
    live = json.load(open(os.path.join(ROOT, "data", "live.json"), encoding="utf-8"))

    # slugs existants (basename sans .json)
    slugs = set()
    for fn in os.listdir(CONTENT):
        if fn.endswith(".json"):
            slugs.add(fn[:-5])

    def has_recap(team_a, team_b, lang):
        suf = "resume" if lang == "fr" else "zusammenfassung"
        ta = set(TOKENS.get(team_a["code"], [team_a["code"].lower()]))
        tb = set(TOKENS.get(team_b["code"], [team_b["code"].lower()]))
        for s in slugs:
            if not s.endswith("-" + suf):
                continue
            base = s[: -len("-" + suf)]
            parts = base.split("-vs-")
            if len(parts) != 2:
                continue
            p0, p1 = parts
            if (p0 in ta and p1 in tb) or (p0 in tb and p1 in ta):
                return True
        return False

    # collecter les confrontations terminées (dédupliquées par paire d'équipes)
    seen = set()
    rows = []
    for m in live.get("results", []):
        if m.get("state") != "completed":
            continue
        teams = [t for t in m.get("teams", []) if t.get("code") not in ("TBD", "", None)]
        if len(teams) < 2:
            continue
        winner = next((t for t in teams if t.get("outcome") == "win"), None)
        loser = next((t for t in teams if t.get("outcome") == "loss"), None)
        if not winner or not loser:
            continue
        key = tuple(sorted([winner["code"], loser["code"]]))
        if key in seen:
            continue
        seen.add(key)
        rows.append((m.get("startTime", "")[:10], winner, loser))

    rows.sort(key=lambda r: r[0], reverse=True)

    missing_fr = []
    missing_de = []
    print(f"{'date':<12} {'win':<5} {'score':<6} {'lose':<5}  FR         DE")
    print("-" * 60)
    for date, w, l in rows:
        score = f"{w.get('gameWins')}-{l.get('gameWins')}"
        fr = has_recap(w, l, "fr")
        de = has_recap(w, l, "de")
        print(f"{date:<12} {w['code']:<5} {score:<6} {l['code']:<5}  {'OK' if fr else 'MANQUANT':<10} {'OK' if de else 'MANQUANT'}")
        if not fr:
            missing_fr.append((date, w, l))
        if not de:
            missing_de.append((date, w, l))

    print()
    print("=== MANQUANTS FR ===", len(missing_fr))
    for date, w, l in missing_fr:
        print(f"  {date}  {w['name']} ({w['code']}) bat {l['name']} ({l['code']}) {w.get('gameWins')}-{l.get('gameWins')}")
    print("=== MANQUANTS DE ===", len(missing_de))
    for date, w, l in missing_de:
        print(f"  {date}  {w['name']} ({w['code']}) {w.get('gameWins')}-{l.get('gameWins')} {l['name']} ({l['code']})")


if __name__ == "__main__":
    main()
