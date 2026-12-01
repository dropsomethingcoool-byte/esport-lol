#!/usr/bin/env python3
"""Remplace l'entrée « T1 vs KC pronostic » (passée) par la finale Gen.G vs BLG dans blog.json Actualités."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "content", "blog.json")
d = json.load(open(p, encoding="utf-8"))
body = d["body"]

old = (
    '<p><a href="/t1-vs-kc-pronostic/">T1 vs KC : pronostic et analyse du choc</a> '
    '— notre pronostic pour ce quart de finale des Worlds 2026.</p>'
)
new = (
    '<p><a href="/gen-vs-blg-pronostic/">Finale Worlds 2026 : Gen.G vs BLG, pronostic et cotes</a> '
    '— notre <strong>pronostic</strong> et les cotes BetNinja de la finale.</p>'
)

if body.count(old) != 1:
    raise SystemExit(f"✗ occurrence = {body.count(old)} (attendu 1)")
body = body.replace(old, new)
d["body"] = body
d["date_modified"] = "2026-11-09"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("[ok] blog.json : entrée finale ajoutée aux Actualités (T1 vs KC retirée)")
