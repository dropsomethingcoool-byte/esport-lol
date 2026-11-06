#!/usr/bin/env python3
"""Écrit les 3 pages DE légales/statiques : datenschutz, kontakt, ueber-uns."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")


def save(page):
    with open(os.path.join(CONTENT, page["slug"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    print(f"✓ {page['slug']}.json")


ueber_uns = {
    "slug": "ueber-uns", "lang": "de", "type": "about",
    "title": "Über esport-lol.com",
    "meta_title": "Über uns | esport-lol",
    "meta_description": "Was esport-lol.com ist: der Live-Begleiter zu den League of Legends Worlds mit Spielplan, Ergebnissen, Tabelle, Teams und Spielern.",
    "h1": "Über esport-lol",
    "intro": '<p class="lead">esport-lol.com ist der <strong>Live-Begleiter</strong> zu den League of Legends Worlds: Spielplan, Ergebnisse, Tabelle, Teams und Spieler — auf Deutsch und Französisch.</p>',
    "body": (
        "<p>Unsere Mission: jedem Zuschauer zu ermöglichen, die <strong>Worlds</strong> in Echtzeit zu verfolgen — "
        "Spielplan, Live-Ergebnisse, Tabelle und Ausscheiden, an einem Ort.</p>"
        "<h2>Was wir bieten</h2>"
        "<p>Einen <strong>Spielplan</strong> der Worlds, Live-<strong>Ergebnisse</strong> nach jedem Spiel, eine "
        "<strong>Tabelle</strong> mit Siegen und Niederlagen sowie <strong>Team-</strong> und <strong>Spielerporträts</strong>.</p>"
        "<p>Dazu <strong>Spielberichte</strong> (Zusammenfassungen) der wichtigsten Partien, direkt nach Spielende.</p>"
        "<h2>Unabhängig und transparent</h2>"
        "<p>Die Inhalte werden redaktionell erstellt und sind <strong>unabhängig</strong>. Wo Partnerprogramme genutzt werden, "
        "ist dies klar gekennzeichnet (Affiliate-Disclaimer).</p>"
    ),
    "date_modified": "2026-10-29", "date_published": "2026-10-29",
}

kontakt = {
    "slug": "kontakt", "lang": "de", "type": "contact",
    "title": "Kontakt",
    "meta_title": "Kontakt | esport-lol",
    "meta_description": "Kontaktieren Sie das Team von esport-lol.com — Fragen, Anregungen oder Partnerschaften zu den League of Legends Worlds.",
    "h1": "Kontakt",
    "intro": '<p class="lead">Fragen, Anregungen oder Partnerschaftsanfragen zu esport-lol.com? Schreiben Sie uns.</p>',
    "body": (
        "<p>Nutzen Sie das <strong>Formular</strong> oder die auf dieser Seite angegebene <strong>E-Mail-Adresse</strong>. "
        "Wir melden uns in der Regel innerhalb weniger Werktage.</p>"
        "<p>Für redaktionelle Anfragen oder Korrekturen zu den <strong>Worlds</strong>-Daten (Spielplan, Ergebnisse) "
        "geben Sie bitte die betroffene Seite an.</p>"
    ),
    "date_modified": "2026-10-29", "date_published": "2026-10-29",
}

datenschutz = {
    "slug": "datenschutz", "lang": "de", "type": "page",
    "title": "Datenschutzerklärung",
    "meta_title": "Datenschutzerklärung | esport-lol",
    "meta_description": "Datenschutzerklärung von esport-lol.com: welche Daten verarbeitet werden, Cookies, eingebettete Inhalte und Ihre Rechte nach DSGVO.",
    "h1": "Datenschutzerklärung",
    "intro": '<p class="lead">Hier erfahren Sie, welche Daten esport-lol.com verarbeitet und welche Rechte Sie nach der <strong>DSGVO</strong> haben.</p>',
    "body": (
        "<h2>Grundsatz</h2>"
        "<p>esport-lol.com ist eine <strong>statische Website</strong>. Wir erheben <strong>keine personenbezogenen Daten</strong> "
        "über Besucher (kein Tracking, keine Analyse-Tools, keine Anmeldung).</p>"
        "<h2>Eingebettete Inhalte (Twitch)</h2>"
        "<p>Auf einigen Seiten sind <strong>Twitch-Streams</strong> eingebettet. Beim Abspielen setzt Twitch eigene "
        "<strong>Cookies</strong> und verarbeitet Daten gemäß der Datenschutzerklärung von Twitch (Amazon). "
        "Die Einbettung erfolgt erst nach einem Klick (Click-to-Load).</p>"
        "<h2>Affiliate-Links</h2>"
        "<p>Wo Partnerangebote verlinkt sind, ist dies gekennzeichnet. Über einen Klick auf einen "
        "<strong>Affiliate-Link</strong> können Cookies des jeweiligen Anbieters gesetzt werden.</p>"
        "<h2>Ihre Rechte</h2>"
        "<p>Sie haben das Recht auf <strong>Auskunft</strong>, Berichtigung, Löschung und Einschränkung der Verarbeitung "
        "sowie auf <strong>Datenübertragbarkeit</strong>. Kontaktieren Sie uns hierzu über die Kontaktseite.</p>"
    ),
    "date_modified": "2026-10-29", "date_published": "2026-10-29",
}


for p in (ueber_uns, kontakt, datenschutz):
    save(p)
print("✓ 3 pages DE légales écrites")
