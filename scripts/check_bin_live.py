#!/usr/bin/env python3
"""Verifie que la page joueur-bin est bien servie (titre, hero, liens) — sans curl."""
import urllib.request

URLS = {
    "page": "https://esport-lol.com/joueur-bin/",
    "hub": "https://esport-lol.com/joueurs/",
}

for label, url in URLS.items():
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    print(f"— {label} {url} ({len(html)} octets)")
    for needle in ("player-hero", "Bin", "bin.webp", "equipe-bilibili-gaming"):
        print(f"    {needle}: {'OK' if needle in html else 'ABSENT'}")
