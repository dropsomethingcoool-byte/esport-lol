#!/usr/bin/env python3
"""Améliore la page pronostic finale (Gen.G vs BLG) selon le template T1 vs KC.

- cotes BetNinja réelles (capture Charles) : vainqueur/maps/handicap/total
- compositions réelles, forme (V/D) réelle, verdict
- meta title/description/h1 optimisés (cotes + pronostic + compositions)
- met à jour nav.json « Pronostics » : ne garde que la finale (matchs passés retirés)
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
NAV_PATH = os.path.join(ROOT, "data", "nav.json")

SLUG = "gen-vs-blg-pronostic"

GEN_LOGO = "https://static.lolesports.com/teams/1773829250929_GENGLOGO_GOLD.png"
BLG_LOGO = "https://static.lolesports.com/teams/1682322954525_Bilibili_Gaming_logo_20211.png"
TWITCH_URL = ("https://player.twitch.tv/?channel=otplol_&amp;parent=esport-lol.com"
              "&amp;parent=www.esport-lol.com&amp;muted=true")


def cta_box(label, title):
    return (
        '<div class="cta-affiliate"><div class="cta-box">\n'
        '<span class="cta-bonus">Bonus de dépôt 75 % jusqu\'à 500 €</span>\n'
        f'<div class="cta-box-title">{title}</div>\n'
        f'{label}\n'
        '<a class="cta-btn" href="/parier-worlds-lol/" data-go="L2dvL2xvbA==" '
        'rel="nofollow sponsored noopener" target="_blank">Parier sur la finale '
        '<span class="cta-arrow">→</span></a>\n'
        '<p class="cta-disclosure">Interdit aux moins de 18 ans · Jouer comporte des risques · Lien partenaire.</p>\n'
        '</div></div>\n'
    )


def roster(team_title, names):
    # names : liste de (role, nom)
    lis = "\n".join(
        f'<li><span class="role">{r}</span><span class="name">{n}</span></li>'
        for r, n in names
    )
    return (
        f'<div class="roster-team"><h3>{team_title}</h3><ul class="roster-list">\n{lis}\n</ul></div>'
    )


def build_body():
    hero = (
        '<div class="matchup-hero">\n'
        f'<div class="matchup-team"><img class="matchup-logo" src="{GEN_LOGO}" alt="Logo Gen.G Esports — Worlds 2026" loading="lazy"><span class="matchup-name">Gen.G Esports</span></div>\n'
        '<div class="matchup-score"><span class="matchup-score-val">VS</span><span class="matchup-score-label">20h00 · Bo5 · Finale</span></div>\n'
        f'<div class="matchup-team"><img class="matchup-logo" src="{BLG_LOGO}" alt="Logo Bilibili Gaming — Worlds 2026" loading="lazy"><span class="matchup-name">Bilibili Gaming</span></div>\n'
        '</div>\n<p class="live-countdown" id="live-countdown"></p>\n'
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

    odds_hero = (
        '<div class="match-odds">\n'
        '<div class="mo-side gen"><span class="mo-team">Gen.G Esports</span><span class="mo-cote">1.50</span>'
        '<span class="mo-prob"><span class="mo-fill" style="width:61%"></span></span><span class="mo-pct">61 % de victoire</span></div>\n'
        '<span class="mo-vs">VS</span>\n'
        '<div class="mo-side blg"><span class="mo-team">Bilibili Gaming</span><span class="mo-cote">2.32</span>'
        '<span class="mo-prob"><span class="mo-fill" style="width:39%"></span></span><span class="mo-pct">39 % de victoire</span></div>\n'
        '</div>\n'
        '<div style="font-size:12.5px;color:var(--faint);margin-top:6px">Cotes BetNinja en temps réel. Probabilités implicites, à titre indicatif.</div>\n'
    )

    finale = (
        '<h2>La finale des Worlds 2026</h2>\n'
        '<h3>Une affiche inédite</h3>\n'
        '<p>Cette <strong>finale</strong> oppose pour la première fois Gen.G Esports à Bilibili Gaming : les deux équipes ne s\'étaient encore jamais affrontées à ce stade de la compétition.</p>\n'
        '<h3>L\'enjeu</h3>\n'
        '<p>Le vainqueur décroche le <strong>titre</strong> de champion du monde de League of Legends 2026.</p>\n'
    )

    cotes = (
        '<h2>Les cotes BetNinja</h2>\n'
        '<h3>Vainqueur du match</h3>\n'
        '<p>Voici les <strong>cotes</strong> proposées par BetNinja pour la finale des Worlds 2026.</p>\n'
        '<table class="odds-table"><thead><tr><th>Marché</th><th class="odd">Bilibili Gaming</th><th class="odd">Gen.G Esports</th></tr></thead><tbody>\n'
        '<tr><td>Vainqueur du match</td><td class="odd">2.32</td><td class="odd">1.50</td></tr>\n'
        '<tr><td>Vainqueur Map 1</td><td class="odd">2.02</td><td class="odd">1.62</td></tr>\n'
        '<tr><td>Vainqueur Map 2</td><td class="odd">2.02</td><td class="odd">1.63</td></tr>\n'
        '<tr><td>Vainqueur Map 3</td><td class="odd">2.02</td><td class="odd">1.63</td></tr>\n'
        '<tr><td>Handicap (+1.5 / -1.5)</td><td class="odd">1.58</td><td class="odd">2.15</td></tr>\n'
        '<tr><td>Plus / moins 4.5 maps</td><td class="odd">2.57 (plus)</td><td class="odd">1.43 (moins)</td></tr>\n'
        '</tbody></table>\n'
        '<div style="font-size:12.5px;color:var(--faint);margin-top:6px">Cotes BetNinja relevées en temps réel, susceptibles d\'évoluer avant le coup d\'envoi.</div>\n'
        '<h3>Le pari le plus sûr</h3>\n'
        '<p>Avec une cote de <strong>1.50</strong>, Gen.G Esports est donné favori pour remporter la finale.</p>\n'
        '<p>Pour un risque maîtrisé, la victoire de Gen.G avec un handicap de <strong>-1.5</strong> (cote 2.15) offre une meilleure valeur.</p>\n'
    )

    prono = (
        '<h2>Notre pronostic Gen.G vs BLG</h2>\n'
        '<h3>Le verdict</h3>\n'
        '<p>Les cotes donnent <strong>Gen.G Esports</strong> favori, porté par un parcours sans la moindre défaite.</p>\n'
        '<div class="verdict-card"><span class="verdict-note">Notre pronostic</span><span class="verdict-text">Victoire de <strong>Gen.G</strong> (cote 1.50)</span></div>\n'
        '<h3>Notre pari</h3>\n'
        '<p>Un pari sur <strong>Gen.G vainqueur du match</strong> (cote 1.50) est la valeur la plus sûre.</p>\n'
        '<p>Pour plus de rendement, Gen.G <strong>-1.5</strong> (cote 2.15) se tient. Voir nos <a href="/pronostics-worlds-lol/">pronostics Worlds LoL</a>.</p>\n'
    )

    compo = (
        '<h2>Les compositions</h2>\n'
        '<h3>Le cinq de Gen.G</h3>\n'
        '<p>Gen.G s\'appuie sur un cinq <strong>dominant</strong>, articulé autour de Chovy et Ruler.</p>\n'
        + roster("Gen.G Esports", [("Top", "Kiin"), ("Jungle", "Canyon"), ("Mid", "Chovy"), ("ADC", "Ruler"), ("Support", "Duro")]) + "\n"
        '<h3>Le cinq de Bilibili Gaming</h3>\n'
        '<p>Bilibili Gaming aligne un cinq <strong>explosif</strong>, emmené par Bin et Knight.</p>\n'
        + roster("Bilibili Gaming", [("Top", "Bin"), ("Jungle", "Xun"), ("Mid", "Knight"), ("ADC", "Viper"), ("Support", "On")]) + "\n"
        '<div style="font-size:12.5px;color:var(--faint);margin-top:6px">Effectifs tels que listés par le fournisseur de données, susceptibles d\'inclure des remplaçants.</div>\n'
    )

    forme = (
        '<h2>La forme récente</h2>\n'
        '<h3>Gen.G : 100 % de victoires</h3>\n'
        '<p>Gen.G affiche un bilan de <strong>5 victoires</strong> pour 0 défaite sur ses derniers matchs.</p>\n'
        '<div class="form-line"><span class="form-team">GEN</span><span class="form-pills">'
        '<span class="fp w">V</span><span class="fp w">V</span><span class="fp w">V</span><span class="fp w">V</span><span class="fp w">V</span>'
        '</span><span class="form-stat">5V – 0D · 100 %</span></div>\n'
        '<h3>Bilibili Gaming : 71 % de victoires</h3>\n'
        '<p>Bilibili Gaming affiche un bilan de <strong>5 victoires</strong> pour 2 défaites sur ses derniers matchs.</p>\n'
        '<div class="form-line"><span class="form-team">BLG</span><span class="form-pills">'
        '<span class="fp w">V</span><span class="fp l">D</span><span class="fp w">V</span><span class="fp w">V</span><span class="fp w">V</span>'
        '</span><span class="form-stat">5V – 2D · 71 %</span></div>\n'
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

    return (
        hero
        + stream
        + odds_hero
        + cta_box("Les cotes de la finale Gen.G vs BLG sont disponibles sur BetNinja, avec un bonus de bienvenue sur le premier dépôt.", "Parier sur la finale Gen.G vs BLG")
        + finale
        + cotes
        + prono
        + compo
        + forme
        + cta_box("Activez votre bonus et pariez sur la finale Gen.G vs BLG des Worlds 2026.", "Parier sur la finale Gen.G vs BLG")
        + faq
        + resp
    )


page = {
    "slug": SLUG,
    "lang": "fr",
    "type": "article",
    "silo": "blog",
    "title": "Gen.G vs BLG en direct : cotes, pronostic et compositions",
    "meta_title": "Gen.G vs BLG en direct : cotes, pronostic et compositions",
    "meta_description": "Gen.G vs BLG en direct : cotes BetNinja (vainqueur et maps), compositions et diffusion de la finale des Worlds 2026. Bonus 75 % jusqu'à 500 €.",
    "h1": "Gen.G vs BLG en direct : cotes, pronostic et compositions",
    "intro": "<p class=\"lead\">Notre <strong>pronostic Gen.G vs BLG</strong> en direct pour la finale des Worlds 2026 : cotes BetNinja, compositions, forme des deux équipes et notre pari pour le titre.</p>",
    "body": build_body(),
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
print(f"     meta_title={len(page['meta_title'])}c  meta_desc={len(page['meta_description'])}c")

# nav.json : silo Pronostics -> ne garder QUE la finale (matchs passés retirés)
with open(NAV_PATH, encoding="utf-8") as f:
    nav = json.load(f)
for silo in nav.get("silos", []):
    if silo.get("slug") == "pronostics-worlds-lol":
        silo["pages"] = [{"label": "Finale : GEN vs BLG", "slug": SLUG}]
        print("[ok] nav.json : silo Pronostics -> uniquement la finale")
        break
with open(NAV_PATH, "w", encoding="utf-8") as f:
    json.dump(nav, f, ensure_ascii=False, indent=2)
