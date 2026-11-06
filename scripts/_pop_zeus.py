#!/usr/bin/env python3
"""Retire la première entrée (joueur-zeus) de data/backlog.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "backlog.json")

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

before = len(data["pages"])
removed = data["pages"].pop(0)
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✓ retiré {removed['slug']} — {before} -> {len(data['pages'])} restants")
