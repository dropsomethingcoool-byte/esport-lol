#!/usr/bin/env python3
"""Écrit content/rangs-league-of-legends.json (page evergreen « rangs League of Legends »).

Le body est assemblé depuis les fichiers scripts/_rangs_part<NN>.py (listes de
lignes HTML), pour garder chaque fichier petit et relisible.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS_DIR = os.path.join(ROOT, "scripts")
PARTS = ["_rangs_part1.py", "_rangs_part2.py", "_rangs_part3.py", "_rangs_part4.py"]

lines = []
for fn in PARTS:
    path = os.path.join(PARTS_DIR, fn)
    if not os.path.exists(path):
        continue
    ns = {}
    with open(path, encoding="utf-8") as f:
        exec(compile(f.read(), fn, "exec"), ns)
    lines.extend(ns["LINES"])

body = "\n".join(lines)

# --- contrôle : exactement 1 <strong> par paragraphe ---
paras = re.findall(r"<p>(.*?)</p>", body, re.S)
bad = [(i, x[:60], len(re.findall(r"<strong>", x))) for i, x in enumerate(paras) if len(re.findall(r"<strong>", x)) != 1]
for b in bad:
    print("PARA", b)
if bad:
    raise SystemExit("gras à corriger")

page = {
    "slug": "rangs-league-of-legends",
    "type": "article",
    "_keyword": "rangs league of legends",
    "title": "Rangs League of Legends : du Fer à Challenger",
    "meta_title": "Rangs League of Legends : Fer à Challenger",
    "meta_description": "Rangs League of Legends : les 10 paliers de Fer à Challenger, les divisions, les Points de Ligue et les récompenses expliqués simplement.",
    "h1": "Rangs League of Legends",
    "intro": "<p class=\"lead\">Les <strong>rangs league of legends</strong> classent les joueurs du Fer au Challenger, en dix paliers subdivisés. Ce guide détaille chaque rang, les divisions, les Points de Ligue et les récompenses de fin de saison.</p>",
    "silo": "blog",
    "body": body,
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Guide des runes LoL"},
        {"slug": "blog", "anchor": "Blog League of Legends"},
    ],
    "date_modified": "2026-11-22",
    "date_published": "2026-11-22",
}

with open(os.path.join(ROOT, "content", "rangs-league-of-legends.json"), "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("écrit content/rangs-league-of-legends.json")
print("mots body (validation) :", len(re.sub(r"<[^>]+>", " ", body).split()))
