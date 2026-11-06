#!/usr/bin/env python3
"""Fixe _write_showmaker.py : chaque bloc paragraphe doit ouvrir <p>.

Le script d'origine n'écrivait que des </p> fermants. On insère un `<p>` en
tête de chaque bloc `body += (` qui contient la fin d'un paragraphe, sauf si
le bloc commence déjà par une balise ouvrante <p>.
"""
import re

PATH = "scripts/_write_showmaker.py"
src = open(PATH, encoding="utf-8").read()

lines = src.splitlines(keepends=True)
out = []
i = 0
inserted = 0
while i < len(lines):
    line = lines[i]
    out.append(line)
    if line.strip() == "body += (":
        # find first content line of the block
        j = i + 1
        while j < len(lines) and lines[j].strip() in ("", ")"):
            j += 1
        if j < len(lines):
            content = lines[j]
            if "<p>" not in content and "player-hero" not in content:
                # insert <p> at the start of the string literal
                m = re.match(r'(\s*)(f?)(["\'])(.*)$', content, re.S)
                if m:
                    indent, fpre, q, rest = m.groups()
                    new = f"{indent}{fpre}{q}<p>{rest}"
                    lines[j] = new
                    inserted += 1
                    # recompute out (we already appended original)
                    out[-1] = line
                    out.append(new)
                    i = j + 1
                    continue
    i += 1

src2 = "".join(out)
open(PATH, "w", encoding="utf-8").write(src2)
print("balises <p> insérées :", inserted)
