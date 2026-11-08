#!/usr/bin/env python3
"""Retire l'entree publiee du backlog (joueur-bin)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKLOG = os.path.join(ROOT, "data", "backlog.json")

with open(BACKLOG, encoding="utf-8") as f:
    data = json.load(f)

before = len(data["pages"])
data["pages"] = [p for p in data["pages"] if p.get("slug") != "joueur-bin"]
after = len(data["pages"])

with open(BACKLOG, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"backlog : {before} -> {after} pages")
for p in data["pages"]:
    print("  restant :", p["slug"])
