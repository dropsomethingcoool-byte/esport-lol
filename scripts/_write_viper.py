#!/usr/bin/env python3
"""Rédige la fiche joueur Viper (content/joueur-viper.json) — Worlds LoL 2026."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PHOTO = "/assets/img/players/viper.webp"
TEAM = "Bilibili Gaming"
TEAM_SLUG = "equipe-bilibili-gaming"

hero = (
    '<div class="player-hero">'
    f'<img class="player-photo" src="{PHOTO}" '
    f'alt="Viper, ADC de {TEAM} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    '<span class="player-name">Viper</span>'
    '<ul class="player-facts">'
    '<li><span>Rôle</span>ADC</li>'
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

body += h2("Profil de Viper", [
    ("Le tireur de Bilibili Gaming", [
        f'Viper occupe le poste de <strong>ADC</strong> chez {TEAM}, l\'une des '
        'formations les plus ambitieuses de la scène chinoise.',
        'Le Sud-Coréen s\'est imposé comme une <strong>référence</strong> du poste, '
        'capable de porter une équipe entière sur ses épaules.',
    ]),
    ("Un champion du monde 2021", [
        'Viper a été sacré <strong>champion du monde</strong> en 2021 avec Edward '
        'Gaming, au terme d\'une finale remportée face à DAMWON Gaming.',
        'Ce titre reste la référence de sa carrière et le <strong>repère</strong> '
        'auquel chaque nouvelle campagne est comparée.',
    ]),
])

body += h2("Son style de jeu", [
    ("Une mécanique de haut niveau", [
        'Viper se distingue par une exécution <strong>technique</strong> très propre, '
        'notamment dans les échanges de poke et les repositionnements en combat.',
        'Sa maîtrise des <strong>distances</strong> lui permet de rester hors de portée '
        'adverse tout en infligeant des dégâts constants.',
    ]),
    ("Un facteur X dans chaque série", [
        'Sur les séries serrées, il devient le <strong>facteur X</strong> de son '
        'équipe : il assume les dégâts et les décisions dans les moments décisifs.',
        'Cette capacité à <strong>renverser</strong> un combat mal engagé change le '
        'cours d\'une manche, voire d\'une série entière.',
    ]),
    ("Une lecture de jeu de meneur", [
        'Au-delà de la mécanique, Viper lit la carte avec la <strong>patience</strong> '
        'd\'un joueur qui a déjà gagné au plus haut niveau.',
        'Il accepte de <strong>sacrifier</strong> du farm pour sécuriser un objectif '
        'majeur, un choix rare chez les tireurs de sa génération.',
    ]),
])

body += h2("Sa carrière", [
    ("Les débuts coréens", [
        'Viper s\'est révélé dans la <strong>LCK</strong>, où il a rapidement attiré '
        'l\'attention par sa régularité en lane et son sens du positionnement.',
        'Son passage en Corée lui a donné une <strong>base</strong> technique solide, '
        'reconnaissable encore aujourd\'hui dans son style de jeu.',
    ]),
    ("Le sacre mondial avec EDG", [
        'En 2021, il rejoint Edward Gaming et remporte les <strong>Worlds</strong> dès '
        'sa première campagne avec le club chinois.',
        'Cette finale reste l\'un des <strong>moments</strong> les plus marquants de '
        'l\'histoire récente de la scène LPL.',
    ]),
    ("Le retour en Corée puis la Chine", [
        'Après son titre, Viper a fait un passage en <strong>LCK</strong> avec Hanwha '
        'Life Esports avant de revenir en Chine.',
        'Ce parcours entre deux régions majeures lui a donné une <strong>double '
        'culture</strong> de jeu, précieuse dans les compétitions internationales.',
    ]),
    ("L\'installation chez Bilibili Gaming", [
        f'Aujourd\'hui, il porte les couleurs de <a href="/{TEAM_SLUG}/">{TEAM}</a>, '
        'un club construit pour <strong>gagner</strong> des titres immédiatement.',
        'Son expérience des <strong>finales</strong> mondiales en fait un relais '
        'précieux pour les jeunes joueurs de l\'effectif.',
    ]),
])

body += h2("Viper aux Worlds 2026", [
    ("Un objectif de deuxième titre", [
        'Viper vise un <strong>deuxième</strong> titre mondial, cinq ans après celui '
        'de 2021 avec EDG.',
        'Peu d\'ADC en activité peuvent revendiquer une <strong>expérience</strong> '
        'équivalente des séries à élimination directe.',
    ]),
    ("La concurrence sur le poste", [
        'Le poste d\'ADC est peut-être le plus <strong>dense</strong> du tournoi, avec '
        'des tireurs de haut niveau dans chaque région.',
        'Chaque confrontation directe pèsera sur les <strong>drafts</strong> et sur '
        'l\'équilibre des compositions.',
    ]),
    ("Le rôle dans l\'effectif", [
        'Dans une équipe très <strong>talentueuse</strong>, Viper apporte la stabilité '
        'offensive et la voix d\'expérience dans les moments chauds.',
        'Sa capacité à rester <strong>lucide</strong> sous pression est un atout que '
        'peu de tireurs peuvent offrir.',
    ]),
    ("Un format sans répit", [
        'Le format suisse impose d\'<strong>enchaîner</strong> les matchs sans longue '
        'préparation, avec des adversaires très différents.',
        'Pour un ADC, cela signifie <strong>s\'adapter</strong> vite à des duels de '
        'lane variés et à des compositions inattendues.',
    ]),
    ("Ce que les fans attendent", [
        'Les supporters de la <strong>LPL</strong> attendent de lui une campagne '
        'solide et une place en phases finales.',
        'Une performance forte confirmerait son <strong>statut</strong> parmi les '
        'meilleurs tireurs de l\'histoire du jeu.',
    ]),
    ("Les duels de lane à surveiller", [
        'Face aux supports les plus agressifs du tournoi, Viper devra '
        '<strong>gérer</strong> des lanes sous pression permanente dès les '
        'premières minutes.',
        'Sa capacité à jouer <strong>propre</strong> sans assistance du jungler '
        'détermine souvent la marge de manœuvre de son équipe.',
    ]),
])

body += h2("Ses champions signature", [
    ("Les tireurs à forte portée", [
        'Viper est réputé pour son jeu sur les <strong>tireurs</strong> à longue '
        'portée, où sa gestion des distances fait la différence.',
        'Ces champions lui permettent de rester <strong>sûr</strong> en combat tout '
        'en infligeant des dégâts continus.',
    ]),
    ("Les hypercarry de fin de partie", [
        'Il excelle également sur les <strong>hypercarry</strong>, qu\'il fait monter '
        'en puissance jusqu\'à devenir inarrêtable.',
        'Cette <strong>patience</strong> dans le scaling explique sa régularité sur '
        'les longues parties.',
    ]),
    ("Le facteur ban", [
        'Sa menace individuelle pousse souvent les <strong>adversaires</strong> à '
        'détourner un ban vers le poste d\'ADC.',
        'Ces ressources économisées profitent aux autres <strong>lanes</strong> de '
        f'{TEAM} et à la construction des compositions.',
    ]),
])

body += h2("Suivre Viper pendant le tournoi", [
    ("Les fiches à consulter", [
        'Pour replacer Viper dans le contexte du tournoi, consultez '
        '<a href="/joueurs-a-suivre-worlds-2026/">le portrait des joueurs à suivre '
        'aux Worlds 2026</a> et leurs <strong>duels</strong> attendus.',
        'Le <a href="/joueurs/">hub des fiches joueurs</a> réunit tous les profils '
        'engagés, classés par <strong>équipe</strong> et par rôle.',
    ]),
    ("Les repères d\'équipe", [
        'La fiche de sa formation détaille l\'effectif complet et les '
        '<strong>ambitions</strong> du club pour la compétition.',
        'Elle permet de replacer son rôle dans une <strong>rotation</strong> '
        'collective construite autour de plusieurs stars.',
    ]),
])

page = {
    "slug": "joueur-viper",
    "type": "article",
    "silo": "equipes",
    "pseudo": "Viper",
    "role": "ADC",
    "country": "Corée du Sud",
    "team_code": "BLG",
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": "Viper — Joueur League of Legends (Bilibili Gaming)",
    "meta_title": "Viper : ADC de BLG | esport-lol",
    "meta_description": (
        "Viper, ADC de Bilibili Gaming, champion du monde 2021 avec Edward Gaming. "
        "Profil, style de jeu et rôle aux Worlds LoL 2026."
    ),
    "h1": "Viper",
    "intro": (
        '<p class="lead">Viper est le <strong>tireur</strong> de Bilibili Gaming et '
        'champion du monde 2021 avec Edward Gaming. Profil, palmarès et rôle de '
        'Viper aux Worlds 2026.</p>'
    ),
    "_keyword": "Viper",
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": "Fiche équipe Bilibili Gaming"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-06",
    "date_published": "2026-11-06",
    "photo": PHOTO,
}

out = os.path.join(CONTENT, "joueur-viper.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("✓ écrit", out)
