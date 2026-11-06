#!/usr/bin/env python3
"""Génère les 4 pages hub allemandes (lang=de) : spielplan, ergebnisse, tabelle, teams.
Sans CTA (monétisation DE en attente). Conteneurs live partagés avec le FR."""
import json, os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
OUT = os.path.join(ROOT, "content")

pages = [
    {
        "slug": "spielplan",
        "lang": "de",
        "type": "hub",
        "silo": "spielplan",
        "title": "Spielplan — Worlds League of Legends",
        "meta_title": "LoL Worlds 2026 Spielplan & Kalender | esport-lol",
        "meta_description": "Der komplette Spielplan der League of Legends Worlds 2026: Play-in, Swiss Stage und K.o.-Phase mit Terminen und Uhrzeiten.",
        "h1": "Spielplan der Worlds LoL 2026",
        "intro": '<p class="lead">Der <strong>Spielplan der Worlds 2026</strong>: Play-in, Swiss Stage und K.o.-Phase, mit Uhrzeiten in deutscher Zeit.</p>',
        "body": '<p>Der <strong>Play-in</strong> ist beendet. Die 16 qualifizierten Teams kämpfen nun im <strong>Swiss Stage</strong> um den Einzug in die K.o.-Phase.</p><p>Alle Ansetzungen und Uhrzeiten in deutscher Zeit findest du <strong>live</strong> in der Übersicht unten.</p><h2>Swiss Stage – 23. bis 31. Oktober 2026</h2><p>Der <strong>Swiss Stage</strong> läuft vom 23. bis 31. Oktober in Allen (Texas). Wer drei Siege holt, zieht in die K.o.-Phase ein.</p><div id="live-matches" class="match-list"></div><h2>K.o.-Phase – ab 3. November 2026</h2><p>Die <strong>Viertelfinals</strong> beginnen am 3. November. Acht Teams kämpfen im Best-of-Five um den Titel.</p><p><a class="pill" href="/de/ergebnisse/">Ergebnisse ansehen <span class="arrow">→</span></a><a class="pill" href="/de/tabelle/">Tabelle ansehen <span class="arrow">→</span></a></p>',
        "related": [
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
            {"slug": "tabelle", "anchor": "Tabelle der Worlds"},
            {"slug": "teams", "anchor": "Teams der Worlds"}
        ],
        "date_modified": "2026-10-28",
        "date_published": "2026-10-28",
    },
    {
        "slug": "ergebnisse",
        "lang": "de",
        "type": "page",
        "silo": "spielplan",
        "title": "Ergebnisse — Worlds League of Legends",
        "meta_title": "Worlds LoL 2026 Ergebnisse live | esport-lol",
        "meta_description": "Alle Ergebnisse und Scores der League of Legends Worlds 2026 live, aktualisiert nach jedem Match. Swiss Stage und K.o.-Phase.",
        "h1": "Ergebnisse der Worlds LoL 2026 live",
        "intro": '<p class="lead">Die <strong>Ergebnisse und Scores der Worlds 2026</strong> live, aktualisiert direkt nach jedem Match.</p>',
        "body": '<p>Der Play-in ist beendet. Die Ergebnisse des <strong>Swiss Stage</strong> erscheinen hier live nach jedem Match.</p><div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div><div id="live-results" class="match-list"></div><p><a class="pill" href="/de/spielplan/">Spielplan ansehen <span class="arrow">→</span></a><a class="pill" href="/de/tabelle/">Tabelle ansehen <span class="arrow">→</span></a></p>',
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "tabelle", "anchor": "Tabelle der Worlds"},
            {"slug": "worlds-2026-spielplan", "anchor": "Worlds 2026 im Überblick"}
        ],
        "date_modified": "2026-10-28",
        "date_published": "2026-10-28",
    },
    {
        "slug": "tabelle",
        "lang": "de",
        "type": "page",
        "silo": "spielplan",
        "title": "Tabelle — Worlds League of Legends",
        "meta_title": "Worlds LoL 2026 Tabelle live | esport-lol",
        "meta_description": "Die Tabelle der League of Legends Worlds 2026 live: Siege, Niederlagen und Ausscheiden, aktualisiert nach jedem Match.",
        "h1": "Tabelle der Worlds LoL 2026",
        "intro": '<p class="lead">Die <strong>Tabelle der Worlds 2026</strong> live: Siege, Niederlagen und Ausscheiden im Überblick.</p>',
        "body": '<p>Der <strong>Swiss Stage</strong> läuft: Die Tabelle füllt sich nach jedem Match mit Siegen, Niederlagen und Ausscheiden.</p><div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div><div id="live-standings" class="standings"></div><p>Die Tabelle wird <strong>in Echtzeit</strong> nach jedem Match aktualisiert.</p><p><a class="pill" href="/de/spielplan/">Spielplan ansehen <span class="arrow">→</span></a><a class="pill" href="/de/ergebnisse/">Ergebnisse ansehen <span class="arrow">→</span></a></p>',
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
            {"slug": "worlds-2026-spielplan", "anchor": "Worlds 2026 im Überblick"}
        ],
        "date_modified": "2026-10-28",
        "date_published": "2026-10-28",
    },
    {
        "slug": "teams",
        "lang": "de",
        "type": "hub",
        "silo": "teams",
        "title": "Teams — Worlds League of Legends",
        "meta_title": "Teams der Worlds LoL 2026 | esport-lol",
        "meta_description": "Alle Teams der League of Legends Worlds 2026: Favoriten, Außenseiter und die wichtigsten Spieler im Überblick.",
        "h1": "Teams der Worlds LoL 2026",
        "intro": '<p class="lead">Die <strong>Teams der Worlds 2026</strong>: Favoriten, Außenseiter und die wichtigsten Spieler im Überblick.</p>',
        "body": '<p>An den Worlds 2026 nehmen die <strong>16 besten Teams der Welt</strong> teil. Hier die wichtigsten Anwärter auf den Titel.</p><h2>Favoriten</h2><ul><li><strong>T1</strong> (LCK) – der Rekordmeister</li><li><strong>Gen.G</strong> (LCK) – der amtierende Champion</li><li><strong>Bilibili Gaming</strong> (LPL) – Finalist der letzten Jahre</li><li><strong>Top Esports</strong> (LPL) – das Star-Ensemble</li></ul><h2>Europäische Hoffnungen</h2><ul><li><strong>G2 Esports</strong> (LEC) – Europas Aushängeschild</li><li><strong>Karmine Corp</strong> (LEC) – der Publikumsliebling</li></ul><p>Mehr zu den einzelnen Teams findest du in der <a href="/equipes/">Teamübersicht</a>.</p><p><a class="pill" href="/de/spielplan/">Spielplan ansehen <span class="arrow">→</span></a><a class="pill" href="/de/ergebnisse/">Ergebnisse ansehen <span class="arrow">→</span></a></p>',
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
            {"slug": "worlds-2026-spielplan", "anchor": "Worlds 2026 im Überblick"}
        ],
        "date_modified": "2026-10-28",
        "date_published": "2026-10-28",
    },
]

for p in pages:
    out = os.path.join(OUT, p["slug"] + ".json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)
    print("OK ->", os.path.relpath(out, ROOT))
print("Total :", len(pages), "pages allemandes hub")
