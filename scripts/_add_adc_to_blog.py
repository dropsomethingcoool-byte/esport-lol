#!/usr/bin/env python3
"""Ajoute (idempotent) /meilleurs-champions-adc/ à la section « Guides » de content/blog.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "content", "blog.json")
TODAY = "2026-11-19"

ITEM = (
    '<p class="recap-item"><a href="/meilleurs-champions-adc/">Meilleurs champions ADC LoL : le classement par profil</a> '
    '<span class="recap-date">· 2026-11-19</span> — <strong>hypercarry</strong>, ADC de contrôle '
    "et picks mobiles pour dominer la bot lane.</p>"
)

with open(PATH, encoding="utf-8") as f:
    blog = json.load(f)

body = blog["body"]

if "/meilleurs-champions-adc/" in body:
    print("déjà présent — rien à faire")
else:
    anchor = '<h2>Actualités</h2>'
    assert anchor in body, "section Actualités introuvable"
    body = body.replace(anchor, ITEM + anchor, 1)
    blog["body"] = body
    blog["date_modified"] = TODAY
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(blog, f, ensure_ascii=False, indent=2)
    print("✓ content/blog.json : /meilleurs-champions-adc/ ajouté aux Guides")
