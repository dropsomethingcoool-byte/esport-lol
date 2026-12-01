#!/usr/bin/env python3
"""
Générateur de site statique — esport-lol.com (bilingue FR/DE)
=============================================================
Construit le dossier `site/` (déployable tel quel sur cPanel) à partir de :
  - content/*.json   : contenu de chaque page (champ `lang` optionnel, défaut "fr")
  - data/nav.json    : structure du menu FR
  - data/nav_de.json : structure du menu DE
  - templates/base.html     : squelette HTML FR
  - templates/base_de.html  : squelette HTML DE

URLs propres (sans .html) via structure en dossiers :
  index.json                  -> site/index.html            -> https://esport-lol.com/
  worlds-2026-spielplan.json  -> site/de/worlds-2026-spielplan/index.html -> https://esport-lol.com/de/worlds-2026-spielplan/

Usage :  python3 scripts/generate.py
Dépendances : aucune (stdlib uniquement).
"""
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(ROOT, "content")
TEMPLATE_PATH = os.path.join(ROOT, "templates", "base.html")
TEMPLATE_DE_PATH = os.path.join(ROOT, "templates", "base_de.html")
NAV_PATH = os.path.join(ROOT, "data", "nav.json")
NAV_DE_PATH = os.path.join(ROOT, "data", "nav_de.json")
ASSETS_DIR = os.path.join(ROOT, "assets")
SITE_DIR = os.path.join(ROOT, "site")
PHP_DIR = os.path.join(ROOT, "php")

BASE_URL = "https://esport-lol.com"

# Paires réciproques FR <-> DE (pages « cœur » équivalentes), pour les balises hreflang.
# Les récaps de matchs sont déduits par convention de slug : `-resume` (fr) <-> `-zusammenfassung` (de).
FR_TO_DE = {
    "planning": "spielplan",
    "resultats": "ergebnisse",
    "classement": "tabelle",
    "equipes": "teams",
    "quarts-de-finale-worlds-2026": "viertelfinale-worlds-2026",
}
DE_TO_FR = {v: k for k, v in FR_TO_DE.items()}

# Slug de la page « confidentialité » par langue (le footer DE pointe vers Datenschutz, pas Confidentialité).
LEGAL_SLUG = {"fr": "confidentialite", "de": "datenschutz"}

# Chaînes d'interface localisées (breadcrumb, auteur, footer, TOC, JSON-LD)
STRINGS = {
    "fr": {
        "home": "Accueil",
        "breadcrumb_aria": "Fil d'Ariane",
        "updated": "Mis à jour le",
        "read_more": "À lire aussi",
        "toc": "Sommaire",
        "footer_site": "Le site",
        "confidentialite": "Confidentialité",
        "lang": "fr-FR",
        "og_locale": "fr_FR",
    },
    "de": {
        "home": "Startseite",
        "breadcrumb_aria": "Brotkrumen",
        "updated": "Aktualisiert am",
        "read_more": "Weiterlesen",
        "toc": "Inhalt",
        "footer_site": "Das Projekt",
        "confidentialite": "Datenschutz",
        "lang": "de-DE",
        "og_locale": "de_DE",
    },
}


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def page_lang(page):
    return page.get("lang", "fr")


def S(page, key):
    """Chaîne localisée pour la langue de la page."""
    return STRINGS.get(page_lang(page), STRINGS["fr"]).get(key, key)


def slug_to_file(slug, lang="fr"):
    """Chemin du fichier généré (structure en dossiers pour URL propres)."""
    if slug == "index":
        return "index.html" if lang == "fr" else "de/index.html"
    prefix = "de/" if lang == "de" else ""
    return f"{prefix}{slug}/index.html"


def url_for(slug, lang="fr"):
    """URL relative du site (propre, sans .html)."""
    if slug == "index":
        return "/de/" if lang == "de" else "/"
    prefix = "/de" if lang == "de" else ""
    return f"{prefix}/{slug}/"


def abs_url(slug, lang="fr"):
    return f"{BASE_URL}{url_for(slug, lang)}"


def cover_image_url(page):
    """URL JPG de la couverture d'article (og:image / JSON-LD), ou None.
    Les réseaux sociaux ne lisent pas le webp -> on renvoie la version .jpg."""
    m = re.search(r'<img[^>]*class="article-cover"[^>]*src="([^"]+)"', page.get("body", ""))
    if not m:
        return None
    src = m.group(1)
    url = src if src.startswith("http") else BASE_URL + src
    return url.rsplit(".webp", 1)[0] + ".jpg"


def add_img_lazy(body):
    """Ajoute loading=lazy + decoding=async aux <img> sans attribut loading.
    Le LCP du site est le titre (texte) — aucune grande image au-dessus de la ligne
    de flottaison — donc tout passer en lazy est sûr et économise du réseau sur mobile."""
    def repl(m):
        tag = m.group(0)
        if re.search(r"\bloading\s*=", tag):
            return tag
        if re.search(r"\bdecoding\s*=", tag):
            return tag.replace("<img", '<img loading="lazy"', 1)
        return tag.replace("<img", '<img loading="lazy" decoding="async"', 1)
    return re.sub(r"<img\b[^>]*>", repl, body)


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
def build_nav(nav, lang):
    parts = []
    # « Accueil » retiré du menu (le logo du header pointe déjà vers l'accueil)

    for silo in nav.get("silos", []):
        if silo.get("pages"):
            children = "".join(
                f'<a href="{url_for(p["slug"], lang)}">{p["label"]}</a>'
                for p in silo["pages"]
            )
            hub_label = silo.get("hub_label") or f"Tout {silo['label'].lower()}"
            parts.append(
                f'<div class="nav-item has-children">{silo["label"]}'
                f'<div class="nav-dropdown"><a href="{url_for(silo["slug"], lang)}">{hub_label}</a>'
                f"{children}</div></div>"
            )
        else:
            parts.append(f'<a class="nav-item" href="{url_for(silo["slug"], lang)}">{silo["label"]}</a>')

    for s in nav.get("static", []):
        parts.append(f'<a class="nav-item" href="{url_for(s["slug"], lang)}">{s["label"]}</a>')

    return "".join(parts)


def build_footer(nav, lang):
    cols = []
    for silo in nav.get("silos", []):
        links = [f'<a href="{url_for(silo["slug"], lang)}">{silo["label"]}</a>']
        links += [
            f'<a href="{url_for(p["slug"], lang)}">{p["label"]}</a>'
            for p in silo.get("pages", [])
        ]
        cols.append(f'<div><h3>{silo["label"]}</h3><ul><li>' + "</li><li>".join(links) + "</li></ul></div>")

    static_links = "".join(
        f'<li><a href="{url_for(s["slug"], lang)}">{s["label"]}</a></li>'
        for s in nav.get("static", [])
    )
    static_links += f'<li><a href="{url_for(LEGAL_SLUG.get(lang, "confidentialite"), lang)}">{STRINGS[lang]["confidentialite"]}</a></li>'
    cols.append(f'<div><h3>{STRINGS[lang]["footer_site"]}</h3><ul>{static_links}</ul></div>')

    return "".join(cols)


# ---------------------------------------------------------------------------
# Breadcrumb
# ---------------------------------------------------------------------------
def build_breadcrumb(page, nav, lang):
    silo_label = None
    silo_slug = None
    for silo in nav.get("silos", []):
        if silo.get("slug") == page.get("silo"):
            silo_label = silo["label"]
            silo_slug = silo["slug"]
            break

    items = [f'<a href="{url_for("index", lang)}">{STRINGS[lang]["home"]}</a>']
    if silo_label and page.get("type") not in ("home",):
        items.append(f'<a href="{url_for(silo_slug, lang)}">{silo_label}</a>')
    items.append(f'<span class="current">{page.get("h1", page.get("title", ""))}</span>')

    return '<nav class="breadcrumb" aria-label="' + STRINGS[lang]["breadcrumb_aria"] + '">' + ' <span class="sep">›</span> '.join(items) + "</nav>"


# ---------------------------------------------------------------------------
# Author line
# ---------------------------------------------------------------------------
def build_author_line(page, lang):
    d = page.get("date_modified", "")
    return (
        '<div class="author-line">'
        f'<span class="trust">✓ {STRINGS[lang]["updated"]} <time datetime="{d}">{d}</time></span>'
        "</div>"
    )


# ---------------------------------------------------------------------------
# Related (maillage interne sortant)
# ---------------------------------------------------------------------------
def build_related(page, lang):
    related = page.get("related", [])
    if not related:
        return ""
    links = []
    for r in related:
        if isinstance(r, dict):
            slug = r.get("slug")
            anchor = r.get("anchor") or slug.replace("-", " ").title()
        else:
            slug = r
            anchor = slug.replace("-", " ").title()
        links.append(f'<a href="{url_for(slug, lang)}">{anchor}</a>')
    return (
        f'<section class="related"><h2>{STRINGS[lang]["read_more"]}</h2>'
        f'<div class="related-links">{"".join(links)}</div></section>'
    )


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------
def build_jsonld(page, lang, nav=None):
    ptype = page.get("type", "page")
    slug = page.get("slug", "")
    date_mod = page.get("date_modified", "")
    date_pub = page.get("date_published", date_mod)
    inlang = STRINGS[lang]["lang"]

    # BreadcrumbList (fil d'Ariane) — toutes pages sauf home
    bc = []
    if ptype != "home":
        items = [{"@type": "ListItem", "position": 1, "name": STRINGS[lang]["home"], "item": abs_url("index", lang)}]
        silo_slug = page.get("silo")
        silo_label = None
        if nav:
            for silo in nav.get("silos", []):
                if silo.get("slug") == silo_slug:
                    silo_label = silo["label"]
                    break
        pos = 2
        if silo_label:
            items.append({"@type": "ListItem", "position": pos, "name": silo_label, "item": abs_url(silo_slug, lang)})
            pos += 1
        items.append({"@type": "ListItem", "position": pos, "name": page.get("h1", page.get("title", "")), "item": abs_url(slug, lang)})
        bc.append({"@type": "BreadcrumbList", "itemListElement": items})

    if ptype == "home":
        data = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "name": "esport-lol",
                    "url": f"{BASE_URL}/",
                    "inLanguage": inlang,
                },
                {
                    "@type": "SportsEvent",
                    "name": "Worlds 2026 — League of Legends",
                    "description": "Championnat du monde de League of Legends 2026 : planning, résultats et classement.",
                    "startDate": "2026-10-15",
                    "endDate": "2026-11-05",
                    "eventStatus": "https://schema.org/EventScheduled",
                    "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                    "location": {
                        "@type": "Place",
                        "name": "Allen (Texas)",
                        "address": {"@type": "PostalAddress", "addressLocality": "Allen", "addressRegion": "Texas", "addressCountry": "US"},
                    },
                    "organizer": {
                        "@type": "Organization",
                        "name": "Riot Games",
                        "url": "https://www.riotgames.com",
                    },
                    "url": f"{BASE_URL}/",
                    "inLanguage": inlang,
                },
            ],
        }
    elif slug.startswith(("team-", "equipe-")):
        data = {"@context": "https://schema.org", "@graph": [
            {
                "@type": "SportsTeam",
                "name": page.get("h1", page.get("title", "")),
                "url": abs_url(slug, lang),
                "sport": "League of Legends",
                "logo": page.get("logo", ""),
                "memberOf": {"@type": "SportsOrganization", "name": "Worlds 2026 — League of Legends"},
                "inLanguage": inlang,
            },
        ] + bc}
    elif slug.startswith(("spieler-", "joueur-")):
        person = {
            "@type": "Person",
            "name": page.get("h1", page.get("title", "")),
            "url": abs_url(slug, lang),
            "jobTitle": page.get("role", ""),
            "nationality": page.get("country", ""),
            "inLanguage": inlang,
        }
        if page.get("photo"):
            person["image"] = BASE_URL + page["photo"]
        if page.get("team_slug"):
            person["memberOf"] = {"@type": "SportsTeam", "name": page.get("team_name", ""), "url": abs_url(page["team_slug"], lang)}
        data = {"@context": "https://schema.org", "@graph": [person] + bc}
    elif ptype in ("comparatif", "article"):
        data = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": page.get("h1", page.get("title", "")),
            "description": page.get("meta_description", ""),
            "publisher": {
                "@type": "Organization",
                "name": "esport-lol",
                "url": BASE_URL,
            },
            "datePublished": date_pub,
            "dateModified": date_mod,
            "mainEntityOfPage": abs_url(page["slug"], lang),
            "inLanguage": inlang,
        }
        cover = cover_image_url(page)
        if cover:
            data["image"] = cover
        faq = page.get("faq")
        if faq:
            graph = [data, {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q["question"],
                        "acceptedAnswer": {"@type": "Answer", "text": q["answer"]},
                    }
                    for q in faq
                ],
            }] + bc
            data = {"@context": "https://schema.org", "@graph": graph}
        elif bc:
            data = {"@context": "https://schema.org", "@graph": [data] + bc}
    elif ptype == "about":
        data = {
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": page.get("h1", "À propos"),
            "url": abs_url(page["slug"], lang),
            "inLanguage": inlang,
        }
        if bc:
            data = {"@context": "https://schema.org", "@graph": [data] + bc}
    elif ptype == "contact":
        data = {
            "@context": "https://schema.org",
            "@type": "ContactPage",
            "name": page.get("h1", "Contact"),
            "url": abs_url(page["slug"], lang),
            "inLanguage": inlang,
        }
        if bc:
            data = {"@context": "https://schema.org", "@graph": [data] + bc}
    else:
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page.get("h1", page.get("title", "")),
            "url": abs_url(page["slug"], lang),
            "inLanguage": inlang,
        }
        if bc:
            data = {"@context": "https://schema.org", "@graph": [data] + bc}

    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


# ---------------------------------------------------------------------------
# Encart "Demander un devis / un tarif" dans les TOP 5/10 (pages comparatif)
# ---------------------------------------------------------------------------
def inject_pro_cta(body, page):
    """Ajoute un bouton de mise en relation sous chaque pro d'un TOP 5/10."""
    silo = page.get("silo", "artisans")
    label = "Demander un devis" if silo == "artisans" else "Demander un tarif"
    slug = html.escape(page.get("slug", ""), quote=True)

    def process_ol(m):
        inner = m.group(1)

        def process_li(lm):
            li = lm.group(0)
            if "pro-name" not in li:
                return li
            nm = re.search(r'<p class=["\']pro-name["\']>(.*?)</p>', li, re.S)
            name = ""
            if nm:
                name = re.sub(r"<[^>]+>", "", nm.group(1)).strip()
            btn = (
                '<p class="pro-cta-wrap">'
                f'<button type="button" class="pro-cta" '
                f'data-pro="{html.escape(name, quote=True)}" '
                f'data-page="{slug}" '
                f'data-intent="{html.escape(label, quote=True)}">{label}</button>'
                "</p>"
            )
            return re.sub(r"</li>\s*$", btn + "</li>", li)

        new_inner = re.sub(r"<li[^>]*>.*?</li>", process_li, inner, flags=re.S)
        return m.group(0).replace(inner, new_inner)

    return re.sub(r'<ol class="top(?:5|10)">(.*?)</ol>', process_ol, body, flags=re.S)


# ---------------------------------------------------------------------------
# Table des matières (auto) pour les articles longs
# ---------------------------------------------------------------------------
def build_toc(body, lang):
    """Génère une TOC ancrée depuis les H2, si le body a au moins 3 H2."""
    hs = re.findall(r"<h2[^>]*>(.*?)</h2>", body, flags=re.S)
    if len(hs) < 3:
        return ""
    items = []
    for i, h in enumerate(hs):
        text = re.sub(r"<[^>]+>", "", h).strip()
        if not text:
            continue
        slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
        items.append(f'<li><a href="#{slug}">{text}</a></li>')
    if not items:
        return ""
    return (
        '<details class="toc">'
        f'<summary class="toc-title">{STRINGS[lang]["toc"]} <span class="toc-toggle">▾</span></summary>'
        f'<ol>{"".join(items)}</ol></details>'
    )


def add_heading_ids(body):
    """Ajoute un id ancré aux H2 (pour la TOC)."""
    def repl(m):
        attrs = m.group(1)
        inner = m.group(2)
        text = re.sub(r"<[^>]+>", "", inner).strip()
        slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
        return f'<h2{attrs} id="{slug}">{inner}</h2>'
    return re.sub(r"<h2([^>]*)>(.*?)</h2>", repl, body, flags=re.S)


# ---------------------------------------------------------------------------
# Main content assembly
# ---------------------------------------------------------------------------
def build_main(page, nav, lang):
    ptype = page.get("type", "page")

    if ptype == "home":
        return '<main class="content">' + add_img_lazy(page.get("body", "")) + "</main>"

    breadcrumb = build_breadcrumb(page, nav, lang)
    author_line = build_author_line(page, lang)
    related = build_related(page, lang)
    lead = page.get("intro", "")
    body = page.get("body", "")
    if ptype == "comparatif":
        body = inject_pro_cta(body, page)

    # Table des matières pour les articles longs (seulement les articles blog)
    if ptype == "article" and len(re.findall(r"<h2[^>]*>", body)) >= 3:
        body = add_heading_ids(body)
        toc = build_toc(body, lang)
        body = toc + body

    body = add_img_lazy(body)

    return (
        '<main class="content">'
        f"{breadcrumb}"
        '<article>'
        '<header class="page-header">'
        f'<h1>{page.get("h1", page.get("title", ""))}</h1>'
        f'{lead}'
        f"{author_line}"
        "</header>"
        f"{body}"
        f"{related}"
        "</article>"
        "</main>"
    )


# ---------------------------------------------------------------------------
# Hreflang (balises réciproques FR <-> DE)
# ---------------------------------------------------------------------------
def hreflang_counterpart(slug, lang, index):
    """Slug + langue de la page équivalente dans l'autre langue, ou None.
    `index` = ensemble de tuples (lang, slug) des pages existantes."""
    if lang == "fr":
        if slug.startswith("joueur-"):
            cand = "spieler-" + slug[len("joueur-"):]
        elif slug.startswith("equipe-"):
            cand = "team-" + slug[len("equipe-"):]
        else:
            cand = FR_TO_DE.get(slug) or slug.replace("-resume", "-zusammenfassung")
        return ("de", cand) if ("de", cand) in index else None
    if slug.startswith("spieler-"):
        cand = "joueur-" + slug[len("spieler-"):]
    elif slug.startswith("team-"):
        cand = "equipe-" + slug[len("team-"):]
    else:
        cand = DE_TO_FR.get(slug) or slug.replace("-zusammenfassung", "-resume")
    return ("fr", cand) if ("fr", cand) in index else None


def build_hreflang(page, lang, index):
    """Série de <link rel=alternate hreflang> : self + réciproque + x-default."""
    slug = page["slug"]
    self_lang = "de" if lang == "de" else "fr"
    cp = hreflang_counterpart(slug, lang, index)
    # x-default -> version par défaut (FR) de la page, sinon home FR.
    xdefault = (
        abs_url(slug, lang)
        if lang == "fr"
        else (abs_url(cp[1], cp[0]) if cp else abs_url("index", "fr"))
    )
    links = [f'<link rel="alternate" hreflang="{self_lang}" href="{abs_url(slug, lang)}">']
    if cp:
        links.append(f'<link rel="alternate" hreflang="{cp[0]}" href="{abs_url(cp[1], cp[0])}">')
    links.append(f'<link rel="alternate" hreflang="x-default" href="{xdefault}">')
    return "\n  ".join(links)


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------
def render(page, nav, lang, index):
    tpl_path = TEMPLATE_DE_PATH if lang == "de" else TEMPLATE_PATH
    with open(tpl_path, "r", encoding="utf-8") as f:
        tpl = f.read()

    og_image = cover_image_url(page) or f"{BASE_URL}/assets/img/og-image.png"
    canonical = abs_url(page["slug"], lang)

    replacements = {
        "__META_TITLE__": page.get("meta_title", page.get("title", "")),
        "__META_DESC__": page.get("meta_description", ""),
        "__CANONICAL__": canonical,
        "__OG_IMAGE__": og_image,
        "__HREFLANG__": build_hreflang(page, lang, index),
        "__JSONLD__": build_jsonld(page, lang, nav),
        "__NAV__": build_nav(nav, lang),
        "__MAIN__": build_main(page, nav, lang),
        "__FOOTER__": build_footer(nav, lang),
    }
    for k, v in replacements.items():
        tpl = tpl.replace(k, v)

    out = os.path.join(SITE_DIR, slug_to_file(page["slug"], lang))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(tpl)
    return out


# ---------------------------------------------------------------------------
# Sitemap / robots
# ---------------------------------------------------------------------------
def build_sitemap(pages):
    entries = []
    for p in pages:
        lang = page_lang(p)
        lastmod = (p.get("date_modified") or "").strip()
        # N'émettre <lastmod> que si la date est ISO valide (sinon GSC « date non valide »).
        lm = f"    <lastmod>{lastmod}</lastmod>\n" if re.match(r"^\d{4}-\d{2}-\d{2}", lastmod) else ""
        entries.append(
            "  <url>\n"
            f"    <loc>{abs_url(p['slug'], lang)}</loc>\n"
            f"{lm}"
            "  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


def build_robots():
    content = (
        "User-agent: *\n"
        "Disallow: /geo.php\n"
        "Allow: /\n"
        f"\nSitemap: {BASE_URL}/sitemap.xml\n"
    )
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(content)


def build_htaccess():
    # Redirections 301 des recaps consolidés (générées par _consolidate_recaps.py)
    recap_rules = ""
    rr = os.path.join(ROOT, "data", "recap_redirects.json")
    if os.path.exists(rr):
        try:
            for src, dst in json.load(open(rr, encoding="utf-8")):
                recap_rules += f"RewriteRule ^{re.escape(src)}/?$ /{dst}/ [L,R=301]\n"
        except Exception:
            recap_rules = ""

    # Redirections 301 du retrait du silo DE (mapping fin DE -> FR, data/de_redirects.json)
    de_rules = ""
    dr = os.path.join(ROOT, "data", "de_redirects.json")
    if os.path.exists(dr):
        try:
            for de_slug, fr_slug in json.load(open(dr, encoding="utf-8")).items():
                target = "/" if fr_slug == "index" else f"/{fr_slug}/"
                de_rules += f"RewriteRule ^de/{re.escape(de_slug)}/?$ {target} [L,R=301]\n"
        except Exception:
            de_rules = ""
    # Filet de sécurité : tout le reste sous /de/ (home, /de/go, oublis) -> home FR.
    de_rules += "RewriteRule ^de(?:/.*)?$ / [L,R=301]\n"

    content = (
        "RewriteEngine On\n"
        "\n"
        "# Normalisation canonique : http -> https ET www -> non-www (301).\n"
        "# Corrige les doublons GSC « Autre page avec balise canonique correct ».\n"
        "RewriteCond %{HTTPS} off [OR]\n"
        "RewriteCond %{HTTP_HOST} ^www\\. [NC]\n"
        "RewriteRule ^ https://esport-lol.com%{REQUEST_URI} [L,R=301]\n"
        "\n"
        "# Redirections permanentes (anciennes URLs)\n"
        "RewriteRule ^paris(/.*)?$ /parier-worlds-lol/ [L,R=301]\n" +
        recap_rules +
        de_rules +
        "\n"
        "# Fichiers racine : slash final -> sans slash (évite les 404 des crawlers)\n"
        "RewriteRule ^([^/]+\\.[A-Za-z0-9]+)/$ /$1 [L,R=301]\n"
        "\n"
        "# Lien affilié BetNinja (go/lol -> trackeur partenaire)\n"
        "RewriteRule ^go/lol$ https://media.betninjapartners.com/redirect.aspx?pid=4008&bid=1497 [L,R=302]\n"
        "\n"
        "# Cache HTTP (assets statiques) — mod_headers\n"
        "<IfModule mod_headers.c>\n"
        "  <FilesMatch \"\\.(css|js)$\">\n"
        "    Header set Cache-Control \"no-cache, must-revalidate\"\n"
        "  </FilesMatch>\n"
        "  <FilesMatch \"\\.(woff2|woff)$\">\n"
        "    Header set Cache-Control \"max-age=31536000, public, immutable\"\n"
        "  </FilesMatch>\n"
        "  <FilesMatch \"\\.(webp|png|jpe?g|svg|ico)$\">\n"
        "    Header set Cache-Control \"max-age=2592000, public\"\n"
        "  </FilesMatch>\n"
        "</IfModule>\n"
    )
    with open(os.path.join(SITE_DIR, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    nav = load_json(NAV_PATH)
    nav_de = load_json(NAV_DE_PATH) if os.path.exists(NAV_DE_PATH) else nav

    # Rebuild propre : on repart d'un site/ vide (évite les fichiers obsolètes).
    if os.path.isdir(SITE_DIR):
        shutil.rmtree(SITE_DIR)
    os.makedirs(SITE_DIR)

    # Copie des assets
    shutil.copytree(ASSETS_DIR, os.path.join(SITE_DIR, "assets"))

    # Favicon à la racine (pour /favicon.ico, demandé par les navigateurs)
    ico = os.path.join(ASSETS_DIR, "img", "favicon.ico")
    if os.path.exists(ico):
        shutil.copy2(ico, os.path.join(SITE_DIR, "favicon.ico"))

    # Données live (rechargées par le front toutes les 60s)
    live = os.path.join(ROOT, "data", "live.json")
    if os.path.exists(live):
        shutil.copy2(live, os.path.join(SITE_DIR, "live.json"))

    # Fichiers PHP (endpoints) copiés à la racine du site
    if os.path.isdir(PHP_DIR):
        for fn in os.listdir(PHP_DIR):
            if fn.endswith(".php"):
                shutil.copy2(os.path.join(PHP_DIR, fn), os.path.join(SITE_DIR, fn))

    # Charger et trier les pages
    files = sorted(os.listdir(CONTENT_DIR)) if os.path.isdir(CONTENT_DIR) else []
    pages = []
    for fn in files:
        if fn.endswith(".json"):
            pages.append(load_json(os.path.join(CONTENT_DIR, fn)))

    order = {"home": 0, "about": 1, "contact": 2, "page": 3, "hub": 4, "comparatif": 5, "article": 5}
    pages.sort(key=lambda p: (order.get(p.get("type"), 9), p.get("slug", "")))

    index = {(page_lang(p), p["slug"]) for p in pages}

    for p in pages:
        lang = page_lang(p)
        nav_for = nav_de if lang == "de" else nav
        out = render(p, nav_for, lang, index)
        print(f"  ✓ [{lang}] {p['slug']} -> {os.path.relpath(out, ROOT)}")

    build_sitemap(pages)
    build_robots()
    build_htaccess()
    print(f"\nGénération terminée : {len(pages)} pages -> {os.path.relpath(SITE_DIR, ROOT)}")
    print("sitemap.xml + robots.txt générés.")


if __name__ == "__main__":
    main()
