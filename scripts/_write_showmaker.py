#!/usr/bin/env python3
"""Rédige content/joueur-showmaker.json (fiche joueur annuaire, Worlds 2026)."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
SLUG = "joueur-showmaker"
PSEUDO = "ShowMaker"
ROLE = "Midlane"
COUNTRY = "Corée du Sud"
TEAM = "Dplus Kia"
TEAM_SLUG = "equipe-dplus-kia"
TEAM_CODE = "DK"
PHOTO = "/assets/img/players/showmaker.webp"
DATE = "2026-11-02"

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
body += "<h2>Profil de ShowMaker</h2>"

body += "<h3>Le midlaner de Dplus Kia, champion du monde 2020</h3>"
body += (
    f"<p>ShowMaker occupe le poste de <strong>midlane</strong> chez "
    f'<a href="/{TEAM_SLUG}/">{TEAM}</a>, la structure coréenne qu\'il a portée vers le titre '
    "mondial. Il est l'un des rares midlaners à avoir soulevé le trophée avec la même organisation "
    "sous deux noms différents.</p>"
)
body += (
    "<p>Son nom complet est Heo Su. Il arrive sur la scène professionnelle à la fin des années 2010 "
    "et s'impose très vite comme un <strong>talent</strong> brut de la LCK, avant même sa première "
    "saison complète en équipe première.</p>"
)

body += "<h3>Un nom devenu indissociable de son club</h3>"
body += (
    f"<p>ShowMaker est l'un des rares joueurs de haut niveau à avoir fait toute sa carrière chez un seul "
    f"<strong>club</strong>. Cette fidélité rare lui a permis de devenir l'un des visages de {TEAM} "
    "en Corée du Sud.</p>"
)
body += (
    "<p>Ce parcours continu lui donne une <strong>connaissance</strong> intime de la structure, de son "
    "staff et de ses méthodes d'entraînement. Peu de midlaners peuvent revendiquer une telle "
    "continuité sur la scène internationale.</p>"
)

# ------------------------------------------------------- Style de jeu
body += "<h2>Son style de jeu</h2>"

body += "<h3>Une mécanique et une lecture de lane très sûres</h3>"
body += (
    "<p>ShowMaker se distingue par la <strong>précision</strong> de ses échanges en lane. Il gère les "
    "trades avec un sang-froid qui lui permet de rester en avance sur son vis-à-vis direct."
    "</p>"
)
body += (
    "<p>Sa lecture des <strong>timings</strong> de rotation est tout aussi remarquable. Il anticipe "
    "souvent les mouvements adverses avant même qu'ils ne soient visibles à l'écran.</p>"
)

body += "<h3>Le roam comme arme collective</h3>"
body += (
    "<p>Plutôt que de chercher uniquement le duel, ShowMaker utilise le <strong>roam</strong> pour "
    "convertir son avantage de lane en pression sur les autres voies. Ce style profite à toute "
    "son équipe.</p>"
)
body += (
    "<p>Ses déplacements latéraux ouvrent des fenêtres de <strong>pick</strong> sur les cibles "
    "isolées. Cette dimension collective explique pourquoi il reste un midlaner très recherché dans "
    "les drafts de contrôle.</p>"
)

body += "<h3>Un répertoire large et adaptable</h3>"
body += (
    "<p>ShowMaker maîtrise aussi bien les <strong>mages</strong> de contrôle que les champions à "
    "forte mobilité. Cette polyvalence complique la préparation des drafts adverses.</p>"
)
body += (
    "<p>Il peut jouer une midlane de <strong>scaling</strong> comme une lane agressive selon le plan "
    "de match. Cette souplesse donne à son staff une vraie marge de manœuvre.</p>"
)

# ---------------------------------------------------------- Carrière
body += "<h2>Sa carrière</h2>"

body += "<h3>Les débuts avec DAMWON Gaming</h3>"
body += (
    "<p>ShowMaker émerge au sein de <strong>DAMWON Gaming</strong>, la structure qui deviendra "
    f"ensuite {TEAM}. Son ascension coïncide avec la montée en puissance de toute la formation "
    "coréenne.</p>"
)
body += (
    "<p>Dès ses premières saisons, il affiche un niveau de <strong>jeu</strong> qui le place parmi les "
    "midlaners les plus prometteurs de la LCK. Le club construit alors son projet autour de lui.</p>"
)

body += "<h3>Le titre mondial de 2020</h3>"
body += (
    "<p>La consécration arrive aux Worlds <strong>2020</strong>, où DAMWON Gaming domine la "
    "compétition de bout en bout. ShowMaker y signe une campagne de très haut niveau au poste de "
    "midlane.</p>"
)
body += (
    "<p>Ce titre installe le joueur parmi les meilleurs du <strong>monde</strong> à son poste. Il "
    "reste à ce jour la référence absolue de son palmarès en carrière.</p>"
)

body += "<h3>La finale perdue de 2021 et les saisons suivantes</h3>"
body += (
    "<p>L'année suivante, la formation retrouve la finale mondiale des Worlds <strong>2021</strong>, "
    "qu'elle perd face à Edward Gaming. Cette défaite reste l'un des épisodes marquants de son "
    "parcours.</p>"
)
body += (
    f"<p>Depuis, ShowMaker n'a jamais quitté le haut du classement coréen. Son expérience accumulée "
    f"avec {TEAM} en fait l'un des <strong>tauliers</strong> de la région.</p>"
)

# -------------------------------------------------- Aux Worlds 2026
body += "<h2>ShowMaker aux Worlds 2026</h2>"

body += "<h3>Le défi d'un fourth seed coréen</h3>"
body += (
    f"<p>Aligné avec {TEAM} aux Worlds 2026, ShowMaker aborde le tournoi dans un rôle de "
    "<strong>outsider</strong> assumé. La quatrième place de la LCK ne lui garantit aucun cadeau "
    "dans le tirage.</p>"
)
body += (
    "<p>Cette position implique de battre des favoris dès la <strong>phase suisse</strong>. Son "
    "expérience des grandes scènes devient alors un atout précieux pour son équipe.</p>"
)

body += "<h3>Le pilier d'expérience de l'effectif</h3>"
body += (
    "<p>ShowMaker est le joueur qui a le plus de vécu international dans l'effectif. Son rôle dépasse "
    "largement le <strong>jeu</strong> : il stabilise le groupe dans les moments de tension.</p>"
)
body += (
    "<p>Dans un format où chaque manche compte, cette <strong>maturité</strong> compétitive peut faire "
    "la différence. Il est l'un des noms à suivre dans la sélection des "
    '<a href="/joueurs-a-suivre-worlds-2026/">joueurs à suivre aux Worlds 2026</a>.</p>'
)

body += "<h3>Les duels de midlane à surveiller</h3>"
body += (
    "<p>La midlane est le poste le plus densément peuplé du tournoi. ShowMaker y croisera des "
    "<strong>adversaires</strong> de très haut niveau, notamment ceux des formations chinoises.</p>"
)
body += (
    "<p>Chaque face-à-face au poste central pèsera lourd dans la <strong>draft</strong> et dans le "
    "rythme de la partie. Sur cette scène, un seul contrôle de vague mal négocié peut suffire.</p>"
)

# --------------------------------------------- Champions signature
body += "<h2>Champions signature</h2>"

body += "<h3>Syndra, le contrôle à distance</h3>"
body += (
    "<p>Syndra est l'un des champions les plus associés à ShowMaker. Sa <strong>portée</strong> et "
    "son burst en font un pick idéal pour son style de contrôle de lane.</p>"
)
body += (
    "<p>Il l'utilise pour imposer une pression constante et punir les <strong>erreurs</strong> de "
    "positionnement. C'est un choix qui revient régulièrement dans les séries décisives.</p>"
)

body += "<h3>Azir et Orianna, les valeurs sûres</h3>"
body += (
    "<p>Azir complète son répertoire avec un profil de <strong>teamfight</strong> à très haute valeur. "
    "Orianna lui offre une option plus défensive, centrée sur le contrôle de zone.</p>"
)
body += (
    "<p>Ces deux mages demandent une maîtrise technique <strong>élevée</strong>, ce qui correspond "
    "bien à son profil. Ils donnent à son équipe une base solide en fin de partie.</p>"
)

body += "<h3>LeBlanc et Akali, la carte de l'agression</h3>"
body += (
    "<p>ShowMaker sait aussi sortir des champions plus <strong>agressifs</strong> comme LeBlanc ou "
    "Akali. Ces picks lui permettent de créer de la pression très tôt dans la partie.</p>"
)
body += (
    "<p>L'ensemble de ces profils est consultable dans le "
    '<a href="/joueurs/">hub des joueurs des Worlds 2026</a>. Sa <strong>profondeur</strong> de '
    "répertoire reste l'un des arguments les plus cités par les analystes.</p>"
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
        "ShowMaker, midlaner de Dplus Kia et champion du monde 2020. Profil, style de jeu, "
        "palmarès et rôle aux Worlds League of Legends 2026."
    ),
    "h1": PSEUDO,
    "_keyword": PSEUDO,
    "intro": (
        f'<p class="lead">{PSEUDO} est le <strong>{ROLE}</strong> de {TEAM} et champion du monde '
        "2020 avec DAMWON Gaming. Profil, palmarès et rôle aux Worlds 2026.</p>"
    ),
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": f"Fiche équipe {TEAM}"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": DATE,
    "date_published": DATE,
    "photo": PHOTO,
}

path = os.path.join(ROOT, "content", SLUG + ".json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

print("meta_title len", len(page["meta_title"]))
print("meta_description len", len(page["meta_description"]))
print("écrit", path)
