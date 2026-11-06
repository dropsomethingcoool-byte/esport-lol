#!/usr/bin/env python3
"""Rédige la fiche joueur Zeus (content/joueur-zeus.json) — Worlds LoL 2026."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PHOTO = "/assets/img/players/zeus.webp"
TEAM = "Hanwha Life Esports"
TEAM_SLUG = "equipe-hanwha-life-esports"

hero = (
    '<div class="player-hero">'
    f'<img class="player-photo" src="{PHOTO}" '
    f'alt="Zeus, Toplane de {TEAM} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    '<span class="player-name">Zeus</span>'
    '<ul class="player-facts">'
    '<li><span>Rôle</span>Toplane</li>'
    f'<li><span>Équipe</span><a href="/{TEAM_SLUG}/">{TEAM}</a></li>'
    '<li><span>Pays</span>Corée du Sud</li>'
    '</ul></div></div>'
)


def h2(title, h3s):
    out = f"<h2>{title}</h2>"
    for t, ps in h3s:
        out += f"<h3>{t}</h3>"
        for p in ps:
            out += f"<p>{p}</p>"
    return out


body = hero

body += h2("Profil de Zeus", [
    ("Le toplaner star de Hanwha Life Esports", [
        f'Zeus évolue au poste de <strong>toplane</strong> chez {TEAM}, champion MSI 2026. '
        'Le Sud-Coréen est l\'un des joueurs les plus complets du monde à son poste.',
        'Sa réputation dépasse largement la <strong>LCK</strong> : les analystes le citent '
        'comme une référence mécanique, capable de gagner une lane seul ou de tenir '
        'sous pression.',
    ]),
    ("Un double champion du monde", [
        'Zeus compte deux titres de <strong>champion du monde</strong>, remportés en 2023 '
        'puis en 2024 avec T1. Peu de toplaners peuvent aligner un palmarès aussi dense.',
        'Il a été élu <strong>MVP de la finale 2023</strong>, une distinction rare pour '
        'un joueur de la voie du haut sur la scène mondiale.',
    ]),
])

body += h2("Son style de jeu", [
    ("Un toplaner qui domine par le détail", [
        'Zeus se distingue par une gestion de lane <strong>chirurgicale</strong>. '
        'Ses échanges courts, calculés à la seconde, lui permettent de prendre l\'avantage '
        'sans exposition inutile.',
        'Il excelle dans les <strong>matchups</strong> difficiles, où la patience et la '
        'maîtrise des marges comptent davantage que la simple agressivité.',
    ]),
    ("Un atout majeur en teamfight", [
        'En phase de groupe, Zeus apporte un <strong>impact</strong> constant. Ses prises '
        'de position en flanc transforment les combats d\'équipe en embuscades.',
        'Cette capacité à créer des <strong>ouvertures</strong> sans gaspiller ses sorts '
        'clés explique sa régularité sur les longues séries.',
    ]),
    ("Une polyvalence rare", [
        'Son pool de champions couvre aussi bien les <strong>bruisers</strong> que les '
        'tanks et les picks de niche. Cette diversité complique la préparation adverse.',
        'Dans le draft, disposer d\'un toplaner aussi <strong>flexible</strong> permet à '
        f'{TEAM} de construire ses compositions avec beaucoup de liberté.',
    ]),
])

body += h2("Sa carrière", [
    ("L'ascension chez T1", [
        'Formé dans l\'académie de <strong>T1</strong>, Zeus rejoint l\'équipe première en '
        '2021. Il s\'impose rapidement comme titulaire malgré une concurrence interne féroce.',
        'Sa progression est <strong>linéaire et rapide</strong> : en deux saisons, il passe '
        'de jeune espoir à pilier d\'une équipe candidate au titre mondial.',
    ]),
    ("Les sacres de 2023 et 2024", [
        'Le titre de <strong>2023</strong> reste son sommet personnel, avec un MVP de '
        'finale décroché face à la meilleure opposition possible.',
        'En <strong>2024</strong>, il confirme et devient l\'un des rares joueurs titrés '
        'deux années consécutives. Ce doublé l\'installe parmi les légendes de son poste.',
    ]),
    ("Le nouveau chapitre coréen", [
        f'Après T1, Zeus rejoint <a href="/{TEAM_SLUG}/">{TEAM}</a>, un projet ambitieux '
        f'bâti autour du <strong>titre MSI 2026</strong>. Le club vise ouvertement le sacre mondial.',
        'Ce transfert illustre la confiance qu\'il inspire : les structures les plus '
        'ambitieuses du circuit s\'arrachent ce <strong>profil</strong> de toplaner.',
    ]),
    ("Un joueur façonné par la pression", [
        'Chez T1, Zeus a grandi dans une structure où chaque <strong>erreur</strong> est '
        'disséquée publiquement. Ce contexte a durci son mental plus vite que la moyenne.',
        'Il aborde désormais les grandes <strong>compétitions</strong> avec le calme d\'un '
        'vétéran, alors qu\'il n\'a pas encore trente ans.',
    ]),
])

body += h2("Zeus aux Worlds 2026", [
    ("Un objectif clair", [
        f'Avec {TEAM}, Zeus vise un <strong>troisième titre mondial</strong>. Aucune '
        'autre ambition ne suffit pour un joueur déjà double champion.',
        'Les Worlds 2026 réunissent les meilleures formations de <strong>LCK</strong>, LPL '
        'et LEC : la concurrence y sera plus dense que jamais.',
    ]),
    ("Les duels à surveiller", [
        'Sur la toplane, il croisera d\'autres <strong>spécialistes</strong> du poste, '
        'dont Bin ou TheShy, qui partagent sa lecture fine du jeu.',
        'Ces confrontations directes pèseront lourd sur les <strong>drafts</strong> et '
        'l\'équilibre des séries à élimination directe.',
    ]),
    ("Le rôle de leader", [
        'Dans un effectif très talentueux, Zeus apporte son <strong>expérience</strong> '
        'des finales internationales et des séries à haute pression.',
        'Sa capacité à rester <strong>solide</strong> quand la série se tend est un atout '
        'que peu de joueurs peuvent offrir à ce niveau.',
    ]),
    ("Une suite à suivre", [
        'Les observateurs attendent de lui une saison <strong>régulière</strong>, sans '
        'baisse de niveau sur les longues phases à élimination.',
        'Avec les autres joueurs de <strong>sa génération</strong>, il participe à la '
        'relève des grands noms du poste sur la scène internationale.',
    ]),
    ("L'enjeu du format suisse", [
        'Le format suisse laisse peu de place à l\'<strong>erreur</strong> : chaque '
        'défaite rapproche d\'une élimination prématurée.',
        'Pour un toplaner, cela signifie <strong>enchaîner</strong> des matchups variés '
        'sans pouvoir préparer longuement chaque adversaire.',
    ]),
    ("Ce que les fans attendent", [
        'Les supporters de la <strong>LCK</strong> attendent de Zeus un nouveau titre, '
        'trois ans après son premier sacre mondial.',
        'Une performance forte renforcerait encore son <strong>statut</strong> parmi les '
        'meilleurs toplaners de l\'histoire du jeu.',
    ]),
])

body += h2("Ses champions signature", [
    ("Les bruisers qui font sa réputation", [
        'Zeus s\'illustre sur les <strong>bruisers</strong> du jeu, où sa maîtrise des '
        'temps d\'échange fait la différence en lane.',
        'Ces picks lui permettent de prendre l\'<strong>initiative</strong> et de dicter le '
        'tempo de la partie depuis une voie réputée isolée.',
    ]),
    ("Les tanks et picks de contrôle", [
        'Il sait tout autant jouer des <strong>tanks</strong> capables d\'absorber '
        'l\'engagement adverse et de protéger ses tireurs.',
        'Cette <strong>flexibilité</strong> offre à son coach plusieurs options de draft '
        'sans réduire la menace offensive de l\'équipe.',
    ]),
    ("Le facteur ban", [
        'Sa <strong>menace</strong> individuelle contraint souvent les adversaires à '
        'utiliser un ban sur un champion de toplane.',
        'Ces ressources détournées profitent directement aux autres <strong>lanes</strong> '
        f'et à la construction des compositions de {TEAM}.',
    ]),
])

body += h2("Suivre Zeus pendant le tournoi", [
    ("Les fiches à consulter", [
        'Pour suivre son parcours et celui de ses adversaires, consultez '
        '<a href="/joueurs-a-suivre-worlds-2026/">le portrait des joueurs à suivre aux '
        'Worlds 2026</a> et leurs principaux <strong>duels</strong> annoncés.',
        'Le hub centralise aussi les <a href="/joueurs/">fiches de tous les joueurs</a> '
        'engagés, classées par <strong>équipe</strong> et par rôle.',
    ]),
    ("Les repères d\'équipe", [
        'La fiche de son équipe détaille l\'effectif complet, le seed et les '
        '<strong>ambitions</strong> du club pour la compétition.',
        'Elle permet de replacer Zeus dans une <strong>rotation</strong> collective '
        'construite autour de plusieurs stars internationales.',
    ]),
])

page = {
    "slug": "joueur-zeus",
    "type": "article",
    "silo": "equipes",
    "pseudo": "Zeus",
    "role": "Toplane",
    "country": "Corée du Sud",
    "team_code": "HLE",
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": "Zeus — Joueur League of Legends (Hanwha Life Esports)",
    "meta_title": "Zeus : toplaner de HLE | esport-lol",
    "meta_description": (
        "Zeus, toplaner de Hanwha Life Esports, double champion du monde (2023, 2024) "
        "et MVP de la finale 2023. Profil et rôle aux Worlds LoL 2026."
    ),
    "h1": "Zeus",
    "intro": (
        '<p class="lead">Zeus est le <strong>toplaner</strong> de Hanwha Life Esports, '
        'double champion du monde avec T1 en 2023 et 2024. Profil, palmarès et rôle de '
        'Zeus aux Worlds 2026.</p>'
    ),
    "_keyword": "Zeus",
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": "Fiche équipe Hanwha Life Esports"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-10-29",
    "date_published": "2026-10-29",
    "photo": PHOTO,
}

out = os.path.join(CONTENT, "joueur-zeus.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("✓ écrit", out)
