#!/usr/bin/env python3
"""Retire (idempotent) l'entrée « meilleurs-champions-adc » de data/backlog.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "backlog.json")

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

before = len(data["pages"])
data["pages"] = [p for p in data["pages"] if p.get("slug") != "meilleurs-champions-adc"]

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"backlog : {before} -> {len(data['pages'])} pages")
print("prochaine :", data["pages"][0]["slug"] if data["pages"] else "(vide)")
