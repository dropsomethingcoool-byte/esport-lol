#!/usr/bin/env python3
"""Rattrapage VOD : ajoute la vidéo aux récaps de match qui n'en ont pas encore.

- Idempotent (saute si 'vod-embed' présent).
- Cron no_agent : SILENCIEUX si rien à ajouter ; sinon generate.py + deploy.py + résumé.
- Usage manuel : --dry (aperçu) / --verbose (détail des échecs).

Source : API lolesports getEventDetails (provider youtube) — aucune VOD inventée.
"""
import json
import os
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
SCRIPTS = os.path.join(ROOT, "scripts")
API = "https://esports-api.lolesports.com/persisted/gw"
KEY = "0TvQnueqKa5mxJntVWt0w4LpLfEkrV1Ta8rQBb9Z"
PREFERRED = ["fr-FR", "en-US", "en-GB"]


def get(path):
    req = urllib.request.Request(API + path, headers={"x-api-key": KEY, "Accept": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8"))


def pick_vod_urls(mid):
    """URLs embed YouTube uniques du match (une par manche si plusieurs)."""
    d = get(f"/getEventDetails?hl=fr-FR&id={mid}")
    games = (((d.get("data", {}).get("event") or {}).get("match") or {}).get("games")) or []
    urls = []
    for g in games:
        if g.get("state") != "completed":
            continue
        vods = g.get("vods") or []
        chosen = None
        for lang in PREFERRED:
            for v in vods:
                if v.get("locale") == lang and v.get("provider") == "youtube":
                    chosen = v
                    break
            if chosen:
                break
        if not chosen:
            for v in vods:
                if v.get("provider") == "youtube":
                    chosen = v
                    break
        if chosen and chosen.get("parameter"):
            urls.append(f"https://www.youtube.com/embed/{chosen['parameter']}")
    seen = []
    for u in urls:
        if u not in seen:
            seen.append(u)
    return seen


def embed(url, title):
    return ('<div class="vod-embed"><iframe src="' + url + '" title="' + title + '" loading="lazy" '
            'allowfullscreen allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
            'gyroscope; picture-in-picture"></iframe></div>')


def run(cmd, timeout=600):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)


def main():
    dry = "--dry" in sys.argv
    verbose = "--verbose" in sys.argv
    added = []
    for fn in sorted(os.listdir(CONTENT)):
        base = fn[:-5]
        if not (base.endswith("-resume") or base.endswith("-zusammenfassung")):
            continue
        path = os.path.join(CONTENT, fn)
        d = json.load(open(path, encoding="utf-8"))
        body = d.get("body", "")
        if "vod-embed" in body:
            continue
        mid = d.get("match_id")
        if not mid:
            if verbose:
                print(f"(pas de match_id) {base}")
            continue
        try:
            urls = pick_vod_urls(mid)
        except Exception as e:
            if verbose:
                print(f"(API KO) {base} [{mid}] : {e}")
            continue
        if not urls:
            if verbose:
                print(f"(aucune VOD) {base}")
            continue
        lang = d.get("lang", "fr")
        title = "Match nochmal ansehen" if lang == "de" else "Revivre le match"
        block = f"<h2>{title}</h2>" + "".join(embed(u, title) for u in urls) + "\n"
        if 'class="source-line"' in body:
            idx = body.index('class="source-line"')
            pstart = body.rfind("<p", 0, idx)
            new_body = body[:pstart] + block + body[pstart:]
        else:
            new_body = body.rstrip() + "\n" + block
        if dry:
            print(f"(dry) {base} -> {len(urls)} VOD")
            continue
        d["body"] = new_body
        json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        added.append(base)

    if dry:
        print(f"(dry) {len(added)} récap(s) seraient enrichis")
        return 0

    if not added:
        return 0  # silencieux (cron no_agent)

    rc = run([sys.executable, os.path.join(SCRIPTS, "generate.py")])
    if rc.returncode != 0:
        print(f"ERREUR generate.py : {(rc.stderr or '')[:500]}", file=sys.stderr)
        return 1
    rc = run([sys.executable, os.path.join(SCRIPTS, "deploy.py")])
    if rc.returncode != 0:
        print(f"ERREUR deploy.py : {(rc.stderr or '')[:500]}", file=sys.stderr)
        return 1

    print("VOD ajoutées à " + str(len(added)) + " récap(s) : " + ", ".join(added))
    return 0


if __name__ == "__main__":
    sys.exit(main())
