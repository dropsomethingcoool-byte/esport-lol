#!/usr/bin/env python3
"""Vérifie que les pages phase finale contiennent les chaînes clés attendues."""
import urllib.request
import socket

# Force IPv4 (VPN) — par sécurité
_orig = socket.getaddrinfo
def _v4(host, port, family=0, type=0, proto=0, flags=0):
    return _orig(host, port, socket.AF_INET, type, proto, flags)
socket.getaddrinfo = _v4

CHECKS = [
    ("https://esport-lol.com/quarts-de-finale-worlds-2026/",
     ["qui sort vainqueur", "Invictus Gaming a éliminé Top Esports 3-1", "Dplus KIA"]),
    ("https://esport-lol.com/ig-vs-lyon-resume/",
     ["Invictus Gaming", "2 – 1", "swiss stage"]),
    ("https://esport-lol.com/tirage-au-sort-worlds-2026/",
     ["bracket de la phase finale", "Invictus Gaming qualifié"]),
    ("https://esport-lol.com/de/viertelfinale-worlds-2026/",
     ["Wer kommt weiter", "3:1", "Halbfinale"]),
]


def main():
    for url, keys in CHECKS:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
        missing = [k for k in keys if k not in html]
        status = "OK" if not missing else f"MISSING {missing}"
        print(f"{status}  {url}")


if __name__ == "__main__":
    main()
