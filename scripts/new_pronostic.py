#!/usr/bin/env python3
"""Génère une page pronostic de match : content/<a>-vs-<b>-pronostic.json

À partir de data/live.json (équipes, logos, heure, phase) + le pattern maison :
  - mot-clé « en direct » dans title/h1/meta_description/intro
  - section « Regarder A vs B en direct » avec embed Twitch OTP (click-to-load)
  - matchup-hero + compte à rebours + cotes (placeholder) + verdict + CTA + FAQ
  - ajout automatique au silo « Pronostics » de data/nav.json (idempotent)

Usage :
  python3 scripts/new_pronostic.py --a GEN --b IG [--no-deploy] [--force]
  python3 scripts/new_pronostic.py --a TBD --b BLG   # match pas encore fixé -> on refuse

Par défaut : génère la page, met à jour nav.json, régénère ET déploie.
Les cotes BetNinja ne sont PAS dans live.json -> laissées « à venir » (à remplir après capture).
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
NAV_PATH = os.path.join(ROOT, "data", "nav.json")
LIVE_PATH = os.path.join(ROOT, "data", "live.json")

# code -> nom d'affichage propre pour le matchup-name / alt (fallback : title-case du live.json)
TEAM_NAMES = {
    "T1": "T1", "KC": "Karmine Corp", "GEN": "Gen.G", "IG": "Invictus Gaming",
    "BLG": "Bilibili Gaming", "DK": "Dplus KIA", "TES": "Top Esports",
    "HLE": "Hanwha Life Esports", "MKOI": "Movistar KOI", "G2": "G2 Esports",
    "CFO": "CTBC Flying Oyster", "AL": "Anyone's Legend", "TL": "Team Liquid",
    "LOS": "Los Grandes", "FUR": "FURIA", "C9": "Cloud9 Kia",
    "MVK": "Mirage VGK", "TSW": "Team Secret Whales", "LYON": "Team Lyon",
}

TWITCH_URL = ("https://player.twitch.tv/?channel=otplol_&amp;parent=esport-lol.com"
              "&amp;parent=www.esport-lol.com&amp;muted=true")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def title_case(s):
    # « BILIBILI GAMING » -> « Bilibili Gaming », « DPLUS KIA » -> « Dplus KIA »
    return re.sub(r"\b([A-Z]{2,})\b", lambda m: m.group(1).capitalize(), s.title())


def team_display(code, name):
    if code in TEAM_NAMES:
        return TEAM_NAMES[code]
    if not name:
        return code
    if name.isupper():
        return title_case(name)
    return name.strip()


def find_match(live, a, b):
    """Cherche le match A vs B (n'importe quel ordre) dans live.json.
    Priorité : en cours > à venir > terminé ; phase finale (knockouts) d'abord.
    (Une même affiche peut exister en swiss ET en knockouts — on veut la plus pertinente.)"""
    candidates = []
    for st in live.get("stages", []):
        for m in st.get("matches", []):
            codes = [t.get("code") for t in m.get("teams", [])]
            if len(codes) == 2 and a in codes and b in codes:
                candidates.append((m, st.get("slug")))
    if not candidates:
        return None, None
    state_rank = {"inProgress": 0, "unstarted": 1, "completed": 2}

    def rank(c):
        m, st = c
        return (state_rank.get(m.get("state"), 3), 0 if st == "knockouts" else 1)

    return sorted(candidates, key=rank)[0]


def stream_section(a, b):
    return (
        "<h2>Regarder {a} vs {b} en direct</h2>\n"
        "<h3>Le stream OTP en direct</h3>\n"
        "<p>Le choc <strong>{a} vs {b}</strong> est diffusé en direct sur la chaîne OTP. "
        "Cliquez sur le lecteur pour charger le stream.</p>\n"
        '<figure class="stream">\n'
        '<div class="stream-head"><span class="stream-name">OTP LoL</span>'
        '<span class="stream-tag">Français · En direct</span></div>\n'
        '<div class="stream-frame"><iframe src="' + TWITCH_URL + '" '
        'title="Regarder {a} vs {b} en direct sur OTP" allowfullscreen loading="lazy"></iframe></div>\n'
        "<figcaption>Stream OTP LoL — commentaire français.</figcaption>\n"
        "</figure>\n"
        "<h3>Comment regarder en direct ?</h3>\n"
        "<p>Le match est diffusé en <strong>direct</strong> sur la chaîne OTP LoL, "
        "disponible ci-dessus sans inscription.</p>\n"
    ).format(a=a, b=b)


def matchup_hero(na, nb, img_a, img_b, time_label):
    def logo(img, alt):
        if not img:
            return '<span class="matchup-logo">?</span>'
        img = img.replace("http://", "https://")
        return f'<img class="matchup-logo" src="{img}" alt="{alt}" loading="lazy">'
    return (
        '<div class="matchup-hero">\n'
        f'<div class="matchup-team">{logo(img_a, na)}<span class="matchup-name">{na}</span></div>\n'
        f'<div class="matchup-score"><span class="matchup-score-val">VS</span>'
        f'<span class="matchup-score-label">{time_label}</span></div>\n'
        f'<div class="matchup-team">{logo(img_b, nb)}<span class="matchup-name">{nb}</span></div>\n'
        '</div>\n<p class="live-countdown" id="live-countdown"></p>\n'
    )


def cta_box(a, b, label):
    return (
        '<div class="cta-affiliate"><div class="cta-box">\n'
        '<span class="cta-bonus">Bonus de dépôt 75 % jusqu\'à 500 €</span>\n'
        f'<div class="cta-box-title">Parier sur {a} vs {b}</div>\n'
        f'{label}\n'
        f'<a class="cta-btn" href="/parier-worlds-lol/" data-go="L2dvL2xvbA==" '
        f'rel="nofollow sponsored noopener" target="_blank">Parier sur {a} vs {b} '
        '<span class="cta-arrow">→</span></a>\n'
        '<p class="cta-disclosure">Interdit aux moins de 18 ans · Jouer comporte des risques · Lien partenaire.</p>\n'
        '</div></div>\n'
    )


def build_body(a, b, na, nb, img_a, img_b, time_label, date_fr):
    return (
        matchup_hero(na, nb, img_a, img_b, time_label)
        + cta_box(a, b, f"Les cotes du choc {a} vs {b} seront disponibles sur BetNinja, avec un bonus de bienvenue sur le premier dépôt.")
        + f"<h2>Le duel {a} vs {b}</h2>\n"
        "<h3>Un choc de phase finale</h3>\n"
        f"<p>Ce match de la <strong>phase finale</strong> des Worlds 2026 oppose {na} à {nb}.</p>\n"
        "<h3>La confrontation directe</h3>\n"
        "<p>Les deux équipes se sont déjà <strong>croisées</strong> dans le tournoi ; le face-à-face sera détaillé ici.</p>\n"
        f"<h2>La forme récente</h2>\n"
        f"<h3>{na}</h3>\n"
        f"<p>Le bilan récent de <strong>{na}</strong> sera complété avec les dernières données.</p>\n"
        f"<h3>{nb}</h3>\n"
        f"<p>Le bilan récent de <strong>{nb}</strong> sera complété avec les dernières données.</p>\n"
        f"<h2>Notre pronostic {a} vs {b}</h2>\n"
        "<h3>Le verdict</h3>\n"
        "<p>Notre <strong>pronostic</strong> sera affiné à l'approche du coup d'envoi.</p>\n"
        '<div class="verdict-card"><span class="verdict-note">Notre pronostic</span>'
        f'<span class="verdict-text">À <strong>confirmer</strong></span></div>\n'
        "<h3>Notre pari</h3>\n"
        f'<p>Voir nos <a href="/pronostics-worlds-lol/">pronostics Worlds LoL</a> pour le <strong>conseil</strong> complet.</p>\n'
        f"<h2>Les cotes BetNinja</h2>\n"
        "<h3>Cotes à venir</h3>\n"
        f"<p>Les cotes du match seront disponibles sur <strong>BetNinja</strong> à l'approche du coup d'envoi.</p>\n"
        "<h3>Le bonus de bienvenue</h3>\n"
        "<p>Le bonus de dépôt de <strong>75 % jusqu'à 500 €</strong> est accessible sur le premier dépôt.</p>\n"
        + cta_box(a, b, f"Activez votre bonus et pariez sur le choc {a} vs {b} de la phase finale des Worlds 2026.")
        + stream_section(a, b)
        + f"<h2>FAQ — {a} vs {b}</h2>\n"
        "<h3>Quand se joue le match ?</h3>\n"
        f"<p>Le match se joue le <strong>{date_fr}</strong>, heure de Paris.</p>\n"
        "<h3>Sur quel site parier ?</h3>\n"
        "<p>BetNinja propose les cotes du match, avec un bonus de <strong>75 % jusqu'à 500 €</strong> sur le premier dépôt.</p>\n"
        "<h2>Jouer responsable</h2>\n"
        "<h3>Les règles à connaître</h3>\n"
        "<p>Interdiction aux <strong>moins de 18 ans</strong>. Jouer comporte des risques : endettement, isolement, dépendance.</p>\n"
        "<h3>Où trouver de l'aide</h3>\n"
        "<p>Pour être aidé, appelez le <strong>09 74 75 13 13</strong> (Joueurs Info Service, appel non surtaxé).</p>\n"
    )


def today_iso():
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def fmt_date_fr(iso):
    try:
        from datetime import datetime, timezone, timedelta
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        dt = dt.astimezone(timezone(timedelta(hours=1)))  # heure de Paris (approx.)
        months = ["janvier", "février", "mars", "avril", "mai", "juin",
                  "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
        return f"{dt.day} {months[dt.month - 1]} {dt.year}"
    except Exception:
        return "à confirmer"


def add_to_nav(nav, slug, label):
    for silo in nav.get("silos", []):
        if silo.get("slug") == "pronostics-worlds-lol":
            pages = silo.setdefault("pages", [])
            if not any(p.get("slug") == slug for p in pages):
                pages.append({"label": label, "slug": slug})
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="Code équipe A (ex. GEN)")
    ap.add_argument("--b", required=True, help="Code équipe B (ex. IG)")
    ap.add_argument("--no-deploy", action="store_true", help="Ne pas régénérer/déployer")
    ap.add_argument("--force", action="store_true", help="Écraser la page si elle existe")
    args = ap.parse_args()

    A, B = args.a.strip().upper(), args.b.strip().upper()
    if "TBD" in (A, B):
        print(f"✗ match pas encore fixé (TBD) : impossible de créer la page {A.lower()} vs {B.lower()}.")
        print("  Revenez quand les deux équipes seront connues.")
        sys.exit(1)

    slug = f"{A.lower()}-vs-{B.lower()}-pronostic"
    out_path = os.path.join(CONTENT, slug + ".json")
    if os.path.exists(out_path) and not args.force:
        print(f"✗ {slug}.json existe déjà (utilisez --force pour écraser).")
        sys.exit(1)

    live = load_json(LIVE_PATH) if os.path.exists(LIVE_PATH) else {"stages": []}
    match, stage = find_match(live, A, B)
    if not match:
        print(f"⚠ {A} vs {B} introuvable dans data/live.json — génération avec placeholders.")
        na, nb, img_a, img_b = (TEAM_NAMES.get(A, A), TEAM_NAMES.get(B, B), None, None)
        time_label, date_fr = "Playoffs", "à confirmer"
    else:
        teams = {t.get("code"): t for t in match.get("teams", [])}
        na = team_display(A, teams[A].get("name"))
        nb = team_display(B, teams[B].get("name"))
        img_a = teams[A].get("image")
        img_b = teams[B].get("image")
        stage_label = "Playoffs" if stage == "knockouts" else (stage or "Playoffs").replace("_", " ").title()
        time_label = f"{stage_label} · Bo5" if stage == "knockouts" else stage_label
        date_fr = fmt_date_fr(match.get("startTime", ""))

    body = build_body(A, B, na, nb, img_a, img_b, time_label, date_fr)

    page = {
        "slug": slug,
        "lang": "fr",
        "type": "article",
        "silo": "blog",
        "title": f"{A} vs {B} en direct : pronostic et analyse du choc",
        "meta_title": f"{A} vs {B} en direct : pronostic et analyse du choc",
        "meta_description": f"{A} vs {B} en direct : pronostic, forme des équipes et diffusion en direct du choc des Worlds 2026. Cotes et bonus 75 % jusqu'à 500 € sur BetNinja.",
        "h1": f"{A} vs {B} en direct : pronostic et analyse du choc",
        "intro": f"<p class=\"lead\">Notre <strong>pronostic {A} vs {B}</strong> en direct pour ce match de phase finale des Worlds 2026 : forme des équipes, diffusion en direct et notre pari.</p>",
        "body": body,
        "related": [
            {"slug": "planning", "anchor": "planning des Worlds"},
            {"slug": "classement", "anchor": "classement des Worlds"},
            {"slug": "pronostics-worlds-lol", "anchor": "pronostics Worlds LoL"},
            {"slug": "blog", "anchor": "tous les articles"},
        ],
        "date_modified": today_iso(),
        "date_published": today_iso(),
    }

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    print(f"[ok] {slug}.json généré")
    print(f"     meta_title={len(page['meta_title'])}c  meta_desc={len(page['meta_description'])}c")

    # nav.json -> silo Pronostics
    nav = load_json(NAV_PATH)
    if add_to_nav(nav, slug, f"{A} vs {B}"):
        with open(NAV_PATH, "w", encoding="utf-8") as f:
            json.dump(nav, f, ensure_ascii=False, indent=2)
        print(f"[ok] ajouté au silo « Pronostics » de nav.json")

    if args.no_deploy:
        print("\nProchaine étape (manuelle) : python3 scripts/validate_seo.py " + slug)
        print("                             python3 scripts/generate.py && python3 scripts/deploy.py")
        return

    # validation + génération + déploiement
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "validate_seo.py"), slug])
    if r.returncode != 0:
        print("\n⚠ validation SEO échouée (voir ci-dessus) — corriger avant déploiement.")
        sys.exit(r.returncode)
    print("\n[gen] régénération...")
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "generate.py")], check=True)
    print("[deploy] déploiement...")
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "deploy.py")], check=True)
    print(f"\n✓ Page en ligne : https://esport-lol.com/{slug}/")


if __name__ == "__main__":
    main()
