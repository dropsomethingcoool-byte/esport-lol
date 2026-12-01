#!/usr/bin/env python3
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, "content", "t1-vs-kc-pronostic.json"), encoding="utf-8"))
print("=== META ===")
print("title:", d["title"])
print("meta_title:", d["meta_title"], "(%d c)" % len(d["meta_title"]))
print("meta_desc:", d["meta_description"], "(%d c)" % len(d["meta_description"]))
print("h1:", d["h1"])
print("intro:", d["intro"])
print()
print("=== BODY ===")
# séparer sur les balises pour lisibilité
b = d["body"]
import re
b = re.sub(r">(?!\n)", ">\n", b)
b = re.sub(r"\n+", "\n", b)
print(b)
