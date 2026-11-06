#!/usr/bin/env python3
"""Génère le pilier allemand : content/worlds-2026-spielplan.json (lang=de)."""
import json, os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"

intro = (
    '<p class="lead">Die <strong>League of Legends Worlds 2026</strong> laufen. '
    'Hier findest du <strong>Spielplan</strong>, <strong>Ergebnisse</strong>, Teams '
    'und Favoriten der Weltmeisterschaft – übersichtlich aufbereitet und täglich aktualisiert.</p>'
)

body = '''<h2>Worlds 2026: Format, Termine und Austragungsort</h2>

<h3>Das Format: Swiss Stage und K.o.-Runde</h3>
<p>Die <strong>League of Legends Worlds 2026</strong> beginnen mit dem Swiss Stage, in dem 16 Teams um den Einzug in die K.o.-Phase kämpfen. Drei Siege bedeuten die Qualifikation, drei Niederlagen das frühe Aus.</p>
<p>Danach folgen <strong>Viertelfinale, Halbfinale und Finale</strong>, die vollständig im Best-of-Five-Modus ausgetragen werden. Wer zuerst drei Maps gewinnt, zieht in die nächste Runde ein.</p>

<h3>Termine und Austragungsort</h3>
<p>Das Turnier läuft vom <strong>15. Oktober bis zum 5. November 2026</strong>. Das große Finale steigt im Allen Event Center im US-Bundesstaat Texas.</p>
<p>Die <strong>aktuellen Anstoßzeiten</strong> in deutscher Zeit findest du jederzeit im <a href="/de/spielplan/">Spielplan</a>.</p>

<h2>Der Spielplan der Worlds 2026 im Überblick</h2>

<h3>Swiss Stage – die ersten Runden</h3>
<p>Im Swiss Stage treffen die <strong>16 besten Teams der Welt</strong> aufeinander. Die Paarungen der ersten Runde wurden bereits festgelegt und offiziell ausgelost.</p>
<p>Alle Begegnungen, Sieger und Spielstände findest du <strong>gebündelt</strong> in unserem <a href="/de/ergebnisse/">Ergebnisbereich</a>.</p>

<h3>K.o.-Phase: Viertelfinale bis Finale</h3>
<p>Die acht besten Teams ziehen in das <strong>Viertelfinale</strong> ein. Ab dieser Runde gilt ausschließlich der Best-of-Five-Modus.</p>
<p>Der neue <strong>Weltmeister</strong> wird am 5. November im Finale gekrönt – vor ausverkauftem Haus und einem Millionenpublikum.</p>

<h2>Teams und Favoriten der Worlds 2026</h2>

<h3>Favoriten aus Südkorea und China</h3>
<p>Aus der koreanischen LCK zählen <strong>T1 und Gen.G</strong> zu den größten Titelanwärtern. T1 jagt bereits den fünften Weltmeistertitel.</p>
<p>Aus der chinesischen LPL gelten <strong>Bilibili Gaming und Top Esports</strong> als die stärksten Herausforderer. Beide Teams spielten in den Vorjahren um den Titel mit.</p>

<h3>Europäische Teams im Fokus</h3>
<p>Mit <strong>G2 Esports und Karmine Corp</strong> sind zwei europäische Teams prominent vertreten. G2 zählt seit Jahren zur absoluten Weltspitze.</p>
<p>Einen <strong>vollständigen Überblick</strong> über alle Teilnehmer liefert unsere <a href="/de/teams/">Teamübersicht</a>.</p>

<h2>Ergebnisse und Tabellen: immer aktuell</h2>

<h3>Alle Ergebnisse des Swiss Stage</h3>
<p>Nach jedem Spieltag aktualisieren wir die <strong>Ergebnisse</strong> automatisch. So verpasst du kein einziges Match und keinen Überraschungssieg.</p>
<p>Die <a href="/de/ergebnisse/">aktuelle Ergebnisliste</a> zeigt <strong>Sieger, Endstände und den Verlauf</strong> jeder Serie im Detail.</p>

<h3>Tabelle und Qualifikationsstand</h3>
<p>Die <strong>Tabelle</strong> zeigt auf einen Blick, welche Teams bereits für die K.o.-Phase qualifiziert sind und wer noch zittern muss.</p>
<p>Den <strong>aktuellen Stand</strong> kannst du jederzeit in unserer <a href="/de/tabelle/">Tabelle</a> nachlesen.</p>

<h2>Worlds 2026 live verfolgen</h2>

<h3>Livestreams und Co-Streams</h3>
<p>Alle Spiele laufen <strong>live</strong> auf den offiziellen Kanälen von Riot Games. Beliebte deutsche Co-Streamer übertragen die Partien zudem mit eigenem Kommentar.</p>
<p>Der <strong>offizielle Stream</strong> ist kostenlos verfügbar und deckt sämtliche Begegnungen des Turniers ab.</p>

<h3>Spielzeiten für Deutschland</h3>
<p>Für Zuschauer in Deutschland starten die Spiele meist am <strong>Nachmittag oder frühen Abend</strong>. Ein Countdown zum nächsten Match steht auf der Startseite bereit.</p>
<p>In der heißen K.o.-Phase verschieben sich manche Partien in die <strong>Nachtstunden</strong> – der Spielplan zeigt die genaue Zeit.</p>

<h2>Warum diese Worlds besonders sind</h2>

<h3>Ein neues Kapitel für T1</h3>
<p>T1 will als erstes Team der Geschichte einen <strong>fünften Titel</strong> gewinnen. Die Erwartungen an den Rekordmeister aus Südkorea sind enorm.</p>
<p>Mit <strong>Faker</strong> steht zudem der erfolgreichste Spieler aller Zeiten erneut auf der großen Bühne.</p>

<h3>Europas Hoffnung auf die Krone</h3>
<p>Nach Jahren der asiatischen Dominanz hoffen die europäischen Fans auf einen <strong>Heimsieg</strong> – und das Teilnehmerfeld ist offen wie selten.</p>
<p>Ein europäischer Titel wäre das erste große <strong>Ausrufezeichen</strong> der Region seit Jahren.</p>

<h2>Geschichte und Rekorde der Worlds</h2>

<h3>Die erfolgreichsten Teams der Geschichte</h3>
<p>T1 führt mit <strong>vier Titeln</strong> die ewige Bestenliste an. Dahinter folgen mehrere koreanische und chinesische Organisationen mit jeweils einem Weltmeistertitel.</p>
<p>In den letzten Jahren wechselten sich <strong>LCK und LPL</strong> an der Spitze ab – Europa wartet seit Jahren auf den großen Wurf.</p>

<h3>Rekorde, die 2026 fallen könnten</h3>
<p>Ein fünfter Titel für T1 wäre ein <strong>historischer Meilenstein</strong>, der für lange Zeit unerreicht bleiben dürfte.</p>
<p>Auch die Zuschauerzahlen brechen jedes Jahr <strong>neue Rekorde</strong> – die Worlds sind das meistgesehene Esport-Event der Welt.</p>

<h2>So verfolgst du die K.o.-Phase richtig</h2>

<h3>Bo5-Serien mit Spannung bis zum Schluss</h3>
<p>Ab dem Viertelfinale wird im <strong>Best-of-Five</strong> gespielt. Die Serien gehen oft über die volle Distanz und bieten maximales Drama.</p>
<p>Ein 0:2-Rückstand ist dabei <strong>kein K.o.</strong> – mehrere Teams drehten solche Serien bereits zum 3:2.</p>

<h3>Die wichtigsten Duelle im Blick behalten</h3>
<p>Klassiker wie <strong>T1 gegen Gen.G</strong> oder europäische Derbys solltest du nicht verpassen. Die genauen Ansetzungen zeigt der Spielplan.</p>
<p>Für den <strong>schnellen Überblick</strong> lohnt sich ein täglicher Blick in die Ergebnisliste.</p>

<h3>Außenseiter mit Chancen</h3>
<p>Neben den Favoriten haben auch <strong>Hanwha Life Esports und Invictus Gaming</strong> das Zeug für eine Überraschung. Gerade im Swiss Stage ist alles möglich.</p>
<p>Der <strong>Bo1-Modus</strong> der ersten Runden begünstigt Außenseiter: Eine einzige starke Map kann bereits reichen.</p>

<h3>Wichtige Hinweise für Zuschauer</h3>
<p>Der <strong>offizielle Stream</strong> ist kostenlos und werbefinanziert. Für deutschen Kommentar lohnen sich die etablierten Co-Streams.</p>
<p>Die Übertragung beginnt in der Regel <strong>30 Minuten vor dem ersten Match</strong> des Tages.</p>

<h2>Die Meta der Worlds 2026</h2>

<h3>Welche Champions dominieren</h3>
<p>Die <strong>aktuelle Meta</strong> dreht sich um wenige starke Picks. Im Swiss Stage kristallisieren sich die wichtigsten Champions klar heraus.</p>
<p>Teams, die sich schnell an die <strong>neue Patch-Version</strong> anpassen, verschaffen sich einen echten Vorteil.</p>

<h3>Warum die Meta die Spiele entscheidet</h3>
<p>Ein guter <strong>Draft</strong> kann bereits vor dem ersten Kampf über Sieg oder Niederlage entscheiden. Deshalb beobachten Analysten die Picks genau.</p>
<p>Die <strong>Flexibilität</strong> der Spieler wird in diesem Jahr wichtiger denn je.</p>'''

faq = [
    {
        "question": "Wann finden die League of Legends Worlds 2026 statt?",
        "answer": "Die Worlds 2026 laufen vom 15. Oktober bis zum 5. November 2026. Das Finale steigt im Allen Event Center in Texas."
    },
    {
        "question": "Welches Format haben die Worlds 2026?",
        "answer": "16 Teams spielen zunächst im Swiss Stage. Wer drei Siege erreicht, qualifiziert sich für die K.o.-Phase; drei Niederlagen bedeuten das Aus."
    },
    {
        "question": "Welche Teams sind die Favoriten?",
        "answer": "T1 und Gen.G aus Südkorea sowie Bilibili Gaming und Top Esports aus China gelten als die größten Titelanwärter."
    },
    {
        "question": "Wo kann ich die Worlds live schauen?",
        "answer": "Die Spiele laufen kostenlos auf den offiziellen Kanälen von Riot Games sowie bei deutschen Co-Streamern."
    },
]

page = {
    "slug": "worlds-2026-spielplan",
    "lang": "de",
    "type": "article",
    "silo": "",
    "title": "Worlds 2026: Spielplan, Teams und Ergebnisse",
    "_keyword": "worlds 2026",
    "meta_title": "LoL Worlds 2026: Spielplan, Ergebnisse & Teams",
    "meta_description": "League of Legends Worlds 2026: Spielplan, Ergebnisse, Teams und Favoriten. Alles zum Swiss Stage, zur K.o.-Phase und zum Finale im Überblick.",
    "h1": "League of Legends Worlds 2026 – Spielplan, Teams und Ergebnisse",
    "intro": intro,
    "body": body,
    "related": [
        {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
        {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
        {"slug": "tabelle", "anchor": "Tabelle der Worlds"}
    ],
    "date_modified": "2026-10-28",
    "date_published": "2026-10-28",
    "faq": faq,
}

out = os.path.join(ROOT, "content", "worlds-2026-spielplan.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

# Comptage indicatif des mots du body
import re
txt = re.sub(r"<[^>]+>", " ", body)
print("OK ->", out)
print("Mots body :", len(txt.split()))
print("Mots intro :", len(re.sub(r"<[^>]+>", " ", intro).split()))
