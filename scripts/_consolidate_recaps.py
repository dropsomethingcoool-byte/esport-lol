#!/usr/bin/env python3
"""Consolidation des recaps minces (option B) — exécution complète.

- garde les matchs phares (quarts / demies / finale) en pages dédiées
- fusionne les recaps swiss + play-in dans des hubs par phase (FR + DE)
- supprime les recaps consolidés + régénère les listes blog.json / blog-de.json
- écrit data/recap_redirects.json (lu par build_htaccess pour les 301)

Usage : python3 scripts/_consolidate_recaps.py --apply
"""
import json, os, re, sys, glob, socket
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
DATA = os.path.join(ROOT, "data")
LIVE_URL = "https://esport-lol.com/live.json"


def fetch_live():
    _o = socket.getaddrinfo
    socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]
    import urllib.request
    urllib.request.urlretrieve(LIVE_URL, "/tmp/live_cons.json")
    return json.load(open("/tmp/live_cons.json", encoding="utf-8"))


def esc(s):
    return (str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"','&quot;'))


def extract_summary(body):
    m = re.search(r"<h2>Le déroulé de la série</h2>\s*<p>(.*?)</p>", body, re.S)
    if not m:
        m = re.search(r"<h2>.*?</h2>\s*<p>(.*?)</p>", body, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""


def matchup_hero(body):
    m = re.search(r'<div class="matchup-hero">.*?</div></div>', body, re.S)
    return m.group(0) if m else ""


HUB_TEXT = {
    ("fr", "swiss"): (
        '<h2>Tous les matchs du swiss stage</h2><h3>Les résultats complets</h3>',
        '<h3>Le bilan de la phase</h3><p>Le <strong>swiss stage</strong> a qualifié huit équipes pour les quarts de finale des Worlds 2026.</p>'
        '<h2>La suite du tournoi</h2><h3>La phase finale</h3><p>Retrouvez les quarts, demies et finale dans la <a href="/resultats/"><strong>phase finale</strong></a> des Worlds.</p>'
        '<h3>Les autres phases</h3><p>Consultez aussi le <a href="/planning/"><strong>planning des Worlds</strong></a> pour l\'ensemble des matchs.</p>',
    ),
    ("fr", "play_ins"): (
        '<h2>Tous les matchs du play-in</h2><h3>Les résultats complets</h3>',
        '<h3>Le bilan de la phase</h3><p>Le <strong>play-in</strong> a qualifié quatre équipes pour le swiss stage des Worlds 2026.</p>'
        '<h2>La suite du tournoi</h2><h3>Le swiss stage</h3><p>Les équipes qualifiées ont rejoint le <a href="/resultats-swiss-stage-worlds-2026/"><strong>swiss stage</strong></a> des Worlds.</p>'
        '<h3>Les autres phases</h3><p>Retrouvez <a href="/resultats/"><strong>tous les résultats</strong></a> des Worlds 2026.</p>',
    ),
    ("de", "swiss"): (
        '<h2>Alle Spiele der Swiss Stage</h2><h3>Die Ergebnisse</h3>',
        '<h3>Die Bilanz der Phase</h3><p>Die <strong>Swiss Stage</strong> qualifizierte acht Teams für das Viertelfinale der Worlds 2026.</p>'
        '<h2>Der weitere Verlauf</h2><h3>Die Finalphase</h3><p>Viertelfinale, Halbfinale und Finale finden Sie in der <a href="/de/ergebnisse/"><strong>Finalphase</strong></a> der Worlds.</p>'
        '<h3>Die anderen Phasen</h3><p>Siehe auch den <a href="/de/spielplan/"><strong>Spielplan der Worlds</strong></a> für alle Spiele.</p>',
    ),
    ("de", "play_ins"): (
        '<h2>Alle Spiele des Play-In</h2><h3>Die Ergebnisse</h3>',
        '<h3>Die Bilanz der Phase</h3><p>Das <strong>Play-In</strong> qualifizierte vier Teams für die Swiss Stage der Worlds 2026.</p>'
        '<h2>Der weitere Verlauf</h2><h3>Die Swiss Stage</h3><p>Die qualifizierten Teams zogen in die <a href="/de/ergebnisse-swiss-stage/"><strong>Swiss Stage</strong></a> der Worlds ein.</p>'
        '<h3>Die anderen Phasen</h3><p>Siehe <a href="/de/ergebnisse/"><strong>alle Ergebnisse</strong></a> der Worlds 2026.</p>',
    ),
}


def build_hub_body(lang, stage, rs):
    pre, post = HUB_TEXT[(lang, stage)]
    entries = []
    for r in rs:
        entries.append(r["hero"])
        entries.append(f'<div class="match-summary">{esc(r["summary"])}</div>')
    return pre + "\n" + "\n".join(entries) + "\n" + post


def main():
    apply = "--apply" in sys.argv
    live = fetch_live()
    mid_to = {}
    for st in live.get("stages", []):
        for m in st.get("matches", []):
            mid_to[m.get("id")] = (st.get("slug"), m)

    recaps = []
    for fp in glob.glob(os.path.join(CONTENT, "*-resume.json")) + glob.glob(os.path.join(CONTENT, "*-zusammenfassung.json")):
        d = json.load(open(fp, encoding="utf-8"))
        mid = d.get("match_id")
        if not mid or mid not in mid_to:
            continue
        stage, m = mid_to[mid]
        lang = "de" if (d.get("lang") == "de" or fp.endswith("-zusammenfassung.json")) else "fr"
        recaps.append({"lang": lang, "slug": d["slug"], "stage": stage, "match": m,
                       "summary": extract_summary(d.get("body", "")), "hero": matchup_hero(d.get("body", "")),
                       "date": d.get("date_published", ""), "title": d.get("title", "")})

    keep = [r for r in recaps if r["stage"] == "knockouts"]
    consolidate = [r for r in recaps if r["stage"] != "knockouts"]

    from collections import defaultdict
    groups = defaultdict(list)
    for r in consolidate:
        groups[(r["lang"], r["stage"])].append(r)
    for k in groups:
        groups[k].sort(key=lambda r: r["match"].get("startTime", ""))

    hubs = {
        ("fr", "swiss"): {"slug": "resultats-swiss-stage-worlds-2026", "title": "Résultats du swiss stage des Worlds 2026"},
        ("fr", "play_ins"): {"slug": "resultats-play-in-worlds-2026", "title": "Résultats du play-in des Worlds 2026"},
        ("de", "swiss"): {"slug": "ergebnisse-swiss-stage", "title": "Ergebnisse der Swiss Stage der Worlds 2026"},
        ("de", "play_ins"): {"slug": "ergebnisse-play-in", "title": "Ergebnisse des Play-In der Worlds 2026"},
    }

    hub_meta = {}
    redirects = []

    if apply:
        for (lang, stage), rs in groups.items():
            hub = hubs[(lang, stage)]
            body = build_hub_body(lang, stage, rs)
            page = {
                "slug": hub["slug"], "lang": lang, "type": "article", "silo": "blog",
                "title": hub["title"], "meta_title": hub["title"],
                "meta_description": f"Tous les résultats du {stage.replace('_',' ')} des Worlds 2026 : scores et résumé de chaque match.",
                "h1": hub["title"],
                "intro": f"<p class=\"lead\">Tous les <strong>résultats</strong> des matchs de cette phase des Worlds 2026.</p>",
                "body": body,
                "related": [{"slug": "planning", "anchor": "planning des Worlds"}, {"slug": "resultats", "anchor": "tous les résultats"}],
                "date_modified": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                "date_published": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            }
            json.dump(page, open(os.path.join(CONTENT, hub["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            hub_meta[hub["slug"]] = {"lang": lang, "date": page["date_published"], "title": hub["title"]}
            for r in rs:
                prefix = "de/" if lang == "de" else ""
                redirects.append((prefix + r["slug"], prefix + hub["slug"]))
            print(f"  ✓ hub {hub['slug']} ({lang}/{stage}) : {len(rs)} matchs")

        # suppression des recaps consolidés
        for r in consolidate:
            fp = os.path.join(CONTENT, r["slug"] + ".json")
            if os.path.exists(fp):
                os.remove(fp)
        print(f"  ✓ supprimé {len(consolidate)} recaps")

        # redirects -> data/recap_redirects.json
        json.dump(redirects, open(os.path.join(DATA, "recap_redirects.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"  ✓ {len(redirects)} redirects écrits dans data/recap_redirects.json")

        # mise à jour blog.json (FR) et blog-de.json (DE)
        for blog_slug, lang in (("blog", "fr"), ("blog-de", "de")):
            fp = os.path.join(CONTENT, blog_slug + ".json")
            if not os.path.exists(fp):
                continue
            d = json.load(open(fp, encoding="utf-8"))
            body = d.get("body", "")
            kept = sorted([r for r in keep if r["lang"] == lang], key=lambda r: r["date"], reverse=True)
            hubs_lang = [v for k, v in hub_meta.items() if v["lang"] == lang]
            # on construit la nouvelle liste recap-item
            items = []
            for h in hubs_lang:
                items.append(f'<p class="recap-item"><a href="/{h.get("slug")}/">{esc(h["title"])}</a><span class="recap-date">· {h["date"]}</span></p>')
            for r in kept:
                items.append(f'<p class="recap-item"><a href="/{r["slug"]}/">{esc(r["title"])}</a><span class="recap-date">· {r["date"]}</span></p>')
            new_block = "\n".join(items)
            body = re.sub(r"<!-- RECAPS_START -->.*?<!-- RECAPS_END -->",
                          "<!-- RECAPS_START -->\n" + new_block + "\n<!-- RECAPS_END -->", body, flags=re.S)
            d["body"] = body
            json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f"  ✓ blog {blog_slug}.json mis à jour : {len(hubs_lang)} hubs + {len(kept)} matchs phares")
    else:
        print(f"knockouts gardés: {len(keep)} | à consolider: {len(consolidate)}")
        for (lang, stage), rs in sorted(groups.items()):
            print(f"  hub {hubs[(lang,stage)]['slug']} ({lang}/{stage}): {len(rs)} matchs")
        print(f"\n({len(consolidate)} recaps seraient supprimés + {len(groups)} hubs créés. Passer --apply.)")


if __name__ == "__main__":
    main()
