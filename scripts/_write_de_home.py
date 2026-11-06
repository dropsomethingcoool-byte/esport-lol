#!/usr/bin/env python3
"""Écrit content/index-de.json (homepage DE à /de/) via json.dump (échappement sûr)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "index-de.json")

body = (
    '<section class="hero">'
    '<span class="hero-eyebrow"><span class="dot"></span>Worlds 2026 · Swiss Stage</span>'
    '<h1 class="hero-title">Verfolge die <span class="grad">Worlds</span><br>League of Legends</h1>'
    '<p class="hero-sub">Spielplan, Live-Ergebnisse, Tabelle und Ausscheiden — die komplette '
    '<strong>Begleitung der Worlds</strong>, an einem Ort.</p>'
    '<div class="hero-cta"><a class="btn btn-gold" href="/de/spielplan/">Spielplan ansehen</a>'
    '<a class="btn btn-ghost" href="/de/teams/">Teams ansehen</a></div>'
    '<div class="hero-streams">'
    '<figure class="stream"><div class="stream-head"><span class="stream-name">NoWay</span>'
    '<span class="stream-tag">Deutsch</span></div>'
    '<div class="stream-frame"><iframe src="https://player.twitch.tv/?channel=noway4u_sir&amp;parent=esport-lol.com&amp;parent=www.esport-lol.com&amp;muted=true" title="Stream NoWay" allowfullscreen loading="lazy"></iframe></div>'
    '<figcaption>Deutscher Co-Stream</figcaption></figure>'
    '<figure class="stream"><div class="stream-head"><span class="stream-name">Riot Games</span>'
    '<span class="stream-tag">Offiziell · EN</span></div>'
    '<div class="stream-frame"><iframe src="https://player.twitch.tv/?channel=riotgames&amp;parent=esport-lol.com&amp;parent=www.esport-lol.com&amp;muted=true" title="Stream Riot Games" allowfullscreen loading="lazy"></iframe></div>'
    '<figcaption>Offizielle Übertragung auf Englisch</figcaption></figure>'
    '</div>'
    '<div class="hero-stats">'
    '<div class="stat"><span class="stat-value">23. Okt.</span><span class="stat-label">Start des Swiss Stage</span></div>'
    '<div class="stat"><span class="stat-value">33</span><span class="stat-label">Spiele im Swiss Stage</span></div>'
    '<div class="stat"><span class="stat-value live">Live</span><span class="stat-label">Ergebnisse aktuell</span></div>'
    '</div></section>'
    '<section class="home-section reveal"><h2 class="section-title">Die Spiele im Überblick</h2>'
    '<div id="live-countdown" class="live-countdown"></div><div id="live-matches" class="match-list"></div></section>'
    '<section class="home-section reveal"><h2 class="section-title">Letzte Ergebnisse</h2>'
    '<div id="live-results" class="match-list"></div>'
    '<p><a class="pill" href="/de/ergebnisse/">Alle Ergebnisse ansehen <span class="arrow">→</span></a></p></section>'
    '<section class="home-section reveal"><h2 class="section-title">Tabelle</h2>'
    '<div id="live-standings" class="standings"></div>'
    '<p><a class="pill" href="/de/tabelle/">Die komplette Tabelle ansehen <span class="arrow">→</span></a></p></section>'
    '<section class="home-section reveal"><h2 class="section-title">Entdecken</h2><div class="explore-grid">'
    '<a class="explore-tile" href="/de/spielplan/"><span class="tile-tag">SP</span><span class="tile-title">Spielplan</span><span class="tile-desc">Alle Spiele der Worlds, deutsche Zeit.</span></a>'
    '<a class="explore-tile" href="/de/ergebnisse/"><span class="tile-tag">ER</span><span class="tile-title">Ergebnisse</span><span class="tile-desc">Scores direkt nach jedem Spiel.</span></a>'
    '<a class="explore-tile" href="/de/tabelle/"><span class="tile-tag">TA</span><span class="tile-title">Tabelle</span><span class="tile-desc">Siege, Niederlagen und Ausscheiden.</span></a>'
    '<a class="explore-tile" href="/de/teams/"><span class="tile-tag">TE</span><span class="tile-title">Teams</span><span class="tile-desc">Alle 19 Teams der Worlds 2026.</span></a>'
    '<a class="explore-tile" href="/de/spieler/"><span class="tile-tag">SP</span><span class="tile-title">Spieler</span><span class="tile-desc">Faker, Chovy und die Stars.</span></a>'
    '</div></section>'
)

page = {
    "slug": "index",
    "lang": "de",
    "type": "home",
    "title": "esport-lol.com — Worlds League of Legends Live",
    "meta_title": "LoL Worlds 2026: Spielplan, Ergebnisse & Tabelle | esport-lol",
    "meta_description": "Verfolge die League of Legends Worlds 2026 live: Spielplan, Ergebnisse, Tabelle und Teams. Die komplette Begleitung der Weltmeisterschaft.",
    "h1": "Verfolge die Worlds LoL 2026",
    "body": body,
    "date_modified": "2026-10-29",
    "date_published": "2026-10-28",
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print(f"✓ {os.path.relpath(OUT, ROOT)} écrit")
