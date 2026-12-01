#!/usr/bin/env python3
"""Crée la page pronostic de la finale Worlds 2026 : Gen.G vs BLG.

Page sur-optimisée pour les mots-clés « blg geng pronostic / direct / regarder ».
Écrit content/gen-vs-blg-pronostic.json + ajoute au silo « Pronostics » de data/nav.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
NAV_PATH = os.path.join(ROOT, "data", "nav.json")

SLUG = "gen-vs-blg-pronostic"
A, B = "GEN", "BLG"
NA, NB = "Gen.G Esports", "Bilibili Gaming"

GEN_LOGO = "https://static.lolesports.com/teams/1773829250929_GENGLOGO_GOLD.png"
BLG_LOGO = "https://static.lolesports.com/teams/1682322954525_Bilibili_Gaming_logo_20211.png"

TWITCH_URL = ("https://player.twitch.tv/?channel=otplol_&amp;parent=esport-lol.com"
              "&amp;parent=www.esport-lol.com&amp;muted=true")


def cta_box(label):
    return (
        '<div class="cta-affiliate"><div class="cta-box">\n'
        '<span class="cta-bonus">Bonus de dépôt 75 % jusqu\'à 500 €</span>\n'
        '<div class="cta-box-title">Parier sur la finale Gen.G vs BLG</div>\n'
        f'{label}\n'
        '<a class="cta-btn" href="/parier-worlds-lol/" data-go="L2dvL2xvbA==" '
        'rel="nofollow sponsored noopener" target="_blank">Parier sur la finale '
        '<span class="cta-arrow">→</span></a>\n'
        '<p class="cta-disclosure">Interdit aux moins de 18 ans · Jouer comporte des risques · Lien partenaire.</p>\n'
        '</div></div>\n'
    )


def body():
    hero = (
        '<div class="matchup-hero">\n'
        f'<div class="matchup-team"><img class="matchup-logo" src="{GEN_LOGO}" alt="Logo Gen.G Esports — Worlds 2026" loading="lazy"><span class="matchup-name">Gen.G Esports</span></div>\n'
        '<div class="matchup-score"><span class="matchup-score-val">VS</span><span class="matchup-score-label">Finale · Bo5</span></div>\n'
        f'<div class="matchup-team"><img class="matchup-logo" src="{BLG_LOGO}" alt="Logo Bilibili Gaming — Worlds 2026" loading="lazy"><span class="matchup-name">Bilibili Gaming</span></div>\n'
        '</div>\n<p class="live-countdown" id="live-countdown"></p>\n'
    )
    duel = (
        '<h2>Le duel Gen.G vs BLG</h2>\n'
        '<h3>Une finale historique</h3>\n'
        '<p>Cette <strong>finale</strong> des Worlds 2026 est inédite : Gen.G Esports et Bilibili Gaming ne s\'étaient encore jamais affrontés à ce stade de la compétition.</p>\n'
        '<h3>La confrontation directe</h3>\n'
        '<p>Les deux équipes ne se sont pas encore <strong>croisées</strong> dans cette édition des Worlds 2026 : cette finale est leur première confrontation du tournoi.</p>\n'
    )
    forme = (
        '<h2>La forme récente</h2>\n'
        '<h3>Gen.G Esports</h3>\n'
        '<p>Gen.G a écarté <strong>Lyon</strong> 3-0 en quart de finale, puis a balayé Invictus Gaming 3-0 en demi-finale.</p>\n'
        '<h3>Bilibili Gaming</h3>\n'
        '<p>Bilibili Gaming a battu <strong>Dplus KIA</strong> 3-0 en quart de finale, puis a dominé T1 3-1 en demi-finale.</p>\n'
    )
    prono = (
        '<h2>Notre pronostic Gen.G vs BLG</h2>\n'
        '<h3>Le verdict</h3>\n'
        '<p>Gen.G arrive en finale sans avoir concédé la <strong>moindre manche</strong>, quand Bilibili Gaming n\'en a lâché qu\'une seule : le duel s\'annonce équilibré.</p>\n'
        '<div class="verdict-card"><span class="verdict-note">Notre pronostic</span><span class="verdict-text">Série <strong>serrée</strong></span></div>\n'
        '<h3>Notre pari</h3>\n'
        '<p>Retrouvez notre <strong>analyse</strong> complète et nos conseils sur la page <a href="/pronostics-worlds-lol/">pronostics Worlds LoL</a>.</p>\n'
    )
    cotes = (
        '<h2>Les cotes BetNinja</h2>\n'
        '<h3>Cotes à venir</h3>\n'
        '<p>Les cotes de la finale seront publiées sur <strong>BetNinja</strong> à l\'approche du coup d\'envoi, le 14 novembre.</p>\n'
        '<h3>Le bonus de bienvenue</h3>\n'
        '<p>Le bonus de dépôt de <strong>75 % jusqu\'à 500 €</strong> est accessible sur votre premier dépôt.</p>\n'
        + cta_box("Activez votre bonus et pariez sur la finale Gen.G vs BLG des Worlds 2026.")
    )
    stream = (
        '<h2>Regarder Gen.G vs BLG en direct</h2>\n'
        '<h3>Le stream OTP en direct</h3>\n'
        '<p>Le choc <strong>Gen.G vs BLG</strong> est diffusé en direct sur la chaîne OTP. Cliquez sur le lecteur pour charger le stream.</p>\n'
        '<figure class="stream">\n'
        '<div class="stream-head"><span class="stream-name">OTP LoL</span><span class="stream-tag">Français · En direct</span></div>\n'
        '<div class="stream-frame"><iframe src="' + TWITCH_URL + '" '
        'title="Regarder Gen.G vs BLG en direct sur OTP" allowfullscreen loading="lazy"></iframe></div>\n'
        '<figcaption>Stream OTP LoL — commentaire français.</figcaption>\n'
        '</figure>\n'
        '<h3>Comment regarder en direct ?</h3>\n'
        '<p>La finale est diffusée en <strong>direct</strong> sur la chaîne OTP LoL, disponible ci-dessus sans inscription.</p>\n'
    )
    faq = (
        '<h2>FAQ — Gen.G vs BLG</h2>\n'
        '<h3>Quand se joue la finale ?</h3>\n'
        '<p>La finale se joue le <strong>14 novembre 2026</strong>, à partir de 20 h (heure de Paris).</p>\n'
        '<h3>Sur quel site parier ?</h3>\n'
        '<p>BetNinja propose les cotes de la finale, avec un bonus de <strong>75 % jusqu\'à 500 €</strong> sur le premier dépôt.</p>\n'
    )
    resp = (
        '<h2>Jouer responsable</h2>\n'
        '<h3>Les règles à connaître</h3>\n'
        '<p>Interdiction aux <strong>moins de 18 ans</strong>. Jouer comporte des risques : endettement, isolement, dépendance.</p>\n'
        '<h3>Où trouver de l\'aide</h3>\n'
        '<p>Pour être aidé, appelez le <strong>09 74 75 13 13</strong> (Joueurs Info Service, appel non surtaxé).</p>\n'
    )
    return hero + cta_box("Les cotes de la finale Gen.G vs BLG seront disponibles sur BetNinja, avec un bonus de bienvenue sur le premier dépôt.") + duel + forme + prono + cotes + stream + faq + resp


page = {
    "slug": SLUG,
    "lang": "fr",
    "type": "article",
    "silo": "blog",
    "title": "Gen.G vs BLG en direct : pronostic de la finale Worlds 2026",
    "meta_title": "Gen.G vs BLG en direct : pronostic de la finale Worlds 2026",
    "meta_description": "Gen.G vs BLG en direct : pronostic, forme des équipes et diffusion en direct de la finale des Worlds 2026. Cotes BetNinja à venir.",
    "h1": "Gen.G vs BLG en direct : pronostic de la finale Worlds 2026",
    "intro": "<p class=\"lead\">Notre <strong>pronostic Gen.G vs BLG</strong> pour la finale des Worlds 2026 : forme des deux équipes, diffusion en direct et notre pari sur le choc pour le titre, le 14 novembre.</p>",
    "body": body(),
    "related": [
        {"slug": "planning", "anchor": "planning des Worlds"},
        {"slug": "classement", "anchor": "classement des Worlds"},
        {"slug": "pronostics-worlds-lol", "anchor": "pronostics Worlds LoL"},
        {"slug": "blog", "anchor": "tous les articles"},
    ],
    "date_modified": "2026-11-09",
    "date_published": "2026-11-09",
}

out_path = os.path.join(CONTENT, SLUG + ".json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

print(f"[ok] {SLUG}.json écrit")
print(f"     meta_title={len(page['meta_title'])}c (<=60)")
print(f"     meta_desc={len(page['meta_description'])}c (<=160)")

# nav.json -> silo Pronostics
with open(NAV_PATH, encoding="utf-8") as f:
    nav = json.load(f)
added = False
for silo in nav.get("silos", []):
    if silo.get("slug") == "pronostics-worlds-lol":
        pages = silo.setdefault("pages", [])
        if not any(p.get("slug") == SLUG for p in pages):
            pages.append({"label": "GEN vs BLG", "slug": SLUG})
        added = True
        break
with open(NAV_PATH, "w", encoding="utf-8") as f:
    json.dump(nav, f, ensure_ascii=False, indent=2)
print(f"[ok] nav.json : silo Pronostics {'mis à jour' if added else '(silo introuvable !)'}")
