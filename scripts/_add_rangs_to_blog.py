#!/usr/bin/env python3
"""Ajoute (idempotent) /rangs-league-of-legends/ à content/blog.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "content", "blog.json")
TODAY = "2026-11-22"

ITEM = (
    '<p class="recap-item"><a href="/rangs-league-of-legends/">Rangs League of Legends : '
    'du Fer à Challenger</a> <span class="recap-date">· 2026-11-22</span> — <strong>Points de Ligue</strong>, '
    "divisions, promotions et récompenses de fin de saison.</p>"
)

with open(PATH, encoding="utf-8") as f:
    blog = json.load(f)

body = blog["body"]

if "/rangs-league-of-legends/" in body:
    print("déjà présent — rien à faire")
else:
    anchor = "<h2>Actualités</h2>"
    assert anchor in body, "section Actualités introuvable"
    body = body.replace(anchor, ITEM + anchor, 1)
    blog["body"] = body
    blog["date_modified"] = TODAY
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(blog, f, ensure_ascii=False, indent=2)
    print("✓ content/blog.json : /rangs-league-of-legends/ ajouté")
