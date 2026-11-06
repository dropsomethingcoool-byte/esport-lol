#!/usr/bin/env python3
"""Ajoute la section 'Regarder X en direct' (embed Twitch OTP click-to-load)
   + optimise le mot-clé 'en direct' sur les pages pronostic de match."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

def stream_section(team_a, team_b):
    return (
        "<h2>Regarder {a} vs {b} en direct</h2>\n"
        "<h3>Le stream OTP en direct</h3>\n"
        "<p>Le choc <strong>{a} vs {b}</strong> est diffusé en direct sur la chaîne OTP. Cliquez sur le lecteur pour charger le stream.</p>\n"
        "<figure class=\"stream\">\n"
        "<div class=\"stream-head\"><span class=\"stream-name\">OTP LoL</span><span class=\"stream-tag\">Français · En direct</span></div>\n"
        "<div class=\"stream-frame\"><iframe src=\"https://player.twitch.tv/?channel=otplol_&amp;parent=esport-lol.com&amp;parent=www.esport-lol.com&amp;muted=true\" title=\"Regarder {a} vs {b} en direct sur OTP\" allowfullscreen loading=\"lazy\"></iframe></div>\n"
        "<figcaption>Stream OTP LoL — commentaire français.</figcaption>\n"
        "</figure>\n"
        "<h3>Comment regarder en direct ?</h3>\n"
        "<p>Le match est diffusé en <strong>direct</strong> sur la chaîne OTP LoL, disponible ci-dessus sans inscription.</p>\n"
    ).format(a=team_a, b=team_b)

COUNTDOWN = '<p class="live-countdown" id="live-countdown"></p>\n'

pages = {
    "t1-vs-kc-pronostic": {
        "title": "T1 vs KC en direct : cotes, pronostic et compositions",
        "meta_title": "T1 vs KC en direct : cotes, pronostic et compositions",
        "h1": "T1 vs KC en direct : cotes, pronostic et compositions",
        "meta_description": "T1 vs KC en direct : cotes BetNinja (vainqueur et maps), compositions et diffusion en direct du choc des Worlds 2026. Bonus 75 % jusqu'à 500 €.",
        "intro": "<p class=\"lead\">Notre <strong>pronostic T1 vs KC</strong> en direct pour ce quart de finale des Worlds 2026 : cotes BetNinja, compositions, forme des deux équipes et notre pari.</p>",
        "a": "T1", "b": "KC",
    },
    "gen-vs-ig-pronostic": {
        "title": "GEN vs IG en direct : pronostic et analyse du choc",
        "meta_title": "GEN vs IG en direct : pronostic et analyse du choc",
        "h1": "GEN vs IG en direct : pronostic et analyse du choc",
        "meta_description": "GEN vs IG en direct : pronostic, forme des équipes et diffusion en direct du choc des Worlds 2026. Cotes et bonus 75 % jusqu'à 500 € sur BetNinja.",
        "intro": "<p class=\"lead\">Notre <strong>pronostic GEN vs IG</strong> en direct pour ce quart de finale des Worlds 2026 : forme des deux équipes, confrontation directe et notre pari.</p>",
        "a": "GEN", "b": "IG",
    },
}

for slug, cfg in pages.items():
    path = os.path.join(CONTENT, slug + ".json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)

    for k in ("title", "meta_title", "h1", "meta_description", "intro"):
        d[k] = cfg[k]

    body = d["body"]
    if "Regarder" in body and "stream-frame" in body:
        print(f"[skip] {slug} : stream déjà présent")
        continue
    if COUNTDOWN not in body:
        print(f"[ERR] {slug} : marqueur countdown introuvable")
        continue
    d["body"] = body.replace(COUNTDOWN, COUNTDOWN + stream_section(cfg["a"], cfg["b"]), 1)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

    print(f"[ok] {slug}")
    print(f"     meta_title={len(cfg['meta_title'])}c  meta_desc={len(cfg['meta_description'])}c")
