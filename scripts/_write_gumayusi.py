#!/usr/bin/env python3
"""Rédige content/joueur-gumayusi.json (fiche joueur annuaire, Worlds 2026)."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
SLUG = "joueur-gumayusi"
PSEUDO = "Gumayusi"
ROLE = "ADC"
COUNTRY = "Corée du Sud"
TEAM = "Hanwha Life Esports"
TEAM_SLUG = "equipe-hanwha-life-esports"
TEAM_CODE = "HLE"
PHOTO = "/assets/img/players/gumayusi.webp"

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

body = hero

# ---------------------------------------------------------------- Profil
body += "<h2>Profil de Gumayusi</h2>"

body += "<h3>Le tireur de Hanwha Life Esports</h3>"
body += (
    f"<p>Gumayusi occupe le poste d'<strong>{ROLE}</strong> chez "
    f'<a href="/{TEAM_SLUG}/">{TEAM}</a>, l\'un des effectifs les plus ambitieux de la scène '
    "coréenne. Il est l'un des rares tireurs à avoir soulevé le trophée mondial à deux reprises.</p>"
)
body += (
    "Son nom complet est Lee Min-hyung. Il est le frère cadet d'une autre figure connue du circuit "
    "coréen, et il a grandi dans un environnement où le jeu compétitif était <strong>familier</strong> "
    "bien avant son entrée dans le monde professionnel.</p>"
)

body += "<h3>Un double champion du monde</h3>"
body += (
    "Gumayusi a été sacré <strong>champion du monde en 2023</strong> puis en 2024, les deux fois sous "
    "les couleurs de T1. Ces deux titres consécutifs font de lui une référence au poste de tireur.</p>"
)
body += (
    "Peu d'ADC peuvent afficher une telle régularité au plus haut niveau. Ses performances en "
    "<strong>finale</strong> mondiale ont été décisives dans les deux campagnes victorieuses de sa "
    "formation d'alors.</p>"
)

body += "<h3>Une progression constante depuis les divisions inférieures</h3>"
body += (
    "Avant d'atteindre le sommet, Gumayusi a fait ses classes dans les structures de formation de T1. "
    "Ce parcours lent lui a permis de construire des bases techniques <strong>solides</strong>."
)
body += (
    "Son ascension s'est faite par étapes, sans raccourci. Chaque saison a ajouté une <strong>corde</strong> "
    "à son arc, jusqu'au statut de titulaire indiscutable puis de champion du monde.</p>"
)

# ------------------------------------------------------- Style de jeu
body += "<h2>Son style de jeu</h2>"

body += "<h3>Un tireur agressif mais méthodique</h3>"
body += (
    "Gumayusi se distingue par un style <strong>offensif</strong> assumé, sans tomber dans "
    "l'imprudence gratuite. Il cherche systématiquement à créer un avantage en lane plutôt que de subir."
)
body += (
    "Sa gestion des échanges de sorts lui permet de gagner des duels que beaucoup d'ADC "
    "<strong>éviteraient</strong>. Cette prise de risque calculée est devenue sa signature.</p>"
)

body += "<h3>Une lecture du teamfight de haut niveau</h3>"
body += (
    "En combat d'équipe, Gumayusi privilégie le <strong>placement</strong> à la recherche de dégâts "
    "bruts. Il reste en retrait tant que les menaces adverses n'ont pas été consommées."
)
body += (
    "Ce sang-froid lui permet de rester en vie lors des séries longues, où la moindre mort se paie "
    "cash. Son <strong>positionnement</strong> est régulièrement cité comme un modèle à suivre.</p>"
)

body += "<h3>Le duo botlane comme moteur de la draft</h3>"
body += (
    "Gumayusi s'appuie fortement sur la synergie avec son <strong>support</strong>, qui conditionne "
    "la plupart de ses picks. Les compositions de son équipe tournent souvent autour de cette botlane."
)
body += (
    "Cette dépendance assumée n'est pas une faiblesse : elle donne à son staff une <strong>base</strong> "
    "claire pour construire les drafts. Les adversaires, eux, doivent prévoir un plan spécifique.</p>"
)

# ---------------------------------------------------------- Carrière
body += "<h2>Sa carrière</h2>"

body += "<h3>Les débuts et la formation chez T1</h3>"
body += (
    "Formé dans l'académie de <strong>T1</strong>, Gumayusi a longtemps été présenté comme le futur "
    "tireur du club le plus titré de l'histoire du jeu. La comparaison était lourde à porter."
)
body += (
    "Il a su transformer cette pression en moteur. Sa patience pendant les saisons de réserve a "
    "forgé un <strong>caractère</strong> compétitif qui transparaît encore aujourd'hui dans son jeu.</p>"
)

body += "<h3>Deux titres mondiaux consécutifs</h3>"
body += (
    "La consécration arrive avec les Worlds <strong>2023</strong>, puis se répète en 2024. Deux "
    "finales mondiales, deux victoires, un palmarès que peu de tireurs peuvent revendiquer."
)
body += (
    "Ces campagnes ont installé Gumayusi parmi les meilleurs ADC de sa <strong>génération</strong>. "
    "Il a su rester performant malgré les changements de méta entre les deux saisons.</p>"
)

body += "<h3>Le nouveau chapitre avec Hanwha Life Esports</h3>"
body += (
    f"Après ses années chez T1, Gumayusi rejoint <strong>{TEAM}</strong>. Un changement de structure "
    "qui relance l'intérêt autour de son profil et de son adaptation."
)
body += (
    "Ce transfert s'inscrit dans une ambition claire : viser un troisième titre mondial dans un "
    "environnement <strong>différent</strong>. La fiche de sa nouvelle formation est disponible sur "
    f'<a href="/{TEAM_SLUG}/">la page dédiée à {TEAM}</a>.</p>'
)

# -------------------------------------------------- Aux Worlds 2026
body += "<h2>Gumayusi aux Worlds 2026</h2>"

body += "<h3>Un statut de favori au poste d'ADC</h3>"
body += (
    f"Avec {TEAM}, Gumayusi aborde les Worlds 2026 avec un statut de <strong>favori</strong> crédible. "
    "Son expérience des finales mondiales pèse lourd dans les pronostics."
)
body += (
    "L'enjeu est simple : devenir triple champion du monde. Cet objectif reste rare dans l'histoire "
    "de la compétition et place le tireur dans une catégorie à part.</p>"
)

body += "<h3>Le facteur expérience dans les séries décisives</h3>"
body += (
    "Dans les formats au meilleur des cinq manches, Gumayusi sait gérer la <strong>pression</strong>. "
    "Il a déjà disputé et gagné des finales mondiales sur la plus grande scène."
)
body += (
    "Cette expérience se traduit par des choix plus sobres en fin de série. Il est l'un des noms "
    "cités parmi les <a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a>.</p>"
)

body += "<h3>Les duels directs face aux autres tireurs</h3>"
body += (
    "Sur la route du titre, Gumayusi croisera d'autres grands <strong>ADC</strong> du tournoi, "
    "notamment les tireurs des formations chinoises. Ces face-à-face pèseront dans chaque série."
)
body += (
    "Un seul teamfight mal négocié peut faire basculer une manche. Son <strong>expérience</strong> "
    "reste son meilleur atout dans ces rendez-vous à fort enjeu.</p>"
)

# --------------------------------------------- Champions signature
body += "<h2>Champions signature</h2>"

body += "<h3>Caitlyn, son champion emblématique</h3>"
body += (
    "Caitlyn est le champion le plus associé à Gumayusi, avec son <strong>portée</strong> initiale "
    "qui colle à son style offensif en lane. Il l'utilise pour imposer un contrôle de vague."
)
body += (
    "Sa maîtrise des <strong>pièges</strong> de la tireuse lui permet de sécuriser la botlane des "
    "le début de partie. C'est un pick qui revient régulièrement sous sa main.</p>"
)

body += "<h3>Jinx et Aphelios</h3>"
body += (
    "Jinx complète son répertoire avec un profil de <strong>teamfight</strong> pur, où ses "
    "réinitialisations passives peuvent nettoyer un combat. Aphelios lui offre une option plus technique."
)
body += (
    "Cette combinaison de picks couvre deux registres très <strong>différents</strong>. Elle donne à "
    "son équipe une vraie souplesse au moment de la draft.</p>"
)

body += "<h3>Kai'Sa, l'option polyvalente</h3>"
body += (
    "Kai'Sa figure parmi les champions régulièrement joués par Gumayusi. Sa capacité à passer d'un "
    "style <strong>assassin</strong> à un style de dégâts continus en fait une réponse polyvalente."
)
body += (
    "L'ensemble de ces profils est consultable dans le "
    '<a href="/joueurs/">hub des joueurs des Worlds 2026</a>. Sa <strong>profondeur</strong> de '
    "répertoire reste l'un de ses avantages les plus cités par les analystes.</p>"
)

page = {
    "slug": SLUG,
    "type": "article",
    "silo": "equipes",
    "pseudo": PSEUDO,
    "role": ROLE,
    "country": COUNTRY,
    "team_code": TEAM_CODE,
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": f"{PSEUDO} — Joueur League of Legends ({TEAM})",
    "meta_title": f"{PSEUDO} : {ROLE} de {TEAM} | esport-lol",
    "meta_description": (
        "Gumayusi, ADC de Hanwha Life Esports et double champion du monde 2023-2024. "
        "Profil, palmarès, style de jeu et rôle aux Worlds 2026."
    ),
    "h1": PSEUDO,
    "_keyword": PSEUDO,
    "intro": (
        f'<p class="lead">{PSEUDO} est l\'<strong>{ROLE}</strong> de {TEAM} et double champion du '
        "monde (2023, 2024). Profil, palmarès et rôle aux Worlds 2026.</p>"
    ),
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": f"Fiche équipe {TEAM}"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-10-30",
    "date_published": "2026-10-30",
    "photo": PHOTO,
}

path = os.path.join(ROOT, "content", SLUG + ".json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

print("meta_title len", len(page["meta_title"]))
print("meta_description len", len(page["meta_description"]))
print("écrit", path)
