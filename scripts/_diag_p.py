#!/usr/bin/env python3
"""Affiche les paragraphes sans exactement 1 <strong>."""
import json
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "content/joueur-theshy.json"
with open(path, encoding="utf-8") as f:
    p = json.load(f)
paras = re.findall(r"<p>(.*?)</p>", p["body"], re.S)
for i, x in enumerate(paras):
    n = len(re.findall(r"<strong>", x))
    if n != 1:
        print(i, n, "|", x[:200])
