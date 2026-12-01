#!/usr/bin/env python3
import re, subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for fn in ["templates/base.html", "templates/base_de.html"]:
    t = open(os.path.join(ROOT, fn), encoding="utf-8").read()
    scripts = re.findall(r"<script>(.*?)</script>", t, re.S)
    combined = "\n;\n".join(scripts)
    open("/tmp/popup_check.js", "w").write(combined)
    r = subprocess.run(["node", "--check", "/tmp/popup_check.js"], capture_output=True, text=True)
    ok = "OK" if r.returncode == 0 else "ERREUR"
    print(f"{fn}: {ok} ({len(scripts)} scripts)")
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(1)
print("✓ JS inline valide (node --check)")
