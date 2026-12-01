#!/usr/bin/env python3
"""Génère content/joueur-brokenblade.json (fiche joueur annuaire, silo equipes)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PSEUDO = "BrokenBlade"
ROLE = "Toplane"
COUNTRY = "Allemagne"
TEAM = "G2 Esports"
TEAM_SLUG = "equipe-g2-esports"
PHOTO = "/assets/img/players/brokenblade.webp"

hero = (
    '<div class="player-hero">'
    f'<img class="player-photo" src="{PHOTO}" alt="{PSEUDO}, {ROLE} de {TEAM} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    f'<span class="player-name">{PSEUDO}</span>'
    '<ul class="player-facts">'
    f'<li><span>Rôle</span>{ROLE}</li>'
    f'<li><span>Équipe</span><a href="/{TEAM_SLUG}/">{TEAM}</a></li>'
    f'<li><span>Pays</span>{COUNTRY}</li>'
    '</ul></div></div>'
)

sections = [
    ("Profil de BrokenBlade", [
        ("Le toplaner allemand de G2 Esports", [
            "BrokenBlade occupe le poste de <strong>toplane</strong> au sein de G2 Esports, l'organisation la plus titrée de l'histoire du LEC. L'Allemand est devenu un titulaire indiscutable de l'équipe samouraï.",
            "Son <strong>parcours</strong> européen, commencé dans les ligues nationales puis poursuivi en LEC, en fait aujourd'hui l'un des visages du top européen.",
        ]),
        ("Un joueur façonné par la scène nord-américaine", [
            "Avant de s'imposer à Berlin, BrokenBlade a fait un passage remarqué en <strong>LCS</strong>, la ligue nord-américaine. Cette expérience lui a apporté une lecture du jeu différente de celle des toplaners formés en Europe.",
            "Ce détour par les États-Unis reste une <strong>singularité</strong> dans son CV. Peu de joueurs allemands ont construit leur carrière des deux côtés de l'Atlantique.",
        ]),
        ("Une installation durable dans l'élite", [
            "Depuis son arrivée chez G2, BrokenBlade enchaîne les <strong>saisons</strong> au plus haut niveau du LEC. Cette longévité le distingue de nombreux toplaners passés rapidement par la ligue.",
            "Il fait partie des figures stables du championnat, aux côtés des autres profils recensés dans le <a href=\"/joueurs/\">annuaire des joueurs des Worlds</a>. Une <strong>régularité</strong> qui explique sa place dans l'effectif.",
        ]),
    ]),
    ("Son style de jeu", [
        ("Une polyvalence rare au poste", [
            "BrokenBlade est réputé pour sa <strong>polyvalence</strong> : il peut jouer des picks de lane dominants comme des champions utilitaires selon le plan de draft de son équipe.",
            "Cette <strong>souplesse</strong> donne à G2 Esports une liberté précieuse en phase de sélection, surtout dans un format où les drafts se répondent en Bo5.",
        ]),
        ("Un toplaner orienté vers l'équipe", [
            "Il n'hésite pas à sacrifier sa <strong>lane</strong> pour aider les rotations collectives et sécuriser les objectifs neutres. Un choix qui colle à l'identité de G2.",
            "Ses <strong>téléportations</strong> et ses rotations précoces vers le botlane créent souvent le premier avantage de son équipe. C'est l'un de ses apports les plus visibles.",
        ]),
        ("Une large gamme de champions", [
            "Sa <strong>champion pool</strong> s'étend des duellistes aux tanks d'engage, ce qui lui permet de s'adapter à presque n'importe quel matchup de la toplane.",
            "Les adversaires ne peuvent pas le cibler par un ban de confort : cette <strong>profondeur</strong> de pool est un avantage stratégique en tournoi international.",
        ]),
        ("La gestion de la pression en sidelane", [
            "Dans les compositions orientées split-push, BrokenBlade prend régulièrement en charge une <strong>sidelane</strong> lointaine. Il fixe alors un adversaire et libère de l'espace pour le reste de son équipe.",
            "Cette mission demande une lecture fine des <strong>timings</strong> de téléportation. Une erreur d'une seconde peut transformer un split en infériorité numérique au Baron.",
        ]),
    ]),
    ("Sa carrière", [
        ("Les débuts européens", [
            "BrokenBlade s'est fait connaître dans les ligues nationales européennes avant d'atteindre la <strong>LEC</strong>. Ce parcours lent lui a permis de mûrir son jeu loin des projecteurs.",
            "Il rejoint ensuite G2 Esports, où il s'installe durablement. La structure berlinoise lui a offert un <strong>cadre</strong> stable pour progresser.",
        ]),
        ("Les titres au sein de G2 Esports", [
            "Avec G2, BrokenBlade a participé aux campagnes de l'équipe en <strong>LEC</strong> et sur la scène internationale. Le club reste une référence en Europe.",
            "Son nom est associé à la génération de G2 qui a dominé la scène européenne ces dernières années. Une <strong>régularité</strong> qui nourrit son statut de cadre.",
        ]),
        ("Le passage par les compétitions internationales", [
            "Les rendez-vous mondiaux ont offert à BrokenBlade l'occasion de se frotter aux <strong>écoles</strong> coréennes et chinoises, réputées pour leur discipline de lane.",
            "Ces confrontations ont façonné son approche du poste, plus prudente sur les <strong>échanges</strong> précoces qu'en LEC. Une évolution visible dans son jeu récent.",
        ]),
    ]),
    ("BrokenBlade aux Worlds 2026", [
        ("Un pilier de la campagne européenne", [
            "Aux Worlds 2026, BrokenBlade est l'un des cadres de G2 Esports. La toplane est souvent une <strong>zone</strong> décisive face aux équipes asiatiques.",
            "Sa capacité à tenir la lane sans aide lui permet de libérer son jungler pour d'autres <strong>priorités</strong> de la carte. Un atout dans le système européen.",
        ]),
        ("Un test face aux meilleurs toplaners du monde", [
            "Le tournoi mondial confronte BrokenBlade aux meilleurs toplaners de la planète. Le <strong>format</strong> suisse puis les séries éliminatoires imposent un niveau de constance élevé sur plusieurs semaines.",
            "Retrouvez le calendrier complet dans le <a href=\"/planning/\">planning des Worlds LoL</a> et suivez sa <strong>progression</strong> face aux standards coréens et chinois. Les Worlds restent l'étalon du poste.",
        ]),
        ("Son rôle dans la dynamique de l'équipe", [
            "BrokenBlade apporte de la <strong>stabilité</strong> à une position souvent exposée aux agressions du jungler adverse. Son expérience donne aussi un point d'ancrage aux plus jeunes de l'effectif.",
            "Il figure parmi les profils à surveiller, aux côtés des autres joueurs listés dans notre sélection des <a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a>. Son <strong>expérience</strong> du haut niveau en fait un des cadres de l'effectif.",
        ]),
    ]),
    ("Champions signature", [
        ("Les duellistes de prédilection", [
            "BrokenBlade se distingue sur les duellistes qui lui permettent de prendre l'<strong>initiative</strong> en lane et de créer de la pression côté top.",
            "Ces picks exploitent sa lecture des <strong>matchups</strong> et sa capacité à convertir un petit avantage en bénéfice collectif.",
        ]),
        ("Les picks utilitaires", [
            "Il sait aussi jouer des champions de contrôle et d'engage, utiles dans les compositions orientées vers le <strong>teamfight</strong>. Une option précieuse quand le plan de draft change.",
            "Cette double casquette explique pourquoi les coachs le considèrent comme un toplaner <strong>fiable</strong> dans n'importe quel système de jeu.",
        ]),
        ("L'adaptation au méta", [
            "Chaque <strong>patch</strong> modifie la hiérarchie des champions de toplane. BrokenBlade suit ces évolutions de près, ce qui lui évite de rester bloqué sur un pool obsolète.",
            "Cette capacité d'adaptation est un <strong>avantage</strong> en tournoi long, où les drafts évoluent au fil des semaines et des séries.",
        ]),
    ]),
]

parts = [hero]
for h2, subs in sections:
    parts.append(f"<h2>{h2}</h2>")
    for h3, paras in subs:
        parts.append(f"<h3>{h3}</h3>")
        for para in paras:
            parts.append(f"<p>{para}</p>")

body = "".join(parts)

page = {
    "slug": "joueur-brokenblade",
    "type": "article",
    "silo": "equipes",
    "pseudo": PSEUDO,
    "role": ROLE,
    "country": COUNTRY,
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "photo": PHOTO,
    "title": "BrokenBlade — Joueur League of Legends (G2 Esports)",
    "meta_title": "BrokenBlade : Toplaner de G2 Esports | esport-lol",
    "meta_description": "BrokenBlade, toplaner allemand de G2 Esports. Profil, style de jeu, carrière et rôle aux Worlds 2026 de League of Legends.",
    "h1": PSEUDO,
    "intro": '<p class="lead">BrokenBlade est le <strong>toplaner</strong> allemand de G2 Esports, réputé pour sa polyvalence. Découvrez son profil, son style de jeu et son rôle aux Worlds 2026.</p>',
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": "Fiche équipe G2 Esports"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-10",
    "date_published": "2026-11-10",
}

with open(os.path.join(CONTENT, "joueur-brokenblade.json"), "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

print("✓ content/joueur-brokenblade.json écrit")
