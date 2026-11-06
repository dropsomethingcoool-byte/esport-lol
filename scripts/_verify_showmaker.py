#!/usr/bin/env python3
"""Vérifie en ligne la page ShowMaker (statut, paragraphes, liens, alt)."""
import re
import urllib.request

URL = "https://esport-lol.com/joueur-showmaker/"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; esport-lol-check)"})
with urllib.request.urlopen(req, timeout=30) as r:
    status = r.status
    html = r.read().decode("utf-8", "replace")

m = re.search(r"<main.*?</main>", html, re.S)
body = m.group(0) if m else html

print("HTTP", status)
print("open <p> :", len(re.findall(r"<p[ >]", body)), "| </p> :", body.count("</p>"))
print("strong :", body.count("<strong>"))
print("liens internes :", sorted(set(re.findall(r'href="(/(?:equipe-dplus-kia|joueurs|joueurs-a-suivre-worlds-2026)/)"', body))))
print("h1 :", (re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S) or [None, "?"])[1].strip()[:60])
print("title :", (re.search(r"<title>(.*?)</title>", html, re.S) or [None, "?"])[1].strip())
print("alt photo :", ("ShowMaker, Midlane de Dplus Kia" in html))
print("mots (main) :", len(re.sub(r"<[^>]+>", " ", body).split()))
print("sitemap contient la page :", "joueur-showmaker" in urllib.request.urlopen(
    urllib.request.Request("https://esport-lol.com/sitemap.xml",
                           headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "replace"))
