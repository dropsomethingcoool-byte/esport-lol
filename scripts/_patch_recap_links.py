#!/usr/bin/env python3
"""Ajoute les liens équipes (team-*) aux récaps DE existants, via le champ code (stable)."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

# code -> (slug, nom) depuis les pages team DE
teams = {}
for fn in os.listdir(CONTENT):
    if fn.startswith("team-") and fn.endswith(".json"):
        d = json.load(open(os.path.join(CONTENT, fn), encoding="utf-8"))
        if d.get("lang") == "de" and d.get("code"):
            teams[d["code"].upper()] = (d["slug"], d.get("name", d["code"]))

patched = 0
for fn in os.listdir(CONTENT):
    if not fn.endswith("-zusammenfassung.json"):
        continue
    path = os.path.join(CONTENT, fn)
    d = json.load(open(path, encoding="utf-8"))
    m = re.match(r"(.+)-vs-(.+)-zusammenfassung", d.get("slug", ""))
    if not m:
        continue
    related = d.get("related", [])
    existing = {r.get("slug") for r in related}
    changed = False
    for code in (m.group(1).upper(), m.group(2).upper()):
        if code in teams and teams[code][0] not in existing:
            related.append({"slug": teams[code][0], "anchor": f"Teamporträt {teams[code][1]}"})
            changed = True
    if changed:
        d["related"] = related
        json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        patched += 1

print(f"✓ {patched} récaps patchés avec liens équipes")
