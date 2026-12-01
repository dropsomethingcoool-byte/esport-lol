#!/usr/bin/env python3
"""Retire le silo DE : archive les fichiers DE hors de content/ et génère
data/de_redirects.json (mapping fin DE slug -> FR slug pour les 301)."""
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
ARCHIVE = os.path.join(ROOT, "de_archive")

# --- mapping DE slug -> FR slug (les "/de/index/" et "/de/" sont gérés par le catch-all) ---
# Dérivations automatiques complétées par les cas spéciaux ci-dessous.
def build_mapping(pages):
    fr_slugs = {p["slug"] for p in pages if p.get("lang", "fr") == "fr"}
    mapping = {}

    def add(de, fr):
        mapping[de] = fr

    for p in pages:
        if p.get("lang") != "de":
            continue
        slug = p["slug"]
        if slug == "index":
            continue  # catch-all ^de(?:/.*)?$ gère /de/
        if slug.startswith("team-"):
            c = "equipe-" + slug[5:]
            add(slug, c if c in fr_slugs else "equipes")
        elif slug.startswith("spieler-"):
            c = "joueur-" + slug[8:]
            add(slug, c if c in fr_slugs else "joueurs")
        elif slug.endswith("-zusammenfassung") and not slug.endswith("-2"):
            c = slug[: -len("-zusammenfassung")] + "-resume"
            add(slug, c if c in fr_slugs else "blog")
        else:
            # cas spéciaux explicites (hubs, légal, money, recaps -2 sans équivalent FR)
            special = {
                "spielplan": "planning",
                "worlds-2026-spielplan": "planning",
                "ergebnisse": "resultats",
                "ergebnisse-swiss-stage": "resultats-swiss-stage-worlds-2026",
                "ergebnisse-play-in": "resultats-play-in-worlds-2026",
                "tabelle": "classement",
                "viertelfinale-worlds-2026": "quarts-de-finale-worlds-2026",
                "teams": "equipes",
                "spieler": "joueurs",
                "blog": "blog",
                "wetten-auf-lol": "parier-worlds-lol",
                "datenschutz": "confidentialite",
                "kontakt": "contact",
                "ueber-uns": "a-propos",
                "gen-vs-ig-zusammenfassung-2": "gen-vs-ig-resume-2",
                "gen-vs-lyon-zusammenfassung-2": "gen-vs-lyon-resume-2",
                "kc-vs-mvk-zusammenfassung-2": "resultats-play-in-worlds-2026",
                "mvk-vs-fur-zusammenfassung-2": "resultats-play-in-worlds-2026",
            }
            add(slug, special.get(slug, "index"))
    return mapping


def main():
    pages = []
    de_files = []
    for fn in sorted(os.listdir(CONTENT)):
        if not fn.endswith(".json"):
            continue
        p = json.load(open(os.path.join(CONTENT, fn), encoding="utf-8"))
        pages.append(p)
        if p.get("lang") == "de":
            de_files.append(fn)

    mapping = build_mapping(pages)

    # 1) Archive les fichiers DE + supports
    for sub in ("content", "data", "templates"):
        os.makedirs(os.path.join(ARCHIVE, sub), exist_ok=True)

    moved = []
    for fn in de_files:
        src = os.path.join(CONTENT, fn)
        dst = os.path.join(ARCHIVE, "content", fn)
        shutil.move(src, dst)
        moved.append(f"content/{fn}")

    for rel in ("data/nav_de.json", "templates/base_de.html"):
        src = os.path.join(ROOT, rel)
        if os.path.exists(src):
            shutil.move(src, os.path.join(ARCHIVE, rel.replace("/", os.sep)))
            moved.append(rel)

    # 2) Écrit data/de_redirects.json (dict ordonné, déterministe)
    out = {k: mapping[k] for k in sorted(mapping)}
    with open(os.path.join(ROOT, "data", "de_redirects.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"{len(de_files)} fichiers DE archivés + nav_de/base_de")
    print(f"{len(mapping)} entrées de redirection écrites dans data/de_redirects.json")
    for k, v in out.items():
        print(f"  de/{k} -> {v}")


if __name__ == "__main__":
    main()
