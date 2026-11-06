#!/usr/bin/env python3
"""Retire joueur-showmaker de data/backlog.json (page publiée)."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
PATH = os.path.join(ROOT, "data", "backlog.json")
TARGET = "joueur-showmaker"

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

before = len(data["pages"])
data["pages"] = [p for p in data["pages"] if p.get("slug") != TARGET]
after = len(data["pages"])

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"backlog : {before} -> {after} pages restantes")
print("suivante :", data["pages"][0]["slug"] if data["pages"] else "(vide)")
