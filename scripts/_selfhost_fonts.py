#!/usr/bin/env python3
"""Self-host les Google Fonts (woff2) -> assets/fonts/ + assets/css/fonts.css.

Télécharge la CSS Google Fonts (UA moderne -> woff2), ne garde que les subsets
latin + latin-ext (FR/DE), réécrit les URL en local. RGPD + perf (pas de CDN Google).
"""
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS_DIR = os.path.join(ROOT, "assets", "fonts")
CSS_OUT = os.path.join(ROOT, "assets", "css", "fonts.css")

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

URL = ("https://fonts.googleapis.com/css2?"
       "family=Newsreader:ital,opsz,wght@0,6..72,300..800;1,6..72,300..800&"
       "family=Archivo:wght@400;500;600;700&"
       "family=Space+Mono:wght@400;700&display=swap")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def main():
    css = fetch(URL)
    blocks = re.findall(r"@font-face\s*\{[^}]+\}", css)

    out_blocks = []
    files = set()
    for b in blocks:
        # subset = comment /* latin */ juste avant unicode-range
        m = re.search(r"/\*\s*([\w-]+)\s*\*/\s*unicode-range", b)
        subset = m.group(1) if m else "latin"
        if subset not in ("latin", "latin-ext"):
            continue
        for u in re.findall(r"url\((https://fonts.gstatic.com/[^)]+)\)", b):
            fname = os.path.basename(u)
            files.add((u, fname))
            b = b.replace(u, f"/assets/fonts/{fname}")
        out_blocks.append(b)

    os.makedirs(FONTS_DIR, exist_ok=True)
    for u, fname in sorted(files):
        dest = os.path.join(FONTS_DIR, fname)
        if not os.path.exists(dest):
            data = urllib.request.urlopen(
                urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60
            ).read()
            with open(dest, "wb") as f:
                f.write(data)
            print(f"  ✓ {fname} ({len(data)//1024} Ko)")

    with open(CSS_OUT, "w", encoding="utf-8") as f:
        f.write("/* Fontes auto-hébergées (local, RGPD-friendly) */\n")
        f.write("\n".join(out_blocks))
        f.write("\n")
    print(f"✓ {len(out_blocks)} @font-face -> {os.path.relpath(CSS_OUT, ROOT)}")


if __name__ == "__main__":
    main()
