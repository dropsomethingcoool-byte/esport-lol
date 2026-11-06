#!/usr/bin/env python3
"""Crée la page money DE « Auf LoL wetten » (équivalent de parier-worlds-lol),
avec bandeau CTA SCORED en tête + mentions légales allemandes."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
PATH = os.path.join(ROOT, "content", "wetten-auf-lol.json")

CTA = (
    '<div class="cta-affiliate"><div class="cta-box">\n'
    '<span class="cta-bonus">E-Sport-Wetten · Live-Quoten</span>\n'
    '<div class="cta-box-title">Auf LoL wetten bei SCORED</div>\n'
    '<p>SCORED bietet <strong>Wetten auf League of Legends</strong> und E-Sport mit Live-Quoten und aktuellen Märkten.</p>\n'
    '<a class="cta-btn" href="/de/wetten-auf-lol/" data-go="L2RlL2dvLw==" '
    'rel="nofollow sponsored noopener" target="_blank">Auf LoL wetten '
    '<span class="cta-arrow">→</span></a>\n'
    '<p class="cta-disclosure">18+ · Glücksspiel kann süchtig machen · Hilfe: BZgA 0800 1372700 (kostenlos) · Affiliate-Link.</p>\n'
    '</div></div>'
)

BODY = CTA + """

<h2>Warum auf LoL wetten?</h2>
<h3>Die Worlds 2026 in Zahlen</h3>
<p>Die Swiss Stage der Worlds 2026 vereint <strong>16 Teams</strong> vom 23. bis 31. Oktober in Allen (Texas).</p>
<p>Das Turnier zählt insgesamt <strong>46 Spiele</strong>, vom Play-in bis zum großen Finale.</p>
<h3>Die verfügbaren Märkte</h3>
<p>Zu jedem LoL-Spiel bietet ein Buchmacher <strong>15 bis 30 Märkte</strong> an: Sieger, Kills, First Blood oder erstes Objekt.</p>
<p>Die Quoten werden vor und während jeder Partie <strong>in Echtzeit</strong> aktualisiert.</p>

<h2>Das Format der Worlds 2026</h2>
<h3>Das Play-in</h3>
<p>Das Play-in umfasste <strong>4 Teams</strong>: MVK Esports, FURIA, Karmine Corp und Cloud9 Kia.</p>
<p><strong>Karmine Corp</strong> gewann das Play-in und zog in die Swiss Stage ein.</p>
<h3>Die Swiss Stage</h3>
<p>Die Swiss Stage stellt <strong>16 Teams</strong> gegenüber. Wer 3 Siege erreicht, qualifiziert sich; nach 3 Niederlagen scheidet man aus.</p>
<p>Qualifikations- und Ausscheidungsspiele laufen im <strong>Best-of-3</strong>, die übrigen im Best-of-1.</p>
<h3>Die K.-o.-Phase</h3>
<p>Die <strong>8 qualifizierten Teams</strong> spielen im K.-o.-System: Viertelfinale, Halbfinale und Finale.</p>
<p>Viertelfinale, Halbfinale und Finale werden im <strong>Best-of-5</strong> ausgetragen.</p>

<h2>Die Wettarten bei LoL</h2>
<h3>Der Sieger des Spiels</h3>
<p>Du wählst das Team, das die Serie gewinnt. Das ist die <strong>einfachste</strong> Wette für den Einstieg.</p>
<p>Beispiel: 10 € auf Gen.G bei einer Quote von <strong>1,50</strong> bringen 15 €, wenn Gen.G gewinnt.</p>
<h3>Die Gesamtzahl der Kills</h3>
<p>Der Buchmacher legt einen Kills-Schwellenwert fest, etwa <strong>25,5</strong>. Du wettest auf darüber oder darunter.</p>
<p>Zwei aggressive Teams erzielen häufig <strong>mehr als 25 Kills</strong> pro Partie.</p>
<h3>Der Turniersieger</h3>
<p>Du bestimmst den künftigen Weltmeister, vor oder während des Turniers. Diese Wette läuft über <strong>mehrere Wochen</strong>.</p>
<p>Die Quote ändert sich nach jedem Spieltag. Früh wetten kann eine <strong>höhere Quote</strong> bieten.</p>
<h3>Das First Blood</h3>
<p>First Blood bezeichnet das Team, das die <strong>erste Eliminierung</strong> des Spiels erzielt.</p>
<p>Dieses Ergebnis fällt oft in den <strong>ersten 5 Minuten</strong> des Spiels.</p>

<h2>Die Quoten verstehen</h2>
<h3>Eine Dezimalquote lesen</h3>
<p>In Europa wird eine Quote im <strong>Dezimalformat</strong> angezeigt. Eine Quote von 2,00 verdoppelt den Einsatz.</p>
<p>Eine niedrige Quote zeigt einen Favoriten. Eine hohe Quote zeigt ein <strong>weniger wahrscheinliches</strong> Ergebnis.</p>
<h3>Quote in Wahrscheinlichkeit umrechnen</h3>
<p>Teile 100 durch die Quote, um die geschätzte Wahrscheinlichkeit zu erhalten. Eine Quote von 2,00 entspricht <strong>50 %</strong>.</p>
<p>Diese Methode hilft, eine Quote zu erkennen, die über deiner <strong>eigenen Einschätzung</strong> des Spiels liegt.</p>
<h3>Feste und Live-Quoten</h3>
<p>Eine feste Quote ist zum Zeitpunkt der Wette fixiert. Eine Live-Quote ändert sich <strong>während des Spiels</strong>.</p>
<p>Live-Wetten erfordern <strong>schnelle Entscheidungen</strong>, da sich die Quote bei jedem genommenen Objekt ändert.</p>

<h2>Das Grundvokabular</h2>
<h3>Einsatz, Quote und Gewinn</h3>
<p>Der Einsatz ist der gesetzte Betrag. Der Gewinn ergibt sich aus <strong>Einsatz mal Quote</strong>.</p>
<p>Ein Einsatz von 10 € bei einer Quote von 1,80 bringt <strong>18 €</strong>, also 8 € Gewinn.</p>
<h3>Die Bankroll</h3>
<p>Die Bankroll ist das gesamte Budget für Wetten, getrennt von deinen <strong>laufenden Ausgaben</strong>.</p>
<p>Eine gängige Regel: Setze nie mehr als <strong>5 % deiner Bankroll</strong> auf eine einzelne Wette.</p>
<h3>Der Cash-out</h3>
<p>Mit Cash-out schließt du eine Wette <strong>vor dem Ende</strong> und sicherst einen Teil des Gewinns.</p>
<p>Diese Option senkt den Verlust, aber auch den <strong>maximalen Gewinn</strong>.</p>

<h2>Richtig auf LoL wetten</h2>
<h3>Die Form der Teams analysieren</h3>
<p>Schau dir die <strong>letzten 5 Ergebnisse</strong> jedes Teams an, bevor du wettest.</p>
<p>Prüfe die <a href="/de/ergebnisse/">Ergebnisse der Worlds</a> und die <a href="/de/tabelle/">Tabelle</a>, um <strong>Teams in Form</strong> zu erkennen.</p>
<h3>Quoten vergleichen</h3>
<p>Dieselbe Wette kann je nach Anbieter eine andere Quote zeigen. <strong>Vergleichen</strong> erhöht den Gewinn.</p>
<p>Ein Unterschied von 0,10 bei einer Quote von 2,00 ändert den Gewinn um <strong>1 €</strong> bei 10 € Einsatz.</p>
<h3>Den Patch verfolgen</h3>
<p>Jedes Spiel-Update verändert die <strong>Stärke der Champions</strong>.</p>
<p>Patch-Änderungen zu verfolgen hilft, die <strong>wahrscheinlichen Aufstellungen</strong> eines Spiels vorherzusehen.</p>

<h2>Die Fehler, die es zu vermeiden gilt</h2>
<h3>Aus Leidenschaft wetten</h3>
<p>Auf sein <strong>Lieblingsteam</strong> zu setzen verzerrt das Urteil. Leidenschaft ersetzt keine Analyse.</p>
<p>Ein beliebtes Team ist nicht immer Favorit: Die Quote spiegelt manchmal die Zahl der Wettenden wider, nicht die <strong>echte Wahrscheinlichkeit</strong>.</p>
<h3>Verluste jagen</h3>
<p>Den Einsatz zu erhöhen, um einen Verlust auszugleichen, ist die <strong>Hauptursache</strong> großer Verluste.</p>
<p>Halte nach einer Niederlage den Einsatz <strong>gleich oder senke ihn</strong>. Wette nicht, um einen Verlust auszugleichen.</p>

<h2>SCORED zum Wetten auf LoL</h2>
<h3>Die Anmeldung</h3>
<p>SCORED deckt <strong>League of Legends</strong> und E-Sport mit eigenen Märkten ab. Die Registrierung läuft über unseren Partnerlink.</p>
<p>Schau dir den <a href="/de/spielplan/">Spielplan der Worlds 2026</a> an, um die <strong>kommenden Partien</strong> zu sehen.</p>
<h3>Live-Wetten</h3>
<p>SCORED bietet <strong>Live-Quoten</strong> zu den LoL-Spielen der Worlds 2026 an.</p>
<p>Die Märkte werden während des Spiels <strong>in Echtzeit</strong> aktualisiert.</p>
<h3>Unser ehrliches Fazit</h3>
<p>Wir empfehlen, SCORED mit <strong>anderen Wettanbietern</strong> zu vergleichen, bevor du dich entscheidest. Quoten und Angebote ändern sich.</p>
<p>Wir erhalten eine <strong>Provision</strong>, wenn du dich über unsere Links anmeldest.</p>

<h2>Verantwortungsvoll wetten</h2>
<h3>Ein Budget festlegen</h3>
<p>Setze nur Geld, das du <strong>verlieren</strong> kannst. Lege ein Monatsbudget fest und halte es ein.</p>
<p>Wette <strong>niemals</strong>, um einen Verlust auszugleichen.</p>
<h3>Anzeichen einer Spielsucht erkennen</h3>
<p>Glücksspiele bergen Risiken: Verschuldung, Isolation, Sucht. Sie sind <strong>ab 18 Jahren</strong> erlaubt.</p>
<p>Hilfe bei Glücksspielsucht: <strong>BZgA unter 0800 1372700</strong> (kostenlos) oder www.bzga.de.</p>

<h2>FAQ — auf LoL wetten</h2>
<h3>Kann man in Deutschland auf LoL wetten?</h3>
<p>Ja, auf <strong>lizenzierten Plattformen</strong>. Prüfe die Lizenz des Anbieters, bevor du dich anmeldest.</p>
<h3>Welcher Anbieter eignet sich für LoL-Wetten?</h3>
<p>Wir verlinken <strong>SCORED</strong> für seine E-Sport-Märkte und Live-Quoten. Vergleiche immer die Quoten.</p>
<h3>Ab welchem Alter darf man wetten?</h3>
<p>Ab <strong>18 Jahren</strong>. Die Anmeldung Minderjähriger ist verboten und wird geprüft.</p>
<h3>Kann man live wetten?</h3>
<p>Ja, <strong>Live-Quoten</strong> ändern sich während des Spiels.</p>
<h3>Wie beginnt man mit LoL-Wetten?</h3>
<p>Erstelle ein Konto, zahle einen kleinen Betrag ein und wette auf einen einfachen Markt wie den <strong>Sieger des Spiels</strong>.</p>
<h3>Welche Risiken gibt es?</h3>
<p>Geld verlieren, sich verschulden oder süchtig werden. Setze dir <strong>Grenzen</strong>.</p>
"""

with open(PATH, "w", encoding="utf-8") as f:
    json.dump({
        "slug": "wetten-auf-lol",
        "type": "page",
        "lang": "de",
        "title": "Auf LoL wetten: der komplette Guide 2026",
        "meta_title": "Auf LoL wetten 2026: Guide, Quoten & Tipps | esport-lol",
        "meta_description": "Wie man 2026 auf LoL wettet: Wettarten, Quoten lesen, das Format der Worlds und SCORED als Wettanbieter. Einfach erklärt.",
        "h1": "Auf LoL wetten",
        "intro": "<p class=\"lead\">Wie kann man 2026 <strong>auf LoL wetten</strong>? Dieser Guide erklärt die Wettarten, das Lesen der Quoten und das Format der Worlds 2026.</p>",
        "body": BODY,
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds LoL 2026"},
            {"slug": "teams", "anchor": "Alle Teams der Worlds 2026"},
            {"slug": "tabelle", "anchor": "Tabelle der Worlds LoL 2026"},
            {"slug": "blog", "anchor": "Blog Worlds LoL"}
        ],
        "_keyword": "auf lol wetten",
        "date_modified": "2026-10-31",
        "date_published": "2026-10-31"
    }, f, ensure_ascii=False, indent=2)

print("OK — page money DE écrite")
d = json.load(open(PATH, encoding="utf-8"))
print("h1:", d["h1"])
