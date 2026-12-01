#!/usr/bin/env python3
"""Server-side render des résultats + classements des Worlds 2026 (FR + DE).
Ajoute des sections de texte de contexte + les match cards / classements statiques
dans content/*.json, pour que Google voie du contenu réel (plus du HTML vide en JS).
"""
import json, os, re, socket
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
LIVE_URL = "https://esport-lol.com/live.json"

MONTHS_FR = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
MONTHS_DE = ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"]


def esc(s):
    return (str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"','&quot;'))


def clean_name(name):
    if not name:
        return ""
    if name.isupper() and len(name) > 2:
        return name.title()
    return name


def short_date(iso, lang):
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone(timedelta(hours=1)))
        return (f"{dt.day}. {MONTHS_DE[dt.month-1]}" if lang == "de"
                else f"{dt.day} {MONTHS_FR[dt.month-1]}")
    except Exception:
        return ""


def fetch_live():
    _o = socket.getaddrinfo
    socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]
    import urllib.request
    urllib.request.urlretrieve(LIVE_URL, "/tmp/live_ssr.json")
    return json.load(open("/tmp/live_ssr.json", encoding="utf-8"))


def crest(t):
    u = t.get("image") or ""
    if u:
        u = u.replace("http://", "https://")
        return f'<img class="team-crest" src="{esc(u)}" alt="{esc(t.get("code") or "")}" loading="lazy" referrerpolicy="no-referrer">'
    return f'<span class="team-crest">{esc(t.get("code") or "?")}</span>'


def crest_s(t):
    u = t.get("image") or ""
    if u:
        u = u.replace("http://", "https://")
        return f'<img class="s-crest" src="{esc(u)}" alt="{esc(t.get("code") or "")}" loading="lazy" referrerpolicy="no-referrer">'
    return ""


def match_card(m, L, lang):
    a, b = m["teams"][0], m["teams"][1]
    if m["state"] == "completed":
        badge = f'<span class="badge badge-soon">{esc(L["finished"])}</span>'
        score = f'<span class="score">{a.get("gameWins",0)} – {b.get("gameWins",0)}</span>'
    else:
        badge = f'<span class="badge badge-soon">{esc(L["upcoming"])}</span>'
        score = '<span class="vs">VS</span>'
    tm = short_date(m.get("startTime",""), lang)
    return ('<div class="match-card">'
            f'<div class="match-meta">{badge}<span class="match-time">{esc(tm)}</span></div>'
            '<div class="match-row">'
            f'<div class="team">{crest(a)}<span class="team-name">{esc(clean_name(a.get("name","")))}</span></div>'
            f'<div class="match-vs">{score}</div>'
            f'<div class="team team-right"><span class="team-name">{esc(clean_name(b.get("name","")))}</span>{crest(b)}</div>'
            '</div></div>')


def standings_table(st, L):
    rows = []
    for i, t in enumerate(st.get("teams", [])):
        w = t.get("wins"); l = t.get("losses")
        wd = "–" if w is None else str(w)
        ld = "–" if l is None else str(l)
        bilan = "–" if (w is None or l is None) else f"{w}-{l}"
        elim = f' <span class="s-elim">{esc(L["eliminated"])}</span>' if t.get("eliminated") else ""
        rows.append(f'<tr><td class="s-rank">{i+1}</td><td class="s-team">{crest_s(t)}<span class="s-name">{esc(clean_name(t.get("name","")))}{elim}</span></td>'
                    f'<td class="s-num">{wd}</td><td class="s-num">{ld}</td><td class="s-num s-bilan">{bilan}</td></tr>')
    title = st.get("title") or st.get("stage_name") or L["standings"]
    return ('<div class="standings-group">'
            f'<h3 class="standings-title">{esc(title)}</h3>'
            '<div class="standings-scroll"><table class="standings-table"><thead><tr>'
            f'<th class="s-rank">#</th><th class="s-team">{esc(L["team"])}</th><th class="s-num">{esc(L["wins"])}</th><th class="s-num">{esc(L["losses"])}</th><th class="s-num">{esc(L["record"])}</th>'
            '</tr></thead><tbody>' + "".join(rows) + '</tbody></table></div></div>')


LABELS = {
    "fr": {"finished": "Terminé", "upcoming": "À venir", "eliminated": "éliminé",
           "standings": "Classement", "team": "Équipe", "wins": "V", "losses": "D", "record": "Bilan",
           "stage_name": {"knockouts": "Phase finale", "swiss": "Swiss stage", "play_ins": "Play-in"}},
    "de": {"finished": "Beendet", "upcoming": "Anstehend", "eliminated": "ausgeschieden",
           "standings": "Tabelle", "team": "Team", "wins": "S", "losses": "N", "record": "Bilanz",
           "stage_name": {"knockouts": "Finalphase", "swiss": "Swiss Stage", "play_ins": "Play-In"}},
}

# Texte de contexte injecté (H2/H3/<p>, 1 <strong> par <p>, <60 mots par <p>)
TEXT = {
    "fr": {
        "results": """
<h2>Résultats des Worlds 2026</h2>
<h3>Le bilan du tournoi</h3>
<p>Les <strong>Worlds 2026</strong> ont réuni vingt équipes pour quarante-six matchs, du play-in jusqu'à la grande finale.</p>
<h3>Comment lire les scores</h3>
<p>Chaque rencontre affiche le <strong>score final</strong> en manches gagnées, actualisé dès la fin du match.</p>
<h2>Les phases du tournoi</h2>
<h3>La phase finale</h3>
<p>Quarts de finale, demi-finales et finale se jouent en <strong>Bo5</strong> jusqu'au sacre du 14 novembre.</p>
<h3>Le swiss stage</h3>
<p>Le <strong>swiss stage</strong> a qualifié huit équipes pour les quarts de finale des Worlds 2026.</p>
<h3>Le play-in</h3>
<p>Le <strong>play-in</strong> a qualifié quatre équipes pour rejoindre le swiss stage.</p>
<h2>Suivre les résultats en direct</h2>
<h3>Les mises à jour</h3>
<p>Les scores sont actualisés <strong>en direct</strong> dès la fin de chaque rencontre des Worlds.</p>
<h3>Les pages utiles</h3>
<p>Retrouvez aussi le <a href="/planning/"><strong>planning des Worlds</strong></a> et le classement complet sur le site.</p>
<h2>FAQ — Résultats des Worlds</h2>
<h3>Quand se joue la finale ?</h3>
<p>La finale des <strong>Worlds 2026</strong> se joue le 14 novembre 2026.</p>
<h3>Où voir les scores ?</h3>
<p>Les scores sont listés <strong>ci-dessus</strong> pour chaque phase du tournoi.</p>
<h2>Jouer responsable</h2>
<h3>Les règles</h3>
<p>Les paris sportifs sont interdits aux <strong>moins de 18 ans</strong> et comportent un risque de dépendance.</p>
<h3>De l'aide</h3>
<p>Appelez <strong>Joueurs Info Service</strong> au 09 74 75 13 13 pour être accompagné.</p>
""",
        "standings": """
<h2>Classement des Worlds 2026</h2>
<h3>Le classement général</h3>
<p>Le <strong>classement des Worlds 2026</strong> regroupe les victoires, les défaites et les éliminations de chaque équipe.</p>
<h3>Comment lire le tableau</h3>
<p>Chaque ligne indique le <strong>bilan</strong> en victoires et en défaites d'une équipe du tournoi.</p>
<h2>Les classements par phase</h2>
<h3>La phase finale</h3>
<p>Le classement de la <strong>phase finale</strong> suit le parcours des équipes jusqu'au titre.</p>
<h3>Le swiss stage</h3>
<p>Le <strong>swiss stage</strong> a départagé seize équipes pour les quarts de finale.</p>
<h3>Le play-in</h3>
<p>Le <strong>play-in</strong> a départagé les équipes qualifiées pour le swiss stage.</p>
<h2>FAQ — Classement des Worlds</h2>
<h3>Qui est éliminé ?</h3>
<p>Les équipes éliminées sont signalées par la mention <strong>éliminé</strong> dans le tableau.</p>
<h3>Où voir le classement ?</h3>
<p>Le classement est affiché <strong>ci-dessus</strong> pour chaque phase du tournoi.</p>
<h2>Jouer responsable</h2>
<h3>Les règles</h3>
<p>Les paris sportifs sont interdits aux <strong>moins de 18 ans</strong> et comportent un risque de dépendance.</p>
<h3>De l'aide</h3>
<p>Appelez <strong>Joueurs Info Service</strong> au 09 74 75 13 13 pour être accompagné.</p>
""",
    },
    "de": {
        "results": """
<h2>Ergebnisse der Worlds 2026</h2>
<h3>Die Bilanz des Turniers</h3>
<p>Die <strong>Worlds 2026</strong> brachten zwanzig Teams und sechsundvierzig Spiele, vom Play-In bis zum Finale.</p>
<h3>So liest man die Ergebnisse</h3>
<p>Jede Partie zeigt das <strong>Endergebnis</strong> in gewonnenen Spielen, sofort nach Spielende.</p>
<h2>Die Turnierphasen</h2>
<h3>Die Finalphase</h3>
<p>Viertelfinale, Halbfinale und Finale werden im <strong>Best-of-five</strong>-Modus gespielt.</p>
<h3>Die Swiss Stage</h3>
<p>Die <strong>Swiss Stage</strong> qualifizierte acht Teams für das Viertelfinale.</p>
<h3>Das Play-In</h3>
<p>Das <strong>Play-In</strong> qualifizierte vier Teams für die Swiss Stage.</p>
<h2>FAQ — Ergebnisse</h2>
<h3>Wann ist das Finale?</h3>
<p>Das Finale der <strong>Worlds 2026</strong> findet am 14. November statt.</p>
<h3>Wo sehe ich die Ergebnisse?</h3>
<p>Die Ergebnisse sind <strong>oben</strong> für jede Phase aufgelistet.</p>
<h2>Verantwortungsvoll spielen</h2>
<h3>Die Regeln</h3>
<p>Glücksspiel ist erst ab <strong>18 Jahren</strong> erlaubt und kann süchtig machen.</p>
<h3>Hilfe</h3>
<p>Hilfe bei Spielsucht bietet die <strong>BZgA</strong> unter 0800 1372700.</p>
""",
        "standings": """
<h2>Tabelle der Worlds 2026</h2>
<h3>Die Gesamttabelle</h3>
<p>Die <strong>Tabelle der Worlds 2026</strong> zeigt Siege, Niederlagen und Ausscheiden jedes Teams.</p>
<h3>So liest man die Tabelle</h3>
<p>Jede Zeile zeigt die <strong>Bilanz</strong> aus Siegen und Niederlagen eines Teams.</p>
<h2>Die Tabellen der Phasen</h2>
<h3>Die Finalphase</h3>
<p>Die Tabelle der <strong>Finalphase</strong> zeigt den Weg der Teams bis zum Titel.</p>
<h3>Die Swiss Stage</h3>
<p>Die <strong>Swiss Stage</strong> entschied über sechzehn Teams für das Viertelfinale.</p>
<h3>Das Play-In</h3>
<p>Das <strong>Play-In</strong> entschied über die Teams für die Swiss Stage.</p>
<h2>FAQ — Tabelle</h2>
<h3>Wer ist ausgeschieden?</h3>
<p>Ausgeschiedene Teams sind mit <strong>ausgeschieden</strong> in der Tabelle markiert.</p>
<h3>Wo sehe ich die Tabelle?</h3>
<p>Die Tabelle ist <strong>oben</strong> für jede Phase aufgelistet.</p>
<h2>Verantwortungsvoll spielen</h2>
<h3>Die Regeln</h3>
<p>Glücksspiel ist erst ab <strong>18 Jahren</strong> erlaubt und kann süchtig machen.</p>
<h3>Hilfe</h3>
<p>Hilfe bei Spielsucht bietet die <strong>BZgA</strong> unter 0800 1372700.</p>
""",
    },
}


def build_results(live, L, lang, old):
    order = ["knockouts", "swiss", "play_ins"]
    stages = {s["slug"]: s for s in live.get("stages", [])}
    groups = []
    for slug in order:
        st = stages.get(slug)
        if not st:
            continue
        done = [m for m in st.get("matches", []) if m.get("state") == "completed" and m.get("teams")]
        if done:
            groups.append((slug, done))
    cards = []
    for slug, done in groups:
        cards.append(f'<h3 class="match-group-title">{esc(L["stage_name"].get(slug, slug))}</h3>')
        cards.append('<div class="match-list">' + "".join(match_card(m, L, lang) for m in done) + '</div>')
    body = old["body"]
    body = re.sub(r'<div id="live-results"[^>]*></div>',
                  f'<div id="live-results" class="match-list">{"".join(cards)}</div>', body)
    return body


def build_standings(live, L, old):
    sts = live.get("standings", [])
    if not sts:
        return old["body"]
    blocks = [standings_table(st, L) for st in sts]
    body = re.sub(r'<div id="live-standings"[^>]*></div>',
                  f'<div id="live-standings" class="standings">{"".join(blocks)}</div>', old["body"])
    return body


def inject_text(body, text_block, anchor='<div class="stage-toggle">'):
    if text_block.strip() not in body:
        body = body.replace(anchor, text_block + anchor, 1)
    return body


def main():
    live = fetch_live()
    targets = {
        "fr": [("resultats", "results"), ("classement", "standings")],
        "de": [("ergebnisse", "results"), ("tabelle", "standings")],
    }
    for lang, pairs in targets.items():
        L = LABELS[lang]
        for slug, kind in pairs:
            fp = os.path.join(CONTENT, slug + ".json")
            if not os.path.exists(fp):
                print(f"  [skip] {slug}.json absent")
                continue
            old = json.load(open(fp, encoding="utf-8"))
            if kind == "results":
                body = build_results(live, L, lang, old)
            else:
                body = build_standings(live, L, old)
            body = inject_text(body, TEXT[lang][kind])
            old["body"] = body
            old["date_modified"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            with open(fp, "w", encoding="utf-8") as f:
                json.dump(old, f, ensure_ascii=False, indent=2)
            wc = len(re.sub(r"<[^>]+>", " ", body).split())
            print(f"  [ok] {slug}.json → {wc} mots body")


if __name__ == "__main__":
    main()
