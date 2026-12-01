#!/usr/bin/env python3
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, "data", "live.json"), encoding="utf-8"))

records = {}  # code -> list of ('W'/'L', gameWins, opp_code, date)
for st in d.get("stages", []):
    for m in st.get("matches", []):
        if m.get("state") != "completed":
            continue
        teams = m.get("teams", [])
        if len(teams) != 2:
            continue
        a, b = teams[0], teams[1]
        for t in teams:
            code = t.get("code")
            out = t.get("outcome")  # 'win'/'loss' au niveau top-level (served live.json)
            gw = t.get("gameWins")
            opp = (b if t is a else a).get("code")
            records.setdefault(code, []).append((out, gw, opp, m.get("startTime", "")[:10]))

for code in ("GEN", "BLG"):
    seq = records.get(code, [])
    w = sum(1 for o, *_ in seq if o == "win")
    l = sum(1 for o, *_ in seq if o == "loss")
    print(f"=== {code} : {w}V - {l}D ({len(seq)} matchs) ===")
    for o, gw, opp, dt in seq:
        print(f"   {dt}  {o:5s} gw={gw}  vs {opp}")
