#!/usr/bin/env python3
"""Génère content/meilleurs-champions-top.json (guide top lane, evergreen).

Usage : python3 scripts/make_meilleurs_champions_top.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "meilleurs-champions-top.json")

KL = "meilleurs champions top lane"

intro = (
    '<p class="lead">Les <strong>meilleurs champions top lane</strong> de League of Legends '
    "se reconnaissent à leur capacité à tenir la voie seule, à contrôler la vague et à peser "
    "en side lane. Ce guide passe en revue les profils les plus solides, leurs forces et la "
    "façon de les jouer selon le patch.</p>"
)

body = ""

# ---------------------------------------------------------------- H2 1
body += "<h2>Qu'est-ce qu'un bon champion top lane</h2>\n"

body += "<h3>La top lane, une voie d'isolement</h3>\n"
body += (
    "<p>La top lane est la voie la plus longue et la plus éloignée de la base. Un joueur y reste "
    "souvent <strong>seul</strong> pendant plusieurs minutes, sans jungler ni support à proximité.</p>\n"
)
body += (
    "<p>Cette solitude implique qu'un champion top doit pouvoir survivre à un <strong>1v1 "
    "prolongé</strong> et gérer seul sa vague, sans dépendre d'un allié pour se sortir d'un mauvais échange.</p>\n"
)

body += "<h3>Les critères qui comptent vraiment</h3>\n"
body += (
    "<p>Un bon top combine trois qualités : une <strong>sustain</strong> suffisante pour rester en lane, "
    "un échange favorable au corps à corps et une échelle qui ne s'effondre pas après vingt minutes.</p>\n"
)
body += (
    "<p>La mobilité pèse aussi lourd : pouvoir se décaler rapidement évite de perdre des <strong>vagues</strong> "
    "entières quand un objectif comme le Héraut apparaît. Pour approfondir, le <a href=\"/tier-list-lol/\">classement "
    "des champions</a> détaille les profils qui profitent le mieux des timings de dragon et de baron.</p>\n"
)

body += "<h3>Le piège du champion « fort en solo queue »</h3>\n"
body += (
    "<p>Un champion dominant en <strong>échange pur</strong> n'est pas forcément le meilleur choix : s'il ne "
    "peut rien faire de son avance, la partie se joue ailleurs.</p>\n"
)
body += (
    "<p>Priorité à un top qui convertit son avantage en <strong>pression de map</strong>, via split push "
    "ou téléportation sur un combat. Consulter la <a href=\"/meilleurs-champions-worlds/\">liste des champions des Worlds</a> aide à "
    "repérer les profils réellement en forme sur le patch courant.</p>\n"
)

# ---------------------------------------------------------------- H2 2
body += "<h2>Les meilleurs champions top lane par profil</h2>\n"

body += "<h3>Les bruisers, rois du combat prolongé</h3>\n"
body += (
    "<p>Les bruisers sont les <strong>combattants</strong> de mêlée qui montent en puissance au fil des échanges. "
    "Darius, Garen, Sett ou Aatrox incarnent ce style : ils frappent fort et encaissent bien.</p>\n"
)
body += (
    "<p>Ce type de champion excelle en top car il gagne les <strong>duels</strong> et devient vite une menace "
    "sur la side lane. Il faut toutefois surveiller sa vague pour ne pas laisser le jungler adverse punir un push trop rapide.</p>\n"
)

body += "<h3>Les tanks, piliers du front</h3>\n"
body += (
    "<p>Les tanks comme Ornn, Malphite ou Sion apportent avant tout du <strong>contrôle de foule</strong> et de la "
    "résistance. Ils encaissent les sorts qui permettent aux carries de prendre les objectifs.</p>\n"
)
body += (
    "<p>Un bon tank ne cherche pas le kill : il gère sa <strong>vague</strong> pour rester en sécurité, puis se "
    "positionne en première ligne. Sa valeur se mesure en combats d'équipe, pas au score individuel de la voie.</p>\n"
)

body += "<h3>Les carry tops, échelle tardive</h3>\n"
body += (
    "<p>Certains tops misent sur l'<strong>échelle</strong> : Kayle, Jax ou Camille deviennent redoutables après "
    "deux ou trois objets. Leur faiblesse se situe en début de partie, quand ils manquent de dégâts.</p>\n"
)
body += (
    "<p>Ces champions exigent un early très propre, sans <strong>mort évitable</strong>. Bien joués, ils finissent "
    "la partie en side lane et forcent l'adversaire à répondre sous peine de perdre des tours.</p>\n"
)

body += "<h3>Les mages et poke tops, faux outsiders</h3>\n"
body += (
    "<p>Quelques mages comme Gwen ou des poke tops situationnels peuvent dominer la lane grâce au <strong>range</strong>. "
    "Ils imposent leur tempo aux champions de mêlée qui n'ont pas de gap closer.</p>\n"
)
body += (
    "<p>Ce choix reste toutefois fragile face aux <strong>junglers</strong> agressifs. Il récompense une bonne "
    "lecture des matchups plus qu'une mécanique brute, comme l'explique le <a href=\"/lexique-lol/\">lexique LoL</a> "
    "pour les termes de draft.</p>\n"
)

# ---------------------------------------------------------------- H2 3
body += "<h2>Choisir son champion selon la composition</h2>\n"

body += "<h3>Analyser la draft adverse</h3>\n"
body += (
    "<p>Avant de verrouiller un top, il faut lire la <strong>composition</strong> adverse : trop de mêlée appelle "
    "un fighter qui gagne les duels, trop de poke exige un champion capable d'encaisser à distance.</p>\n"
)
body += (
    "<p>Repérer le <strong>carry</strong> prioritaire de l'adversaire oriente aussi le choix : un tank solide "
    "protège mieux qu'un assassin, un bruiser punit mieux une backline isolée.</p>\n"
)

body += "<h3>Aligner le pick sur la vision de jeu</h3>\n"
body += (
    "<p>Un top pické pour le <strong>split push</strong> ne joue pas comme un top d'engage. Il faut savoir dès la "
    "sélection si la partie se gagnera sur la side lane ou en combat à cinq.</p>\n"
)
body += (
    "<p>Cette cohérence évite de sacrifier un champion fort pour une stratégie que l'équipe ne <strong>suivra pas</strong>. "
    "Le <a href=\"/lexique-lol/\">lexique LoL</a> précise les notions de side lane et de pression de map.</p>\n"
)

body += "<h3>Les runes et objets qui font la différence</h3>\n"
body += (
    "<p>La <strong>rune</strong> principale change radicalement le rendement d'un top : Conquérant pour les échanges "
    "longs, Après-coup pour encaisser, Poigne de l'immortel pour les tanks.</p>\n"
)
body += (
    "<p>Les objets suivent la même logique. Le <a href=\"/runes-league-of-legends/\">guide des runes LoL</a> "
    "explique comment adapter l'arbre de runes au <strong>matchup</strong> plutôt qu'à une recette figée.</p>\n"
)

# ---------------------------------------------------------------- H2 4
body += "<h2>Progresser en top lane : les réflexes qui paient</h2>\n"

body += "<h3>Maîtriser la gestion de vague</h3>\n"
body += (
    "<p>La <strong>gestion de vague</strong> est la compétence numéro un d'un top. Freezer près de sa tourelle "
    "prive l'adversaire de farm et l'expose aux ganks.</p>\n"
)
body += (
    "<p>Savoir quand pousser fort avant de recall ou avant le <strong>Héraut</strong> fait gagner des tours "
    "d'avance. Le <a href=\"/tier-list-lol/\">tier list LoL</a> rappelle quels champions tolèrent le mieux un freeze long.</p>\n"
)

body += "<h3>Survivre aux ganks et au 1v2</h3>\n"
body += (
    "<p>La top attire les <strong>ganks</strong> : sans vision, un push trop avancé signe une mort gratuite. "
    "Garder une ward dans la rivière ou dans la jungle adjacente évite la plupart des embuscades.</p>\n"
)
body += (
    "<p>Quand le 1v2 devient inévitable, il faut savoir <strong>laisser</strong> la vague partir plutôt que de "
    "prendre un trade perdant. Le <a href=\"/runes-league-of-legends/\">guide des runes</a> détaille les emplacements utiles.</p>\n"
)

body += "<h3>Convertir l'avance en victoire</h3>\n"
body += (
    "<p>Une avance en top ne compte que si elle se traduit en <strong>objectifs</strong>. Un top qui gagne sa "
    "lane mais reste à farmer pendant que les autres prennent les tours ne sert à rien.</p>\n"
)
body += (
    "<p>Le bon réflexe : pousser, puis rejoindre le combat ou la <strong>side lane</strong> qui met la pression. "
    "Un split bien mené force deux répondants et libère le reste de l'équipe.</p>\n"
)

# ---------------------------------------------------------------- H2 5
body += "<h2>Erreurs fréquentes des joueurs top</h2>\n"

body += "<h3>Trop de trades pour rien</h3>\n"
body += (
    "<p>Beaucoup de joueurs échangent dès qu'ils en ont l'<strong>occasion</strong>, sans avantage réel. Ces trades "
    "gratuits usent le mana et la santé pour aucune conversion en lane.</p>\n"
)
body += (
    "<p>Mieux vaut sélectionner les <strong>échanges</strong> qui coïncident avec un power spike ou un objet "
    "terminé, et ignorer le reste de la pression adverse.</p>\n"
)

body += "<h3>Ignorer le plan de l'équipe</h3>\n"
body += (
    "<p>Un top qui <strong>push</strong> sans regarder la map prive son équipe d'un combattant pour les "
    "objectifs. Il faut synchroniser ses poussées avec les timings de dragon et de baron.</p>\n"
)
body += (
    "<p>Le <a href=\"/planning/\">planning des Worlds</a> rappelle d'ailleurs à quel point les rotations "
    "collectives décident des <strong>matchs</strong>, même en solo queue.</p>\n"
)

body += "<h3>Négliger le late game</h3>\n"
body += (
    "<p>De nombreux tops jouent leur early parfaitement puis <strong>disparaissent</strong> après trente minutes. "
    "Le late se prépare : positionnement, vision et choix de side lane.</p>\n"
)
body += (
    "<p>Un champion qui continue de peser tardivement vaut mieux qu'un <strong>lance-flammes</strong> qui "
    "s'éteint. La constance sur toute la durée de la partie est ce qui distingue un bon top.</p>\n"
)

page = {
    "slug": "meilleurs-champions-top",
    "type": "article",
    "silo": "blog",
    "title": "Meilleurs champions top lane LoL : le classement par profil",
    "meta_title": "Meilleurs champions top lane LoL : guide 2026",
    "meta_description": (
        "Quels sont les meilleurs champions top lane sur LoL ? Bruisers, tanks, carry tops : "
        "profils, forces, draft et réflexes pour dominer la voie du haut."
    ),
    "h1": "Meilleurs champions top lane LoL",
    "intro": intro,
    "body": body,
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "meilleurs-champions-worlds", "anchor": "Champions des Worlds"},
    ],
    "date_modified": "2026-11-16",
    "date_published": "2026-11-16",
    "_keyword": KL,
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("écrit :", OUT)
