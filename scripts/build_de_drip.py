#!/usr/bin/env python3
"""Construit le silo Teams/Spieler DE complet : 19 équipes + 5 joueurs enrichis (~800 mots).

Écrit directement content/<slug>.json (écrase), reconstruit les hubs teams/spieler,
met à jour nav_de.json. Déterministe, stdlib. Puis : generate.py + deploy.py.
"""
import json
import os

ROOT = os.environ.get("ESPORT_LOL_WORKDIR", "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir")
CONTENT = os.path.join(ROOT, "content")
NAV_DE = os.path.join(ROOT, "data", "nav_de.json")

REGION_ORDER = ["Südkorea · LCK", "China · LPL", "EMEA · LEC",
                "Nordamerika · LCS", "APAC · LCP", "Brasilien · CBLOL"]
REGION_LABELS = {
    "Südkorea · LCK": "Südkorea (LCK)",
    "China · LPL": "China (LPL)",
    "EMEA · LEC": "EMEA (LEC)",
    "Nordamerika · LCS": "Nordamerika (LCS)",
    "APAC · LCP": "APAC (LCP)",
    "Brasilien · CBLOL": "Brasilien (CBLOL)",
}

# ---------------------------------------------------------------------------
# 19 équipes (code, nom, région, seed, logo, histoire, attentes)
# ---------------------------------------------------------------------------
TEAMS = [
    ("GEN", "Gen.G", "Südkorea · LCK", "#1 LCK",
     "https://static.lolesports.com/teams/1773829250929_GENGLOGO_GOLD.png",
     "Gen.G entstand 2018 aus dem Team KSV und wurde von der Investmentgesellschaft Gen.G Esports übernommen. Mit mehreren LCK-Titeln und dem MSI-Sieg 2024 zählt das Team zur absoluten Weltspitze. Gen.G ist bekannt für seine konsequente Nachwuchsförderung und eine der stärksten Infrastrukturen der LCK. Das Starensemble um Kiin, Canyon, Chovy und Ruler dominiert die Liga seit Jahren und gilt als das Maß aller Dinge in Korea.",
     "Als Nummer eins Koreas reist Gen.G mit dem Status des Top-Favoriten zu den Worlds 2026. Das Ziel ist klar: der Weltmeistertitel, nichts weniger. Ein frühes Ausscheiden wäre für das ambitionierte Team eine klare Enttäuschung."),
    ("HLE", "Hanwha Life Esports", "Südkorea · LCK", "#2 LCK · MSI-Sieger 2026",
     "https://static.lolesports.com/teams/1631819564399_hle-2021-worlds.png",
     "Hanwha Life Esports wird vom südkoreanischen Versicherungskonzern Hanwha Life Insurance getragen und zählt zu den finanzstärksten Teams der LCK. Über mehrere Saisons baute die Organisation einen Kader auf, der 2026 mit dem MSI-Titel den größten Erfolg der Vereinsgeschichte feierte. Der Kader um Zeus, Kanavi, Zeka und Gumayusi gehört zu den talentiertesten der Welt. Hanwha Life kombiniert individuelle Klasse mit einer professionellen Struktur.",
     "Als MSI-Sieger zählt Hanwha Life zu den größten Titelanwärtern der Worlds 2026. Die Erwartungen sind hoch, und der Abstand zur Spitze ist gering. Ein Finaleinzug wäre die logische Fortsetzung einer starken Saison."),
    ("T1", "T1", "Südkorea · LCK", "#3 LCK",
     "https://static.lolesports.com/teams/1726801573959_539px-T1_2019_full_allmode.png",
     "T1, früher unter dem Namen SK Telecom T1 bekannt, ist die erfolgreichste Organisation der League-of-Legends-Geschichte. Mit Faker als Kapitän gewann das Team fünf Weltmeistertitel, mehr als jede andere Organisation. T1 ist seit über einem Jahrzehnt Stammgast in den internationalen K.o.-Phasen. Trotz wechselhafter regulärer Saisons bleibt T1 auf den großen Bühnen stets gefährlich.",
     "Als dritter koreanischer Seed geht T1 ohne den Druck des Top-Favoriten in die Worlds 2026. Die Erfahrung und das Erbe des Rekordmeisters machen das Team an jedem Tag zu einem Gegner für den Titel. Niemand schreibt T1 ab."),
    ("DK", "Dplus Kia", "Südkorea · LCK", "#4 LCK",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/5/55/Dplus_Kialogo_std.png",
     "Dplus Kia ist der Nachfolger von DAMWON Gaming, das 2020 den Weltmeistertitel gewann. Nach dem Rebranding und dem Einstieg des Automobilherstellers Kia blieb das Team eine feste Größe der LCK. Um Superstar ShowMaker herum strebt die Organisation nach einigen wechselhaften Saisons zurück an die Spitze. Dplus Kia hat eine hohe Obergrenze, aber auch unbeständige Phasen.",
     "Als vierter koreanischer Seed hat Dplus Kia eine hohe Obergrenze, aber auch Schwankungen. Ob es den Swiss Stage übersteht, hängt von seiner Konstanz ab. Ein tiefer Run ist möglich, wenn das Team sein Niveau abruft."),
    ("AL", "Anyone's Legend", "China · LPL", "#1 LPL",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/4/44/Anyone%27s_Legendlogo_std.png",
     "Anyone's Legend ist eines der aufstrebenden Teams der chinesischen LPL. Mit dem Titelgewinn 2026 etablierte sich das Team endgültig an der Spitze Chinas. Der Kader vereint junge Talente und erfahrene Spieler zu einer schlagkräftigen Einheit. Anyone's Legend steht für den neuen, aggressiven Stil der LPL.",
     "Als chinesischer Meister wird Anyone's Legend an der Spitze erwartet. Das Team ist die größte chinesische Bedrohung für die koreanischen Favoriten. Ein Halbfinale wäre ein Erfolg, der Titel das große Ziel."),
    ("BLG", "Bilibili Gaming", "China · LPL", "#2 LPL",
     "https://static.lolesports.com/teams/1682322954525_Bilibili_Gaming_logo_20211.png",
     "Bilibili Gaming gehört seit Jahren zu den Spitzenteams der LPL. Mit Bin, Knight und Viper stand das Team mehrfach dicht vor dem Weltmeistertitel. Die Organisation wird von der chinesischen Videoplattform Bilibili getragen. Die Erfahrung auf den großen Bühnen macht BLG zu einem der gefährlichsten Teams der Welt.",
     "Als zweiter chinesischer Seed ist Bilibili Gaming ein ernsthafter Titelkandidat. Die Erfahrung aus den K.o.-Phasen macht das Team besonders gefährlich. Nach mehreren knappen Anläufen ist der Titel das erklärte Ziel."),
    ("TES", "Top Esports", "China · LPL", "#3 LPL",
     "https://static.lolesports.com/teams/1592592064571_TopEsportsTES-01-FullonDark.png",
     "Top Esports ist ein Traditionsklub der LPL, angeführt von Superstar JackeyLove. Das Team gehört seit Jahren zur Spitze der chinesischen Liga. Kollektiv stark, hat TES bei internationalen Turnieren immer wieder für Überraschungen gesorgt. Die Organisation steht für offensive, teamfight-orientierte Spiele.",
     "Als dritter chinesischer Seed kommt Top Esports als Außenseiter, der die Favoriten ärgern kann. Ein tiefer Run ist möglich, wenn JackeyLove in Topform ist."),
    ("IG", "Invictus Gaming", "China · LPL", "#4 LPL",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/7/72/Invictus_Gaminglogo_std.png",
     "Invictus Gaming schrieb 2018 Geschichte, als das Team als erster chinesischer Vertreter den Weltmeistertitel gewann. Mit TheShy und Rookie versammelt IG erfahrene Champions, die diesen Triumph miterlebten. Die Organisation gehört zu den traditionsreichsten der LPL. Der Titel von 2018 bleibt ein Meilenstein der Liga.",
     "Als vierter chinesischer Seed setzt Invictus Gaming auf Erfahrung, um die Prognosen zu widerlegen. Das Team ist ein unangenehmer Gegner im Swiss Stage. Ein Überraschen der Favoriten wäre typisch für dieses Team."),
    ("G2", "G2 Esports", "EMEA · LEC", "#1 LEC",
     "https://static.lolesports.com/teams/G2-FullonDark.png",
     "G2 Esports ist die erfolgreichste Organisation Europas. Mit BrokenBlade, Perkz und Hans Sama stellt G2 die Referenz im LEC dar. Das Team erreichte mehrfach internationale Finals und gewann 2019 den MSI-Titel. G2 ist bekannt für kreative Drafts und einen flexiblen Spielstil, der Gegner immer wieder überrascht.",
     "Als Europameister peilt G2 mindestens das Viertelfinale an und träumt von einem erneuten Weltfinale. G2 ist das Aushängeschild der EMEA-Region und trägt die Hoffnungen des Westens."),
    ("MKOI", "Movistar KOI", "EMEA · LEC", "#2 LEC",
     "https://static.lolesports.com/teams/1734012609283_MKOI_FullColor_Blue.png",
     "Movistar KOI entstand aus der Fusion der spanischen Marke KOI und MAD Lions. Die Struktur zählt zu den ambitioniertesten Europas. Der Kader vereint iberische Talente und internationale Neuzugänge. Movistar KOI verfügt über eine der größten Fangemeinden der Region.",
     "Als zweiter EMEA-Seed will Movistar KOI seinen Status als europäische Nummer zwei bestätigen. Die K.o.-Phase zu erreichen ist das klare Ziel. Ein Überraschen der Favoriten ist möglich."),
    ("KC", "Karmine Corp", "EMEA · LEC", "#3 LEC · Play-in",
     "https://static.lolesports.com/teams/1704714951336_KC.png",
     "Karmine Corp ist die französische Organisation mit der größten Fangemeinde Europas. Getragen von einer leidenschaftlichen Community wuchs der Klub rasant von der Amateur-Szene in den LEC. Das Team bestreitet bei den Worlds 2026 das Play-in. Die Unterstützung der Fans macht Karmine Corp zu einem besonderen Gegner.",
     "Karmine Corp peilt zuerst die Qualifikation für den Swiss Stage an, dann eine starke Kampagne. Publikum und Aggressivität machen das Team gefährlich. Eine Überraschung wäre typisch für diesen Klub."),
    ("TL", "Team Liquid", "Nordamerika · LCS", "#1 LCS",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/b/bf/Team_Liquidlogo_std.png",
     "Team Liquid ist die erfolgreichste Organisation Nordamerikas. Um CoreJJ und einen stabilen Kern dominiert das Team die LCS. Die Organisation ist in zahlreichen Esports aktiv und gehört zu den etabliertesten der Welt. In League of Legends steht Team Liquid seit Jahren an der Spitze Nordamerikas.",
     "Als erster nordamerikanischer Seed trägt Team Liquid die Hoffnungen seiner Region. Den Swiss Stage zu überstehen wäre bereits ein Erfolg. Ein tiefer Run wäre eine Sensation für Nordamerika."),
    ("LYN", "LYON", "Nordamerika · LCS", "#2 LCS",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/7/78/LYON_%282024_American_Team%29logo_std.png",
     "LYON ist eine nordamerikanische Formation im Aufwind. Über die LCS-Playoffs 2026 qualifizierte sich das Team für die Worlds. Die Organisation setzt auf einen jungen, hungrigen Kader. LYON steht für den neuen Aufschwung der nordamerikanischen Szene.",
     "Als zweiter nordamerikanischer Seed geht LYON ohne Druck in die Worlds. Ein oder zwei Siege wären bereits beachtlich. Die Qualifikation für den Swiss Stage ist das Ziel."),
    ("C9", "Cloud9 Kia", "Nordamerika · LCS", "#3 LCS · Play-in",
     "https://static.lolesports.com/teams/1736924120254_C9Kia_IconBlue_Transparent_2000x2000.png",
     "Cloud9 ist eine ikonische nordamerikanische Organisation, die seit Jahren auf höchstem Niveau spielt. Mit dem Einstieg von Kia erweiterte das Team seine Ambitionen. Cloud9 ist für seine Fankultur und unkonventionellen Ideen bekannt. In diesem Jahr läuft das Team über das Play-in.",
     "Cloud9 Kia muss zunächst das Play-in überstehen, um den Swiss Stage zu erreichen. Einmal qualifiziert, kann das Team für Überraschungen sorgen. Die Erfahrung auf großen Bühnen ist ein Plus."),
    ("TSW", "Team Secret Whales", "APAC · LCP", "#1 LCP",
     "https://static.lolesports.com/teams/1774598000328_White_EyeText_600p.png",
     "Team Secret Whales dominiert die vietnamesische Szene und die LCP. Das Team verkörpert den Aufschwung Asien-Pazifiks auf der internationalen Bühne. Mit einem aggressiven Spielstil hat sich TSW einen Namen gemacht. Die Organisation ist die Speerspitze der vietnamesischen Szene.",
     "Als erster APAC-Seed hofft Team Secret Whales, die großen Teams zu überraschen. Den Swiss Stage zu überstehen wäre ein großer Erfolg für die Region."),
    ("CFO", "CTBC Flying Oyster", "APAC · LCP", "#2 LCP",
     "https://static.lolesports.com/teams/1656307849320_CFO_Logo.png",
     "CTBC Flying Oyster ist eine regelmäßige taiwanesische Formation der LCP. Das Team ist häufig bei internationalen Turnieren vertreten. Die Organisation gehört zur etablierten Szene Taiwans. CFO setzt auf einen disziplinierten, teamorientierten Spielstil.",
     "Als zweiter APAC-Seed startet CTBC Flying Oyster als Außenseiter. Jeder Sieg im Swiss Stage wäre eine Leistung. Die Qualifikation zu erreichen ist das primäre Ziel."),
    ("MVK", "MVK Esports", "APAC · LCP", "#3 LCP · Play-in",
     "https://static.lolesports.com/teams/1767089709161_White_Logo.png",
     "MVK Esports ist eine vietnamesische Formation aus der LCP-Szene. Das Team sicherte sich seinen Worlds-Platz über das Play-in. MVK steht für den neuen Ehrgeiz der vietnamesischen Esport-Szene. Die Organisation ist noch jung, aber ambitioniert.",
     "MVK Esports muss das Play-in überstehen, um den Swiss Stage zu erreichen. Eine Qualifikation wäre bereits ein großer Erfolg für die Struktur."),
    ("LOS", "Los Grandes", "Brasilien · CBLOL", "#1 CBLOL",
     "https://static.wikia.nocookie.net/lolesports_gamepedia_en/images/3/3c/L%C3%98Slogo_std.png",
     "Los Grandes hat das CBLOL 2026 gewonnen und vertritt das beste brasilianische Team. Das Team trägt die Hoffnungen der leidenschaftlichen südamerikanischen Szene. Los Grandes ist für seine aggressive Spielweise bekannt. Der Titel in Brasilien war der größte Erfolg der Vereinsgeschichte.",
     "Als erster brasilianischer Seed will Los Grandes gegen die Top-Teams bestehen. Eine starke Vorstellung im Swiss Stage wäre ein Erfolg. Das Team will seiner Region eine schöne Geschichte bieten."),
    ("FUR", "FURIA", "Brasilien · CBLOL", "#2 CBLOL · Play-in",
     "https://static.lolesports.com/teams/FURIA---black.png",
     "FURIA ist eine anerkannte brasilianische Organisation, die in mehreren Esports aktiv ist. Die League-of-Legends-Abteilung bestreitet bei den Worlds 2026 das Play-in. FURIA ist für seine Professionalität und Fankultur bekannt. Die Organisation gehört zu den größten Brasiliens.",
     "FURIA muss das Play-in überstehen, um den Swiss Stage zu erreichen. Eine Qualifikation wäre ein Meilenstein für die Organisation. Der Traum ist ein tiefer Run im Turnier."),
]


def slugify(name):
    s = name.lower().replace("ø", "o").replace("'", "").replace("&", "and")
    s = "".join(c if c.isalnum() else "-" for c in s)
    return "-".join([p for p in s.split("-") if p])


# Maillage interne : équipe -> ses joueurs (slug joueur, ancre descriptive)
TEAM_PLAYERS = {
    "team-t1": [("spieler-faker", "Faker, der Midlaner von T1")],
    "team-gen-g": [("spieler-chovy", "Chovy, der Midlaner von Gen.G")],
    "team-g2-esports": [("spieler-brokenblade", "BrokenBlade, der Toplaner von G2")],
    "team-dplus-kia": [("spieler-showmaker", "ShowMaker, der Midlaner von Dplus Kia")],
    "team-hanwha-life-esports": [("spieler-zeus", "Zeus, der Toplaner von Hanwha Life")],
}

# Rosters (joueurs clés, code -> liste rôle) — issus des données du site + rosters de la saison
KEY_PLAYERS = {
    "GEN": "Kiin (Top), Canyon (Jungle), Chovy (Mid), Ruler (ADC) und Duro (Support) bilden das Starensemble.",
    "HLE": "Zeus (Top), Kanavi (Jungle), Zeka (Mid), Gumayusi (ADC) und Delight (Support) sind die Schlüsselspieler.",
    "T1": "Doran (Top), Oner (Jungle), Faker (Mid) und Keria (Support) führen T1 an.",
    "DK": "Siwoo (Top), Lucid (Jungle), ShowMaker (Mid), Aiming (ADC) und BeryL (Support) bilden den Kern.",
    "BLG": "Bin (Top), Xun (Jungle), Knight (Mid), Viper (ADC) und On (Support) sind die Stars.",
    "TES": "369 (Top), Creme (Mid), JackeyLove (ADC) und Crisp (Support) prägen Top Esports.",
    "IG": "TheShy (Top), JieJie (Jungle), Rookie (Mid), GALA (ADC) und Meiko (Support) bringen die Erfahrung ein.",
    "G2": "BrokenBlade (Top), SkewMond (Jungle), Perkz (Mid), Hans Sama (ADC) und Labrov (Support) bilden das Rückgrat.",
    "MKOI": "Myrwn (Top), Elyoya (Jungle), Jojopyun (Mid), Supa (ADC) und Alvaro (Support) formen den Kader.",
    "KC": "Canna (Top), Yike (Jungle), Vladi (Mid), Caliste (ADC) und Targamas (Support) sind der Kern von Karmine Corp.",
    "TL": "Impact (Top), UmTi (Jungle), APA (Mid), Yeon (ADC) und CoreJJ (Support) dominieren die LCS.",
    "C9": "Thanatos (Top), Blaber (Jungle), Loki (Mid), Zven (ADC) und Vulcan (Support) bilden Cloud9 Kia.",
}

# Faits/rekords par joueur -> section « Rekorde & Fakten » (factuel)
REKORDE = {
    "Faker": ("Rekorde & Fakten", [
        ("Fünf Weltmeistertitel", [
            "Faker ist der einzige Spieler mit fünf Worlds-Titeln: 2013, 2015, 2016, 2023 und 2024.",
            "Dazu kommen zwei MSI-Titel und mehr LCK-Meisterschaften als jeder andere.",
        ]),
        ("Ein einzigartiges Erbe", [
            "Seit 2013 ununterbrochen bei T1 — eine Loyalität, die im Esport ihresgleichen sucht.",
            "Seine Spiele gehören zu den meistgesehenen der League-of-Legends-Geschichte.",
        ]),
    ]),
    "BrokenBlade": ("Rekorde & Fakten", [
        ("Ein Aushängeschild Deutschlands", [
            "BrokenBlade ist der prominenteste deutsche Spieler der aktuellen LEC-Szene.",
            "Mit G2 holte er mehrere LEC-Titel und vertritt die DACH-Region international.",
        ]),
        ("Vielseitigkeit als Markenzeichen", [
            "Sein breiter Champion-Pool gehört zu den größten der europäischen Toplane.",
            "Diese Flexibilität macht ihn zu einem der wertvollsten Spieler im Draft.",
        ]),
    ]),
    "Chovy": ("Rekorde & Fakten", [
        ("Konstanz auf Weltklasse-Niveau", [
            "Chovy zählt seit Jahren zu den besten Midlanern der LCK — Saison für Saison.",
            "Sein CS pro Minute gehört regelmäßig zu den höchsten der Liga.",
        ]),
        ("Der fehlende Titel", [
            "Trotz aller Dominanz fehlt Chovy bislang der Weltmeistertitel.",
            "Die Worlds 2026 sind seine nächste Chance, dieses Erbe zu vollenden.",
        ]),
    ]),
    "ShowMaker": ("Rekorde & Fakten", [
        ("Der Weltmeister von 2020", [
            "ShowMaker führte DAMWON Gaming 2020 zum Weltmeistertitel.",
            "2021 stand er erneut im Finale der Worlds.",
        ]),
        ("Selbstvertrauen als Markenzeichen", [
            "Seine markigen Ansagen vor großen Serien sind legendär.",
            "Er bleibt einer der kreativsten Midlaner der Welt.",
        ]),
    ]),
    "Zeus": ("Rekorde & Fakten", [
        ("Weltmeister und Finals-MVP", [
            "Zeus gewann die Worlds 2023 mit T1 und wurde MVP des Finals.",
            "2026 holte er mit Hanwha Life den MSI-Titel.",
        ]),
        ("Einer der besten Toplaner der Welt", [
            "Seine Lane-Dominanz zählt zu den größten der Welt.",
            "Bei den Worlds 2026 zählt er zu den Titelanwärtern.",
        ]),
    ]),
}


# Spielstil par équipe (code -> phrase allemande, factuel, issu des données FR + identité d'équipe)
PLAYSTYLE = {
    "GEN": "Gen.G ist für makelloses Makro-Spiel und eine kontrollierte, methodische Spielweise bekannt. Chovys Farming verschafft dem Team konstant einen Gold-Vorteil.",
    "HLE": "Hanwha Life spielt aggressiv und talentgetrieben. Die individuelle Klasse von Zeus und Zeka macht das Team in jedem Duell gefährlich.",
    "T1": "T1 ist für seine Teamfights und Fakers Führung bekannt. Das Team kann Spiele aus scheinbar aussichtslosen Situationen drehen.",
    "DK": "Dplus Kia spielt um ShowMaker herum: kreativ, unberechenbar und stets bereit für den unkonventionellen Play.",
    "BLG": "Bilibili Gaming setzt auf die Carry-Qualitäten von Bin und Knight. Das Team spielt aggressiv und sucht früh den Vorteil.",
    "TES": "Top Esports ist um JackeyLove gebaut: ein teamfight-orientiertes Team, das auf den entscheidenden Moment wartet.",
    "IG": "Invictus Gaming setzt auf Erfahrung und die Aggressivität von TheShy auf der Toplane.",
    "G2": "G2 ist für kreative Drafts und flexible Spielstile bekannt. Das Team scheut keine unkonventionellen Picks.",
    "KC": "Karmine Corp spielt aggressiv und mit dem Publikum im Rücken. Die Community ist ein spürbarer Faktor.",
    "TL": "Team Liquid setzt auf Makro-Spiel und CoreJJs Spielübersicht, um Gegner systematisch zu ersticken.",
    "AL": "Anyone's Legend spielt aggressiv und sucht früh den Kampf. Das Team setzt auf schnelle Entscheidungen und frühen Druck auf allen Linien.",
    "MKOI": "Movistar KOI spielt um seine iberischen Talente herum. Das Team ist für seine Aggressivität und emotionale Spielweise bekannt.",
    "LYN": "LYON setzt auf einen jungen, mutigen Spielstil. Das Team scheut keine riskanten Entscheidungen.",
    "C9": "Cloud9 ist für unkonventionelle Strategien und kreative Drafts bekannt. Das Team überrascht Gegner regelmäßig mit neuen Ideen.",
    "TSW": "Team Secret Whales spielt aggressiv und schnell. Das Team sucht früh den Vorteil und forciert Teamfights.",
    "CFO": "CTBC Flying Oyster setzt auf Disziplin und Teamplay. Das Team spielt kontrolliert und wartet auf die Fehler des Gegners.",
    "MVK": "MVK Esports spielt mutig und risikofreudig. Als Underdog sucht das Team von Beginn an den offenen Kampf.",
    "LOS": "Los Grandes ist für seine aggressive, kampfbetonte Spielweise bekannt. Das Team sucht ständig den Teamfight.",
    "FUR": "FURIA spielt mit viel Leidenschaft und Aggressivität. Das Team gibt nie auf und kämpft bis zum letzten Spiel.",
}


def build_team_page(code, name, region, seed, logo, history, expect):
    slug = "team-" + slugify(name)
    region_short = region.lower().replace(" · lck", "").replace(" · lpl", "").replace(" · lec", "").replace(" · lcs", "").replace(" · lcp", "").replace(" · cblol", "")
    title = f"{name} — Team bei den Worlds 2026"
    meta_title = f"{name}: Kader, Historie & Aussichten | Worlds 2026"
    meta_description = f"Teamporträt {name} bei den Worlds 2026: {region}, Seed {seed.split(' ·')[0]}. Historie, Kader und Aussichten für das Turnier."
    intro = (f'<p class="lead"><strong>{name}</strong> vertritt {region_short}'
             f' bei den <strong>Worlds 2026</strong> (Seed {seed.split(" · ")[0]}).</p>')
    hero = (f'<div class="team-hero"><img class="team-logo" src="{logo}" alt="Logo {name}" loading="lazy">'
            f'<div class="team-hero-meta"><span class="team-region">{region}</span>'
            f'<span class="team-seed">Seed: {seed}</span></div></div>')
    kader = KEY_PLAYERS.get(code)
    kader_html = f'<h2>Schlüsselspieler</h2><p>{kader}</p>' if kader else ''
    stil = PLAYSTYLE.get(code)
    stil_html = f'<h2>Spielstil</h2><p>{stil}</p>' if stil else ''
    body = (hero + f'<h2>Geschichte</h2><p>{history}</p>' + kader_html + stil_html +
            f'<h2>Aussichten für die Worlds 2026</h2><p>{expect}</p>')
    related = [
        {"slug": "teams", "anchor": "alle Teams der Worlds"},
        {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
        {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
    ]
    for _ps, _anchor in TEAM_PLAYERS.get(slug, []):
        related.append({"slug": _ps, "anchor": _anchor})
    return {
        "slug": slug, "type": "article", "silo": "teams", "lang": "de",
        "code": code, "name": name, "region": region, "seed": seed, "logo": logo,
        "title": title, "meta_title": meta_title, "meta_description": meta_description,
        "h1": name, "intro": intro, "body": body, "related": related,
        "date_modified": "2026-10-29", "date_published": "2026-10-29",
    }


# ---------------------------------------------------------------------------
# Joueurs enrichis — sections = [(H2, [(H3, [p, p]), ...]), ...]
# ---------------------------------------------------------------------------
def build_player_page(pseudo, role, country, team_name, team_slug, photo, meta_desc, intro, sections):
    slug = "spieler-" + slugify(pseudo)
    alt = f"{pseudo}, {role} von {team_name} — Worlds 2026"
    hero = (f'<div class="player-hero"><img class="player-photo" src="/assets/img/players/{photo}.webp" alt="{alt}" loading="lazy">'
            f'<div class="player-hero-meta"><span class="player-name">{pseudo}</span>'
            f'<ul class="player-facts"><li><span>Rolle</span>{role}</li>'
            f'<li><span>Team</span><a href="/{team_slug}/">{team_name}</a></li>'
            f'<li><span>Land</span>{country}</li></ul></div></div>')
    parts = [hero]
    for h2, h3s in sections:
        parts.append(f"<h2>{h2}</h2>")
        for h3, ps in h3s:
            parts.append(f"<h3>{h3}</h3>")
            parts.extend(f"<p>{p}</p>" for p in ps)
    rek = REKORDE.get(pseudo)
    if rek:
        parts.append(f"<h2>{rek[0]}</h2>")
        for h3, ps in rek[1]:
            parts.append(f"<h3>{h3}</h3>")
            parts.extend(f"<p>{p}</p>" for p in ps)
    body = "".join(parts)
    title = f"{pseudo} — Spieler League of Legends ({team_name})"
    meta_title = f"{pseudo}: {role} von {team_name} | esport-lol"
    related = [
        {"slug": "spieler", "anchor": "Alle Spieler der Worlds"},
        {"slug": team_slug, "anchor": f"Teamporträt {team_name}"},
        {"slug": "teams", "anchor": "Alle Teams der Worlds"},
    ]
    return {
        "slug": slug, "type": "article", "silo": "teams", "lang": "de",
        "pseudo": pseudo, "role": role, "country": country,
        "team_code": None, "team_name": team_name, "team_slug": team_slug,
        "title": title, "meta_title": meta_title, "meta_description": meta_desc,
        "h1": pseudo, "intro": f'<p class="lead">{intro}</p>', "body": body,
        "related": related, "photo": f"/assets/img/players/{photo}.webp",
        "date_modified": "2026-10-29", "date_published": "2026-10-29",
    }


PLAYERS = [
    ("Faker", "Midlane", "Südkorea", "T1", "team-t1", "faker",
     "Faker, der fünffache Weltmeister und legendäre Midlaner von T1. Profil, Spielstil, Karriere und Rolle bei den Worlds 2026.",
     "Faker ist der legendäre <strong>Midlaner</strong> von T1 und der fünffache Weltmeister von League of Legends. Profil, Karriere und Spielstil bei den Worlds 2026.",
     [
        ("Profil von Faker", [
            ("Der legendäre Midlaner von T1", [
                "Faker spielt auf der <strong>Midlane</strong> bei T1, der Organisation, die er seit 2013 ohne Unterbrechung vertritt. Der Südkoreaner gilt als der größte Spieler der League-of-Legends-Geschichte.",
                "Sein bürgerlicher Name ist Lee Sang-hyeok. Schon in jungen Jahren wurde er zum Gesicht des Esports und zur globalen Ikone von League of Legends.",
            ]),
            ("Ein Palmarès ohne Gleichen", [
                "Faker ist der einzige Spieler, der die Worlds <strong>fünfmal</strong> gewann: 2013, 2015, 2016, 2023 und 2024. Ein Rekord, dem niemand nahekommt.",
                "Dazu kommen zahlreiche <strong>LCK</strong>-Titel und zwei Siege beim Mid-Season Invitational. Sein Trophäenschrank ist der umfangreichste der Disziplin.",
            ]),
        ]),
        ("Sein Spielstil", [
            ("Eine Mechanik der Extraklasse", [
                "Faker ist für seine makellose <strong>Mechanik</strong> bekannt, selbst nach mehr als einem Jahrzehnt. Reflexe und Präzision bleiben die Referenz auf der Midlane.",
                "Er glänzt auf anspruchsvollen Champions wie Azir, Ryze oder Orianna. Seine Fähigkeit, einen Teamfight im Alleingang zu drehen, ist seine Signatur.",
            ]),
            ("Stratege und Anführer", [
                "Über die Mechanik hinaus ist Faker ein natürlicher <strong>Anführer</strong>, der das Spiel seines Teams strukturiert. Seine Entscheidungen prägen die gesamte Karte.",
                "Seine Spielauffassung lässt ihn gegnerische Rotationen vorhersehen und die Schwächen des Gegners gezielt ausnutzen.",
            ]),
        ]),
        ("Seine Karriere in Daten", [
            ("Rasanter Aufstieg", [
                "Faker debütierte <strong>2013</strong> bei SK Telecom T1 und gewann noch im selben Jahr seinen ersten Weltmeistertitel. Der Aufstieg zum Superstar erfolgte in Rekordzeit.",
                "Bereits mit <strong>17 Jahren</strong> galt er als bester Spieler der Welt — ein Status, den er über Jahre verteidigte.",
            ]),
            ("Die Rückkehr an die Spitze", [
                "Nach einer schwächeren Phase kehrte Faker <strong>2023</strong> eindrucksvoll zurück und holte mit T1 den vierten Titel. 2024 folgte der fünfte.",
                "Diese <strong>Wiederauferstehung</strong> zementierte seinen Status als größten Spieler aller Zeiten endgültig.",
            ]),
        ]),
        ("Faker bei den Worlds 2026", [
            ("Eine neue Herausforderung mit T1", [
                "Bei den Worlds 2026 geht Faker mit T1 erneut auf Titeljagd. Als dritter koreanischer Seed trägt er keine Favoritenbürde, bleibt aber der gefährlichste Gegner.",
                "Seine <strong>Erfahrung</strong> in den K.o.-Phasen ist in dieser Phase des Turniers Gold wert.",
            ]),
            ("Die Stars dieser Ausgabe", [
                "Faker trifft auf eine neue Generation von Talenten wie Chovy oder ShowMaker. Die Duelle auf der Midlane zählen zu den Highlights der Worlds 2026.",
                "Seine <strong>Konstanz</strong> gegen jüngere Gegner bleibt eines der größten Rätsel — und Wunder — des Esports.",
            ]),
        ]),
        ("Die Signature-Champions von Faker", [
            ("Azir, die absolute Waffe", [
                "Azir ist der Champion, mit dem Faker wie kein anderer verbunden wird. Seine <strong>Azir</strong>-Spiele gehören zu den meistzitierten der Geschichte.",
                "Mit Azir entscheidet Faker Spiele durch perfekte Platzierung und den Mut, im richtigen Moment zuzuschlagen.",
            ]),
            ("Ryze und Orianna, die Klassiker", [
                "Auch <strong>Ryze</strong> und Orianna gehören zu seinen Markenzeichen. Mit ihnen kontrolliert er das Spiel von der ersten Minute an.",
                "Diese Vielseitigkeit macht ihn im <strong>Draft</strong> kaum ausrechenbar.",
            ]),
        ]),
        ("Das Erbe von Faker", [
            ("Ein globaler Einfluss", [
                "Faker hat League of Legends und den <strong>Esport</strong> insgesamt geprägt wie kein anderer. Sein Einfluss reicht weit über die koreanische Szene hinaus.",
                "Generationen von Spielern nennen ihn als Vorbild und studieren seine Spiele bis heute.",
            ]),
            ("Ein Vorbild für die neue Generation", [
                "Faker bleibt der <strong>Maßstab</strong>, an dem sich jeder Midlaner misst. Seine Professionalität und Bescheidenheit sind legendär.",
                "Solange er spielt, bleibt er die größte Attraktion der Worlds — und der Spieler, den alle schlagen wollen.",
            ]),
        ]),
     ]),
    ("BrokenBlade", "Toplane", "Deutschland", "G2 Esports", "team-g2-esports", "brokenblade",
     "BrokenBlade, der deutsche Toplaner von G2 Esports. Profil, Spielstil, Karriere und Rolle bei den Worlds 2026.",
     "BrokenBlade ist der deutsche <strong>Toplaner</strong> von G2 Esports und einer der vielseitigsten Spieler Europas. Profil, Karriere und Spielstil bei den Worlds 2026.",
     [
        ("Profil von BrokenBlade", [
            ("Deutschlands Aushängeschild", [
                "BrokenBlade ist der deutsche <strong>Toplaner</strong> von G2 Esports und einer der vielseitigsten Spieler Europas. Er vertritt die DACH-Region auf der größten internationalen Bühne.",
                "Sein bürgerlicher Name ist Sergen Çelik. Er gehört seit mehreren Jahren zu den beständigsten Toplanern des LEC.",
            ]),
            ("Ein Champion-Pool ohne Grenzen", [
                "BrokenBlade ist für seine enorme <strong>Champion-Vielfalt</strong> bekannt. Der Wechsel zwischen Carry- und Tank-Picks macht ihn schwer auszurechnen.",
                "Diese <strong>Flexibilität</strong> gibt G2 im Draft einen entscheidenden Vorteil und erschwert die Vorbereitung der Gegner.",
            ]),
        ]),
        ("Sein Spielstil", [
            ("Aggressiv und initiativ", [
                "BrokenBlade sucht aktiv den <strong>Zweikampf</strong> und setzt früh Druck auf seine Lane. Seine Aggressivität öffnet Räume für das restliche Team.",
                "Gleichzeitig behält er die Übersicht und opfert sich nicht unnötig — eine seltene Mischung aus <strong>Mut</strong> und Disziplin.",
            ]),
            ("Ein Baustein des G2-Erfolgs", [
                "Als fester Bestandteil des G2-Kaders trägt BrokenBlade maßgeblich zum <strong>Spielstil</strong> des Teams bei. Seine Konstanz in den Playoffs ist ein Garant für tiefe Runs.",
                "Bei den Worlds 2026 ruhen die deutschen Hoffnungen zu einem großen Teil auf seiner <strong>Toplane</strong>.",
            ]),
        ]),
        ("Seine Karriere", [
            ("Der Weg zu G2", [
                "BrokenBlade spielte für mehrere LEC-Organisationen, bevor er zu <strong>G2 Esports</strong> wechselte. Der Wechsel markierte den Durchbruch in seiner Karriere.",
                "Mit G2 wurde er mehrfach <strong>LEC-Champion</strong> und etablierte sich als bester Toplaner Europas.",
            ]),
            ("Auf internationaler Bühne", [
                "BrokenBlade hat an mehreren <strong>Worlds</strong> und dem MSI teilgenommen. Seine Auftritte gegen die besten Toplaner der Welt untermauern sein Niveau.",
                "Die Erfahrung aus diesen Turnieren macht ihn bei den Worlds 2026 zu einem <strong>Schlüsselspieler</strong>.",
            ]),
        ]),
        ("BrokenBlade bei den Worlds 2026", [
            ("Die deutsche Hoffnung", [
                "Als deutscher Spieler trägt BrokenBlade die Hoffnungen der <strong>DACH-Region</strong>. Für deutsche Fans ist G2 das Team, das es zu verfolgen gilt.",
                "Seine Duelle gegen die koreanischen und chinesischen Toplaner gehören zu den spannendsten der Gruppenphase.",
            ]),
            ("Der Schlüssel zum Erfolg", [
                "Wenn G2 weit kommen will, braucht es einen starken BrokenBlade. Seine <strong>Lane-Dominanz</strong> gibt dem Team die Basis für den Erfolg.",
                "In der K.o.-Phase entscheidet oft die Toplane — ein Bereich, in dem BrokenBlade zu den Besten zählt.",
            ]),
        ]),
        ("Seine Signature-Champions", [
            ("Vielseitigkeit als Waffe", [
                "BrokenBlade hat keinen einzelnen Signature-Champion, sondern ein <strong>breites Repertoire</strong>. Genau das macht ihn so schwer vorzubereiten.",
                "Von <strong>Aatrox</strong> über Jax bis zu Tanks beherrscht er die gesamte Bandbreite der Toplane.",
            ]),
            ("Ein flexibler Draft-Faktor", [
                "Diese Vielseitigkeit erlaubt G2 <strong>flexible Drafts</strong> und überraschende Strategien. Gegner können ihn nicht auf einen Stil festlegen.",
                "Für die Worlds 2026 ist diese <strong>Flexibilität</strong> ein entscheidender Vorteil.",
            ]),
        ]),
     ]),
    ("Chovy", "Midlane", "Südkorea", "Gen.G", "team-gen-g", "chovy",
     "Chovy, der Star-Midlaner von Gen.G und eine der weltweiten Referenzen auf seiner Position. Profil, Spielstil und Rolle bei den Worlds 2026.",
     "Chovy ist der Star-<strong>Midlaner</strong> von Gen.G und eine der weltweiten Referenzen auf seiner Position. Profil, Karriere und Spielstil bei den Worlds 2026.",
     [
        ("Profil von Chovy", [
            ("Der Star-Midlaner von Gen.G", [
                "Chovy spielt auf der <strong>Midlane</strong> bei Gen.G, der koreanischen Organisation, die die LCK seit mehreren Saisons dominiert. Viele halten ihn für den besten Midlaner der Welt.",
                "Sein bürgerlicher Name ist Jeong Ji-hoon. Er ist seit <strong>2018</strong> im Profi-Zirkus aktiv, dem Jahr seiner ersten LCK-Auftritte.",
            ]),
            ("Auf Konstanz gebaut", [
                "Chovy ist für seine außergewöhnliche <strong>Konstanz</strong> bekannt: Er beendet fast jede Saison unter den besten Midlanern der LCK.",
                "Diese Stabilität erklärt, warum Analysten ihn vor jedem internationalen Turnier zu den <strong>Favoriten</strong> zählen.",
            ]),
        ]),
        ("Sein Spielstil", [
            ("Eine Referenz-Mechanik", [
                "Seine individuelle <strong>Mechanik</strong> ist seine Hauptwaffe. Chovy gewinnt Duelle, die als verloren gelten, durch präzise Lane-Führung.",
                "Er beherrscht Kontroll-Magier ebenso wie Assassinen. Diese <strong>Vielseitigkeit</strong> erschwert das Draften gegen ihn erheblich.",
            ]),
            ("Farming als Druckmittel", [
                "Chovy ist für sein hohes <strong>CS pro Minute</strong> bekannt, oft über dem seiner direkten Gegenspieler. Dieses methodische Farmen verschafft ihm konstant einen Gold-Vorteil.",
                "Aus diesem Vorsprung heraus übernimmt er in den entscheidenden <strong>Teamfights</strong> die Kontrolle.",
            ]),
        ]),
        ("Seine Karriere", [
            ("Der Aufstieg in der LCK", [
                "Chovy machte bei <strong>Griffin</strong> auf sich aufmerksam, bevor er zu mehreren Top-Teams der LCK wechselte. Sein Talent war von Anfang an unübersehbar.",
                "Mit <strong>Gen.G</strong> gewann er mehrere LCK-Titel und etablierte sich endgültig an der Weltspitze.",
            ]),
            ("Der fehlende internationale Titel", [
                "Trotz aller Dominanz fehlt Chovy bisher der <strong>Weltmeistertitel</strong>. Genau dieses Ziel treibt ihn bei den Worlds 2026 an.",
                "Die <strong>Erwartungen</strong> an ihn sind enorm — ein Titel würde sein Erbe komplettieren.",
            ]),
        ]),
        ("Chovy bei den Worlds 2026", [
            ("Die Mission Weltmeistertitel", [
                "Bei den Worlds 2026 jagt Chovy den Titel, der ihm noch fehlt. Als Nummer eins Koreas gilt Gen.G als Top-Favorit.",
                "Seine Duelle gegen Faker und die chinesischen Midlaner zählen zu den <strong>Highlights</strong> des Turniers.",
            ]),
            ("Der Druck des Favoriten", [
                "Chovy trägt den <strong>Druck</strong> des Top-Favoriten. An ihm wird der Erfolg von Gen.G gemessen.",
                "Seine Fähigkeit, unter Druck zu liefern, ist die größte Frage — und der Schlüssel zum Titel.",
            ]),
        ]),
        ("Seine Signature-Champions", [
            ("Ein breites Repertoire", [
                "Chovy beherrscht fast die gesamte Midlane-Palette. Von <strong>Kontrolle</strong> bis zu Assassinen kann er jeden Stil spielen.",
                "Diese Vielseitigkeit macht ihn im <strong>Draft</strong> extrem schwer vorzubereiten.",
            ]),
            ("Die Meta perfekt lesen", [
                "Chovy passt seine Champions präzise an die <strong>Meta</strong> an. Er findet immer die Picks, die den größten Einfluss haben.",
                "Diese Anpassungsfähigkeit ist ein Markenzeichen seiner <strong>Karriere</strong>.",
            ]),
        ]),
     ]),
    ("ShowMaker", "Midlane", "Südkorea", "Dplus Kia", "team-dplus-kia", "showmaker",
     "ShowMaker, der Midlaner von Dplus Kia und Weltmeister 2020. Profil, Spielstil, Karriere und Rolle bei den Worlds 2026.",
     "ShowMaker ist der <strong>Midlaner</strong> von Dplus Kia und Weltmeister 2020. Profil, Karriere und Spielstil bei den Worlds 2026.",
     [
        ("Profil von ShowMaker", [
            ("Der Weltmeister von 2020", [
                "ShowMaker ist der Midlaner von Dplus Kia und <strong>Weltmeister 2020</strong> mit DAMWON Gaming. Er zählt seit Jahren zur Weltspitze auf seiner Position.",
                "Sein bürgerlicher Name ist Heo Su. Der Südkoreaner ist bekannt für sein <strong>Selbstvertrauen</strong> und seine prägnanten Aussagen vor großen Serien.",
            ]),
            ("Erfolge und Beständigkeit", [
                "Neben dem Weltmeistertitel stand ShowMaker <strong>2021</strong> im Finale der Worlds. Mehrfach führte er sein Team in die K.o.-Phasen internationaler Turniere.",
                "Seine Erfahrung auf den großen Bühnen macht ihn zu einem <strong>Führungsspieler</strong>, auf den sich sein Team verlassen kann.",
            ]),
        ]),
        ("Sein Spielstil", [
            ("Kreativ und unberechenbar", [
                "ShowMaker ist für seine unorthodoxen <strong>Picks</strong> und kreativen Lösungen bekannt. Er überrascht Gegner regelmäßig mit unerwarteten Champion-Wahlen.",
                "Diese <strong>Kreativität</strong> macht ihn im Draft nur schwer zu lesen und gibt Dplus Kia einen strategischen Vorteil.",
            ]),
            ("Ein Spielmacher mit Biss", [
                "ShowMaker übernimmt <strong>Verantwortung</strong>, wenn es darauf ankommt. In entscheidenden Momenten sucht er den aggressiven Spielzug, der das Spiel kippt.",
                "Seine Mischung aus Mut und <strong>Spielverständnis</strong> macht ihn zu einem der spannendsten Midlaner der Welt.",
            ]),
        ]),
        ("Seine Karriere", [
            ("Der Aufstieg mit DAMWON", [
                "ShowMaker prägte den Aufstieg von <strong>DAMWON Gaming</strong> vom Newcomer zum Weltmeister. Der Titel 2020 war der Höhepunkt dieses Weges.",
                "Mit dem Team, das später zu <strong>Dplus Kia</strong> wurde, blieb er der Konstante im Kader.",
            ]),
            ("Die Jahre danach", [
                "Nach dem Finale 2021 durchlief ShowMaker <strong>wechselhafte</strong> Saisons. Sein Niveau blieb dennoch stets Weltklasse.",
                "Bei den Worlds 2026 will er beweisen, dass er noch immer zu den <strong>Besten</strong> gehört.",
            ]),
        ]),
        ("ShowMaker bei den Worlds 2026", [
            ("Die Rückkehr auf die große Bühne", [
                "Bei den Worlds 2026 will ShowMaker wieder um den Titel mitspielen. Als vierter koreanischer Seed ist Dplus Kia ein gefährlicher Außenseiter.",
                "Seine <strong>Erfahrung</strong> in K.o.-Spielen ist ein Trumpf, den nur wenige Teams haben.",
            ]),
            ("Der X-Faktor", [
                "ShowMaker kann ein Spiel mit einem einzigen <strong>Play</strong> drehen. Genau dieser X-Faktor macht Dplus Kia unberechenbar.",
                "Gegner müssen ihn in jedem <strong>Draft</strong> und jedem Teamfight einplanen.",
            ]),
        ]),
        ("Seine Signature-Champions", [
            ("Syndra und Twisted Fate", [
                "ShowMaker ist für seine <strong>Syndra</strong> berühmt, mit der er Weltmeisterschafts-Spiele entschieden hat. Auch Twisted Fate gehört zu seinen Markenzeichen.",
                "Diese Champions verkörpern seinen Stil: <strong>Kontrolle</strong> und präzise Entscheidungen.",
            ]),
            ("Ein mutiger Draft-Stil", [
                "ShowMaker scheut keine <strong>riskanten Picks</strong>. Genau diese Kühnheit macht ihn so schwer vorzubereiten.",
                "Seine Draft-Entscheidungen spiegeln sein <strong>Selbstvertrauen</strong> wider.",
            ]),
        ]),
     ]),
    ("Zeus", "Toplane", "Südkorea", "Hanwha Life Esports", "team-hanwha-life-esports", "zeus",
     "Zeus, der Toplaner von Hanwha Life Esports und Weltmeister 2023. Profil, Spielstil, Karriere und Rolle bei den Worlds 2026.",
     "Zeus ist der <strong>Toplaner</strong> von Hanwha Life Esports und Weltmeister 2023. Profil, Karriere und Spielstil bei den Worlds 2026.",
     [
        ("Profil von Zeus", [
            ("Der vielseitige Toplaner", [
                "Zeus ist der <strong>Toplaner</strong> von Hanwha Life Esports und einer der gefragtesten Spieler seiner Position. Er gilt als eines der größten Talente seiner Generation.",
                "Sein bürgerlicher Name ist Choi Woo-je. Er wurde mit T1 bekannt, bevor er zu <strong>Hanwha Life</strong> wechselte.",
            ]),
            ("Titel und Auszeichnungen", [
                "Zeus gewann die <strong>Worlds 2023</strong> mit T1 und wurde dabei zum wertvollsten Spieler des Finals gekürt. 2026 holte er mit Hanwha Life den MSI-Titel.",
                "Diese Erfolge belegen seine Fähigkeit, auf der größten <strong>Bühne</strong> zu liefern.",
            ]),
        ]),
        ("Sein Spielstil", [
            ("Dominanz auf der Lane", [
                "Zeus ist für seine <strong>Dominanz</strong> in der Lane bekannt. Er gewinnt viele Matchups allein durch sauberes Laning und frühe Aggression.",
                "Sein Champion-Pool ist breit, von Carry-Picks bis zu stabilen Frontlinern — das macht ihn <strong>flexibel</strong>.",
            ]),
            ("Ein Titelgarant", [
                "Zeus hat bewiesen, dass er Titel gewinnen kann, und bringt diese Erfahrung in jedes Turnier ein. Seine Konstanz in den K.o.-Phasen macht Hanwha Life noch <strong>gefährlicher</strong>.",
                "Bei den Worlds 2026 zählt er zu den Spielern, die ein Spiel im <strong>Alleingang</strong> entscheiden können.",
            ]),
        ]),
        ("Seine Karriere", [
            ("Der Durchbruch bei T1", [
                "Zeus debütierte bei <strong>T1</strong> und gewann dort 2023 den Weltmeistertitel. Sein Finalauftritt als MVP machte ihn weltweit bekannt.",
                "Der Wechsel zu <strong>Hanwha Life Esports</strong> machte ihn zu einem der bestbezahlten Toplaner der Welt.",
            ]),
            ("Der MSI-Titel 2026", [
                "Mit Hanwha Life gewann Zeus <strong>2026</strong> den Mid-Season Invitational. Damit bestätigte er sein Niveau auch nach dem Teamwechsel.",
                "Die <strong>Titelambitionen</strong> für die Worlds 2026 sind entsprechend hoch.",
            ]),
        ]),
        ("Zeus bei den Worlds 2026", [
            ("Die Jagd nach dem zweiten Titel", [
                "Bei den Worlds 2026 will Zeus seinen zweiten <strong>Weltmeistertitel</strong> holen — diesmal mit Hanwha Life. Das Team zählt zu den Top-Favoriten.",
                "Seine Duelle mit den chinesischen Toplanern wie <strong>Bin</strong> gehören zu den Highlights des Turniers.",
            ]),
            ("Der Unterschied auf der Lane", [
                "Zeus kann ein Matchup auf der Toplane im Alleingang <strong>entscheiden</strong>. Seine Dominanz gibt Hanwha Life eine stabile Basis.",
                "In engen Serien ist seine Fähigkeit, den Unterschied zu machen, von unschätzbarem <strong>Wert</strong>.",
            ]),
        ]),
        ("Seine Signature-Champions", [
            ("Carry-Picks mit Biss", [
                "Zeus ist für aggressive <strong>Carry-Picks</strong> wie Gnar, Aatrox oder Camille bekannt. Mit ihnen dominiert er die Lane von der ersten Minute an.",
                "Seine <strong>Aggressivität</strong> macht ihn zu einem ständigen Bedrohungsfaktor für die Gegner.",
            ]),
            ("Flexibilität für das Team", [
                "Trotz seines Carry-Stils spielt Zeus auch <strong>Tank-Champions</strong>, wenn es das Team verlangt. Diese Flexibilität ist ein großer Vorteil.",
                "Genau diese <strong>Anpassungsfähigkeit</strong> macht ihn zu einem der komplettesten Toplaner der Welt.",
            ]),
        ]),
     ]),
]


# ---------------------------------------------------------------------------
# Hubs (reconstruits depuis les pages publiées)
# ---------------------------------------------------------------------------
def save(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def rebuild_teams_hub(team_pages):
    sections = []
    for region in REGION_ORDER:
        tiles = []
        for t in team_pages:
            if t["region"] != region:
                continue
            tiles.append(
                f'<a class="team-tile" href="/{t["slug"]}/"><img src="{t["logo"]}" alt="{t["name"]}" loading="lazy">'
                f'<span><span class="tt-name">{t["name"]}</span><br><span class="tt-region">{t["seed"]}</span></span></a>'
            )
        if tiles:
            sections.append(f'<div class="team-section-title">{REGION_LABELS[region]}</div>'
                            f'<div class="teams-grid">{"".join(tiles)}</div>')
    body = ('<p>Die <strong>19 Teams der Worlds 2026</strong>, von den Favoriten des Swiss Stage bis zu den '
            'Formationen aus dem Play-in. Klicke auf ein Team für Historie und Aussichten.</p>' + "".join(sections))
    return {
        "slug": "teams", "type": "hub", "silo": "teams", "lang": "de",
        "title": "Teams der Worlds 2026 — League of Legends",
        "meta_title": "Teams der Worlds LoL 2026 | esport-lol",
        "meta_description": "Alle 19 Teams der Worlds League of Legends 2026: Kader, Historie und Aussichten. Von Südkorea bis Brasilien.",
        "h1": "Teams der Worlds 2026",
        "intro": '<p class="lead">Die <strong>19 Teams der Worlds 2026</strong>: Kader, Historie und Aussichten der Teilnehmer.</p>',
        "body": body,
        "related": [
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
            {"slug": "spieler", "anchor": "Spieler der Worlds"},
        ],
        "date_modified": "2026-10-29", "date_published": "2026-10-28",
    }


def rebuild_spieler_hub(player_pages):
    tiles = []
    for p in sorted(player_pages, key=lambda x: x["pseudo"]):
        tiles.append(
            f'<a class="player-tile" href="/{p["slug"]}/"><img src="{p["photo"]}" '
            f'alt="{p["pseudo"]}, {p["role"]} von {p["team_name"]} — Worlds 2026" loading="lazy">'
            f'<span class="pt-name">{p["pseudo"]}</span>'
            f'<span class="pt-meta">{p["role"]} · {p["team_name"]}</span></a>'
        )
    body = ('<p>Die <strong>Spielerprofile</strong> der Worlds 2026: Profil, Erfolge, Spielstil und Rolle im Team.</p>'
            + f'<div class="players-grid">{"".join(tiles)}</div>')
    return {
        "slug": "spieler", "type": "hub", "silo": "teams", "lang": "de",
        "title": "Spieler der Worlds 2026 — League of Legends",
        "meta_title": "Spieler der Worlds LoL 2026 | esport-lol",
        "meta_description": "Spielerprofile der Worlds League of Legends 2026: Profil, Erfolge und Spielstil der Stars des Turniers.",
        "h1": "Spieler der Worlds 2026",
        "intro": '<p class="lead">Die <strong>Spieler der Worlds 2026</strong>: Profil, Erfolge und Spielstil der Stars.</p>',
        "body": body,
        "related": [
            {"slug": "teams", "anchor": "Alle Teams der Worlds"},
            {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
            {"slug": "ergebnisse", "anchor": "Ergebnisse der Worlds"},
        ],
        "date_modified": "2026-10-29", "date_published": "2026-10-29",
    }


def update_nav_de():
    nav = json.load(open(NAV_DE, encoding="utf-8"))
    for silo in nav.get("silos", []):
        if silo.get("slug") == "teams":
            silo["hub_label"] = "Alle Teams"
            if not any(p.get("slug") == "spieler" for p in silo.get("pages", [])):
                silo.setdefault("pages", []).append({"label": "Spieler", "slug": "spieler"})
    save(NAV_DE, nav)


def main():
    team_pages = [build_team_page(*t) for t in TEAMS]
    player_pages = [build_player_page(*p) for p in PLAYERS]

    for p in team_pages + player_pages:
        save(os.path.join(CONTENT, p["slug"] + ".json"), p)
    print(f"✓ {len(team_pages)} équipes + {len(player_pages)} joueurs écrits dans content/")

    save(os.path.join(CONTENT, "teams.json"), rebuild_teams_hub(team_pages))
    save(os.path.join(CONTENT, "spieler.json"), rebuild_spieler_hub(player_pages))
    print("✓ hubs teams/spieler reconstruits")

    update_nav_de()
    print("✓ nav_de.json mis à jour")


if __name__ == "__main__":
    main()
