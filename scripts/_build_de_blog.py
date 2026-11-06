#!/usr/bin/env python3
"""Construit le hub blog DE (content/blog-de.json) depuis les récaps DE + ajoute l'onglet « Blog » à nav_de.json."""
import json
import os

ROOT = os.environ.get("ESPORT_LOL_WORKDIR", "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir")
CONTENT = os.path.join(ROOT, "content")
NAV_DE = os.path.join(ROOT, "data", "nav_de.json")


def collect_de_recaps():
    recaps = []
    for fn in os.listdir(CONTENT):
        if not fn.endswith(".json"):
            continue
        try:
            with open(os.path.join(CONTENT, fn), encoding="utf-8") as f:
                d = json.load(f)
        except Exception:
            continue
        if isinstance(d, dict) and d.get("match_id") and d.get("lang") == "de":
            recaps.append(d)
    recaps.sort(key=lambda d: (d.get("date_published") or ""), reverse=True)
    return recaps


def recap_list_html(recaps):
    if not recaps:
        return '<p class="muted">Noch keine Spielberichte.</p>'
    items = []
    for r in recaps:
        date = r.get("date_published") or ""
        items.append(
            f'<p class="recap-item"><a href="/{r["slug"]}/">{r["h1"]}</a>'
            f'<span class="recap-date">· {date}</span></p>'
        )
    return "\n".join(items)


def build():
    recaps = collect_de_recaps()
    hub = {
        "slug": "blog", "lang": "de", "type": "hub", "silo": "blog",
        "title": "Blog — Spielberichte & Guides",
        "meta_title": "Blog Worlds LoL: Spielberichte & Guides | esport-lol",
        "meta_description": "Spielberichte und Zusammenfassungen der Worlds League of Legends 2026 auf Deutsch: Ergebnisse, Spielverlauf und VODs.",
        "h1": "Blog Worlds LoL",
        "intro": '<p class="lead">Die <strong>Spielberichte</strong> der Worlds 2026 auf einen Blick.</p>',
        "body": (
            "<p>Alle <strong>Spielberichte</strong> der Worlds 2026: Ergebnisse, Spielverlauf und die VODs zum Nachschauen.</p>"
            "<h2>Spielberichte</h2>" + recap_list_html(recaps)
        ),
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
            {"slug": "teams", "anchor": "Teams der Worlds"},
        ],
        "date_modified": "2026-10-29", "date_published": "2026-10-28",
    }
    with open(os.path.join(CONTENT, "blog-de.json"), "w", encoding="utf-8") as f:
        json.dump(hub, f, ensure_ascii=False, indent=2)

    nav = json.load(open(NAV_DE, encoding="utf-8"))
    if not any(s.get("slug") == "blog" for s in nav.get("silos", [])):
        nav["silos"].append({"label": "Blog", "slug": "blog", "pages": []})
        json.dump(nav, open(NAV_DE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("✓ nav_de.json : silo « Blog » ajouté")

    print(f"✓ blog-de.json construit ({len(recaps)} récaps DE)")


if __name__ == "__main__":
    build()
