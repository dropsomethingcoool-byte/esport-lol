import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
content = os.path.join(ROOT, "content")
pages = []
for fn in sorted(os.listdir(content)):
    if fn.endswith(".json"):
        p = json.load(open(os.path.join(content, fn), encoding="utf-8"))
        pages.append(p)
index = {(p.get("lang","fr"), p.get("slug","")): p for p in pages}
fr_slugs = {p["slug"] for p in pages if p.get("lang","fr")=="fr"}

FR_TO_DE = {"planning":"spielplan","resultats":"ergebnisse","classement":"tabelle","equipes":"teams","quarts-de-finale-worlds-2026":"viertelfinale-worlds-2026"}
DE_TO_FR = {v:k for k,v in FR_TO_DE.items()}

def cp(slug):
    if slug == "index": return "index"
    if slug.startswith("team-"):
        c = "equipe-"+slug[5:]
        return c if c in fr_slugs else "equipes"
    if slug.startswith("spieler-"):
        c = "joueur-"+slug[8:]
        return c if c in fr_slugs else "joueurs"
    if slug.endswith("-zusammenfassung"):
        c = slug[:-len("-zusammenfassung")]+"-resume"
        return c if c in fr_slugs else "blog"
    if slug in DE_TO_FR: return DE_TO_FR[slug]
    known = {"worlds-2026-spielplan":"planning","wetten-auf-lol":"parier-worlds-lol","datenschutz":"confidentialite","kontakt":"contact","ueber-uns":"a-propos","blog":"blog","teams":"equipes","spieler":"joueurs","spielplan":"planning","ergebnisse":"resultats","tabelle":"classement"}
    return known.get(slug, "index")

de = [p for p in pages if p.get("lang")=="de"]
print("DE pages:", len(de), "| FR pages:", len(pages)-len(de))
for p in de:
    s = p["slug"]
    print(f"  /de/{s}/  ->  /{cp(s)}/")
