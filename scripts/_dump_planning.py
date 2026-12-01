#!/usr/bin/env python3
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, "content", "planning.json"), encoding="utf-8"))
print("=== BODY (planning.json) ===")
print(d["body"])
