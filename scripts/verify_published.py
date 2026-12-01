#!/usr/bin/env python3
"""Vérifie que la page déployée contient bien l'article (titre + intro)."""
import urllib.request

url = "https://esport-lol.com/combien-de-temps-pour-monter/"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
checks = {
    "title": "Combien de temps pour monter LOL",
    "h1": "Combien de temps pour monter en rank LoL",
    "h2_temps": "Les variables qui font varier le temps de progression",
    "link_rangs": 'href="/rangs-league-of-legends/"',
    "link_tier": 'href="/tier-list-lol/"',
}
for k, v in checks.items():
    print(("OK  " if v in html else "MISS"), k)
print("taille HTML :", len(html), "octets")
