#!/usr/bin/env python3
"""Retire l'entrée 'guide-jinx' de data/backlog.json."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "data", "backlog.json")
with open(p, encoding="utf-8") as f:
    d = json.load(f)
before = len(d["pages"])
d["pages"] = [x for x in d["pages"] if x.get("slug") != "guide-jinx"]
with open(p, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print(f"backlog: {before} -> {len(d['pages'])} pages restantes")
