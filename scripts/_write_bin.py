#!/usr/bin/env python3
"""Rédige la fiche joueur Bin (content/joueur-bin.json) — Worlds LoL 2026."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PHOTO = "/assets/img/players/bin.webp"
PSEUDO = "Bin"
ROLE = "Toplane"
TEAM = "Bilibili Gaming"
TEAM_SLUG = "equipe-bilibili-gaming"
COUNTRY = "Chine"

hero = (
    '<div class="player-hero">'
    f'<img class="player-photo" src="{PHOTO}" '
    f'alt="{PSEUDO}, {ROLE} de {TEAM} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    f'<span class="player-name">{PSEUDO}</span>'
    '<ul class="player-facts">'
    f'<li><span>Rôle</span>{ROLE}</li>'
    f'<li><span>Équipe</span><a href="/{TEAM_SLUG}/">{TEAM}</a></li>'
    f'<li><span>Pays</span>{COUNTRY}</li>'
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

body += h2("Profil de Bin", [
    ("Le toplaner vedette de Bilibili Gaming", [
        f'Bin occupe la <strong>toplane</strong> de {TEAM}, deuxième seed de la LPL aux '
        'Worlds 2026. Il partage le vestiaire avec Knight, un autre pilier du projet chinois.',
        'Dans un roster construit pour gagner <strong>immédiatement</strong>, il incarne la '
        'voie du haut offensive, celle qui casse les plans adverses dès la phase de lane.',
    ]),
    ("Un nom installé au sommet", [
        'Bin s\'est fait connaître comme l\'un des <strong>toplaners</strong> les plus '
        'entreprenants de la scène chinoise, réputé pour chercher le duel plutôt que la '
        'passivité.',
        'Son parcours l\'a mené jusqu\'en <strong>finale des Worlds</strong> à deux reprises, '
        'ce qui le place parmi les joueurs chinois les plus expérimentés sur la scène mondiale.',
    ]),
])

body += h2("Son style de jeu", [
    ("Une toplane qui prend l'initiative", [
        'Bin joue rarement pour <strong>survivre</strong> en lane. Il cherche à créer un '
        'avantage concret, que ce soit par un échange favorable ou par une pression constante '
        'sur la tour.',
        'Cette agressivité contrôlée lui permet de libérer de l\'<strong>espace</strong> pour '
        'son jungler, qui gagne une priorité précieuse sur le haut de la carte.',
    ]),
    ("Des initiations décisives", [
        'Sa qualité première reste l\'<strong>initiation</strong>. Bin sait ouvrir un combat '
        'd\'équipe au moment où l\'adversaire est mal aligné, sans attendre une opportunité '
        'parfaite.',
        f'Chez {TEAM}, ce réflexe sert directement les compositions de <strong>combat</strong> '
        'du staff, qui s\'appuient souvent sur sa capacité à engager en premier.',
    ]),
    ("Un tempérament de duelliste", [
        'Face aux meilleurs toplaners du monde, Bin ne recule pas sur les <strong>matchups</strong> '
        'difficiles. Il défend ses picks avec une confiance qui force l\'adversaire à jouer '
        'prudemment.',
        'Ce trait de caractère a un coût : il peut exposer son équipe sur des <strong>dives</strong> '
        'mal préparées. C\'est le revers assumé d\'un joueur qui veut dicter le rythme.',
    ]),
])

body += h2("Sa carrière", [
    ("Les débuts en LPL", [
        'Bin fait ses classes dans la <strong>LPL</strong>, la ligue chinoise réputée pour '
        'son niveau mécanique élevé et son rythme de jeu agressif.',
        'Cette école l\'a formé à des <strong>duels</strong> quotidiens contre des toplaners '
        'de très haut niveau, ce qui explique sa confiance en lane aujourd\'hui.',
    ]),
    ("Deux finales mondiales", [
        'Bin a disputé la finale des <strong>Worlds 2023</strong> puis celle de 2024, deux '
        'rendez-vous au sommet de la scène internationale.',
        'Ces deux parcours lui ont donné une expérience rare des séries à haute <strong>pression</strong>, '
        'un capital que peu de joueurs de sa génération possèdent. Il connaît le rythme '
        'd\'une semaine de finale, les médias et l\'attente qui pèse sur chaque manche.',
    ]),
    ("L'arrivée chez Bilibili Gaming", [
        f'Bin porte désormais les couleurs de <a href="/{TEAM_SLUG}/">{TEAM}</a>, un club '
        'qui vise explicitement le <strong>titre mondial</strong> avec un roster étoffé.',
        'Ce transfert s\'inscrit dans une logique de <strong>recrutement</strong> ambitieuse, '
        'où chaque poste est pensé pour rivaliser avec les meilleures équipes coréennes.',
    ]),
])

body += h2("Bin aux Worlds 2026", [
    ("Un objectif : le titre", [
        'Après deux finales perdues, Bin vise logiquement un <strong>premier titre</strong> '
        'mondial avec Bilibili Gaming. C\'est l\'objectif affiché de tout le roster.',
        f'La formation arrive en <strong>deuxième seed</strong> de la LPL, un statut qui la '
        'place parmi les outsiders sérieux du tournoi.',
    ]),
    ("Les duels de toplane à suivre", [
        'Le poste de <strong>toplane</strong> concentre cette année plusieurs profils '
        'offensifs, dont Zeus et TheShy, deux références mondiales du rôle.',
        'Ces confrontations directes pèseront sur les <strong>drafts</strong> et sur '
        'l\'équilibre des séries à élimination directe, où chaque lane compte.',
    ]),
    ("Son rôle dans le collectif", [
        f'Dans l\'effectif de {TEAM}, Bin apporte la <strong>menace</strong> individuelle '
        'sur une voie que les équipes cherchent souvent à isoler.',
        'Son expérience des grandes <strong>finales</strong> rassure un groupe où plusieurs '
        'joueurs découvrent encore ce niveau de pression.',
    ]),
])

body += h2("Ses champions signature", [
    ("Les bruisers de duel", [
        'Bin s\'illustre sur les <strong>bruisers</strong> de duel, où sa lecture des '
        'échanges courts fait la différence face aux toplaners adverses.',
        'Ces picks lui permettent de prendre l\'<strong>initiative</strong> en lane et de '
        'dicter le tempo d\'une voie réputée isolée du reste de la carte.',
    ]),
    ("Les tanks d'engagement", [
        'Il sait aussi jouer des <strong>tanks</strong> capables d\'absorber l\'engagement '
        'adverse et d\'ouvrir des combats pour ses carrys.',
        'Cette <strong>flexibilité</strong> offre au staff de Bilibili Gaming plusieurs '
        'options de draft sans réduire la menace offensive de l\'équipe.',
    ]),
    ("Le facteur ban", [
        'Sa réputation de <strong>duelliste</strong> pousse parfois les adversaires à '
        'consommer un ban sur un champion de toplane.',
        'Ces ressources détournées profitent directement aux autres <strong>lanes</strong>, '
        'à commencer par le mid de Knight. Le staff peut ainsi orienter son draft vers le '
        'mid ou le bot sans perdre de flexibilité sur le haut.',
    ]),
])

body += h2("Suivre Bin pendant le tournoi", [
    ("Les fiches à consulter", [
        'Pour replacer Bin dans le contexte du tournoi, consultez le portrait des '
        '<a href="/joueurs-a-suivre-worlds-2026/">joueurs à suivre aux Worlds 2026</a>, '
        'qui recense les <strong>profils</strong> majeurs de la compétition.',
        'Le <a href="/joueurs/">hub des joueurs des Worlds</a> regroupe toutes les '
        '<strong>fiches</strong> par équipe et par rôle.',
    ]),
    ("Les repères d'équipe", [
        f'La fiche de <a href="/{TEAM_SLUG}/">Bilibili Gaming</a> détaille l\'effectif '
        'complet, le seed et les <strong>ambitions</strong> du club pour 2026.',
        'Elle permet de comprendre la <strong>rotation</strong> collective dans laquelle '
        's\'insère Bin aux côtés des autres stars du roster.',
    ]),
])

page = {
    "slug": "joueur-bin",
    "type": "article",
    "silo": "equipes",
    "pseudo": PSEUDO,
    "role": ROLE,
    "country": COUNTRY,
    "team_code": "BLG",
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": f"{PSEUDO} — Joueur League of Legends ({TEAM})",
    "meta_title": f"{PSEUDO} : {ROLE.lower()} de {TEAM} | esport-lol",
    "meta_description": (
        "Bin, toplaner de Bilibili Gaming, double finaliste des Worlds (2023, 2024). "
        "Profil, style de jeu et rôle aux Worlds League of Legends 2026."
    ),
    "h1": PSEUDO,
    "intro": (
        '<p class="lead">Bin est le <strong>toplaner</strong> de Bilibili Gaming, finaliste '
        'des Worlds 2023 et 2024. Profil, style de jeu et rôle de Bin aux Worlds 2026.</p>'
    ),
    "_keyword": PSEUDO,
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": "Fiche équipe Bilibili Gaming"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-07",
    "date_published": "2026-11-07",
    "photo": PHOTO,
}

out = os.path.join(CONTENT, "joueur-bin.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

print("✓ écrit", out)
print("meta_title len:", len(page["meta_title"]))
print("meta_description len:", len(page["meta_description"]))
