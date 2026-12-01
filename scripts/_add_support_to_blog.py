#!/usr/bin/env python3
"""Ajoute (idempotent) /meilleurs-champions-support/ à content/blog.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "content", "blog.json")
TODAY = "2026-11-20"

ITEM = (
    '<p class="recap-item"><a href="/meilleurs-champions-support/">Meilleurs champions support LoL : '
    'le guide par profil</a> <span class="recap-date">· 2026-11-20</span> — <strong>engage</strong>, '
    "enchanters, tanks protecteurs et mages pour dominer la bot lane.</p>"
)

with open(PATH, encoding="utf-8") as f:
    blog = json.load(f)

body = blog["body"]

if "/meilleurs-champions-support/" in body:
    print("déjà présent — rien à faire")
else:
    anchor = '<h2>Actualités</h2>'
    assert anchor in body, "section Actualités introuvable"
    body = body.replace(anchor, ITEM + anchor, 1)
    blog["body"] = body
    blog["date_modified"] = TODAY
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(blog, f, ensure_ascii=False, indent=2)
    print("✓ content/blog.json : /meilleurs-champions-support/ ajouté")
