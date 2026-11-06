#!/usr/bin/env python3
"""Retire joueur-theshy de data/backlog.json."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
path = os.path.join(ROOT, "data", "backlog.json")
with open(path, encoding="utf-8") as f:
    data = json.load(f)
before = len(data["pages"])
data["pages"] = [p for p in data["pages"] if p["slug"] != "joueur-theshy"]
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"backlog : {before} -> {len(data['pages'])} pages")
