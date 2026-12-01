#!/usr/bin/env python3
"""Met à jour la section « Demi-finales et finale » du planning : BLG 3-1 T1, finale Gen.G vs BLG."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "content", "planning.json")
d = json.load(open(p, encoding="utf-8"))
body = d["body"]

old2 = (
    '<p>La seconde <strong>demi-finale</strong> oppose <strong>T1</strong> à <strong>Bilibili Gaming</strong> le '
    '<strong>dimanche 8 novembre</strong> à 23h : le vainqueur rejoint Gen.G en finale. '
    'Retrouvez notre <a href="/t1-vs-blg-pronostic/">pronostic T1 vs BLG</a>.</p>'
)
new2 = (
    '<p>La seconde <strong>demi-finale</strong> a vu <strong>Bilibili Gaming</strong> dominer <strong>T1</strong> '
    '3-1 (dimanche 8 novembre) : BLG rejoint <strong>Gen.G</strong> en finale.</p>'
)

old3 = (
    '<p>La <strong>finale des Worlds 2026</strong> se tiendra le <strong>samedi 14 novembre</strong> : '
    'Gen.G y affrontera le vainqueur de T1 – Bilibili Gaming. '
    'Suivez le parcours complet sur la page des <a href="/resultats/">résultats des Worlds</a>.</p>'
)
new3 = (
    '<p>La <strong>finale des Worlds 2026</strong> se tiendra le <strong>samedi 14 novembre</strong> à 20h : '
    '<strong>Gen.G Esports</strong> y affrontera <strong>Bilibili Gaming</strong>. '
    'Retrouvez notre <a href="/gen-vs-blg-pronostic/">pronostic Gen.G vs BLG</a>. '
    'Suivez le parcours complet sur la page des <a href="/resultats/">résultats des Worlds</a>.</p>'
)

for tag, old, new in (("para2", old2, new2), ("para3", old3, new3)):
    if body.count(old) != 1:
        raise SystemExit(f"✗ [{tag}] occurrence = {body.count(old)} (attendu 1)")
    body = body.replace(old, new)

d["body"] = body
d["date_modified"] = "2026-11-09"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("[ok] planning.json mis à jour (demi-finales + finale)")
