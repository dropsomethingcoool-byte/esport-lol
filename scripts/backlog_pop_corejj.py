#!/usr/bin/env python3
"""Retire joueur-corejj de data/backlog.json (entrée publiée)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "data", "backlog.json")

with open(path, encoding="utf-8") as f:
    data = json.load(f)

before = len(data.get("pages", []))
data["pages"] = [p for p in data.get("pages", []) if p.get("slug") != "joueur-corejj"]

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"backlog : {before} -> {len(data['pages'])} entrées")
print("restantes :", [p["slug"] for p in data["pages"]])
