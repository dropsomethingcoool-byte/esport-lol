#!/usr/bin/env python3
"""Retire une entrée (par slug) de data/backlog.json — idempotent."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "backlog.json")
slug = sys.argv[1]

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

before = len(data["pages"])
data["pages"] = [p for p in data["pages"] if p.get("slug") != slug]
after = len(data["pages"])

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"backlog : {before} -> {after} pages ({slug} retiré)" if after != before else f"{slug} absent du backlog")
if data["pages"]:
    print("prochaine :", data["pages"][0]["slug"])
