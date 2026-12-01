#!/usr/bin/env python3
"""Génère content/joueur-corejj.json (fiche joueur annuaire) — CoreJJ, Team Liquid."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

pseudo = "CoreJJ"
role = "Support"
team = "Team Liquid"
country = "Corée du Sud"

hero = (
    '<div class="player-hero">'
    '<img class="player-photo" src="/assets/img/players/corejj.webp" '
    f'alt="{pseudo}, {role} de {team} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    f'<span class="player-name">{pseudo}</span>'
    '<ul class="player-facts">'
    f'<li><span>Rôle</span>{role}</li>'
    f'<li><span>Équipe</span><a href="/equipe-team-liquid/">{team}</a></li>'
    f'<li><span>Pays</span>{country}</li>'
    '</ul></div></div>'
)

body = hero + (
    "<h2>Profil de CoreJJ</h2>"
    "<h3>Le cerveau coréen de Team Liquid</h3>"
    "<p>CoreJJ occupe le poste de <strong>support</strong> au sein de Team Liquid, l'une des plus anciennes organisations nord-américaines. Le joueur sud-coréen est installé dans la LCS depuis 2018.</p>"
    "<p>Son <strong>expérience</strong> internationale en fait un cadre rare sur la scène américaine. Peu de joueurs au poste de support cumulent autant de saisons au plus haut niveau.</p>"
    "<h3>Un champion du monde 2017</h3>"
    "<p>CoreJJ a été sacré <strong>champion du monde</strong> en 2017 avec Samsung Galaxy, en finale face à SK Telecom T1. Ce titre reste la référence absolue de sa carrière.</p>"
    "<p>Cette victoire à Pékin l'a installé parmi les <strong>supports</strong> les plus respectés de sa génération. Elle fonde aussi sa crédibilité auprès des jeunes joueurs de son équipe.</p>"

    "<h2>Son style de jeu</h2>"
    "<h3>Un shotcaller avant tout</h3>"
    "<p>CoreJJ est réputé pour sa <strong>lecture du jeu</strong> et sa capacité à diriger les rotations de son équipe. Son rôle dépasse largement la protection de son tireur.</p>"
    "<p>Ses appels en <strong>mid game</strong> structurent la macro de Team Liquid. Les observers notent régulièrement son influence sur la prise des objectifs neutres.</p>"
    "<h3>Un support polyvalent</h3>"
    "<p>Il alterne entre champions d'<strong>engage</strong> et picks défensifs selon le plan de draft. Cette souplesse permet à son équipe de varier les approches en lane.</p>"
    "<p>Ses placements de <strong>vision</strong> autour du Baron et du Drake comptent parmi ses points forts historiques. Il organise souvent la prise d'information collective avant une escarmouche.</p>"
    "<h3>La discipline en phase de lane</h3>"
    "<p>CoreJJ privilégie la <strong>régularité</strong> plutôt que les duels risqués en botlane. Il accepte de concéder quelques sbires pour éviter un mort inutile.</p>"
    "<p>Cette approche <strong>conservatrice</strong> protège son tireur pendant les premières minutes. Elle libère ensuite la jungle pour couvrir les autres lignes.</p>"

    "<h2>Sa carrière</h2>"
    "<h3>De la Corée aux États-Unis</h3>"
    "<p>Formé en <strong>Corée du Sud</strong>, CoreJJ a d'abord évolué dans les structures coréennes avant de rejoindre Samsung Galaxy. Il y a connu son sommet avec le titre mondial de 2017.</p>"
    "<p>Son transfert vers la <strong>LCS</strong> en 2018 marque un tournant. Il devient rapidement l'un des visages de Team Liquid et un pilier de sa botlane.</p>"
    "<h3>Une longévité rare sur la scène NA</h3>"
    "<p>CoreJJ a enchaîné les <strong>saisons</strong> avec Team Liquid, accumulant titres nationaux et qualifications internationales. Cette régularité est exceptionnelle pour un import coréen.</p>"
    "<p>Sa présence continue dans l'effectif témoigne d'une <strong>adaptation</strong> réussie au style nord-américain. Il a su conserver son niveau malgré les changements d'effectif.</p>"
    "<h3>Un statut de vétéran respecté</h3>"
    "<p>Au fil des années, CoreJJ est devenu une <strong>référence</strong> pour les jeunes supports de la région. Son nom revient souvent dans les discussions sur les meilleurs joueurs de l'histoire de la LCS.</p>"
    "<p>Il continue d'ailleurs de <strong>partager</strong> son savoir-faire au sein de Team Liquid. Ce rôle de mentor s'ajoute à ses responsabilités de titulaire.</p>"

    "<h2>CoreJJ aux Worlds 2026</h2>"
    "<h3>Un rôle de cadre dans le vestiaire</h3>"
    "<p>Aux <strong>Worlds 2026</strong>, CoreJJ apporte son expérience à un effectif de Team Liquid en quête de résultat. Son vécu des grandes compétitions pèse dans la préparation.</p>"
    "<p>Il est l'un des rares joueurs du tournoi à avoir déjà <strong>soulevé</strong> le trophée Summoner's Cup. Un statut qui lui confère une autorité naturelle dans le groupe.</p>"
    "<h3>Les attentes autour de la botlane</h3>"
    "<p>La performance de Team Liquid dépendra largement de sa <strong>botlane</strong>. CoreJJ doit sécuriser le duo avec son tireur face aux meilleures paires mondiales.</p>"
    "<p>Son expérience des <strong>matchs</strong> à enjeu est un atout sur les formats au meilleur des cinq manches. La <a href=\"/equipe-team-liquid/\">fiche équipe Team Liquid</a> détaille l'effectif complet du tournoi.</p>"
    "<h3>Les adversaires à surveiller</h3>"
    "<p>Sur la scène internationale, CoreJJ retrouve des <strong>supports</strong> coréens et chinois très offensifs. Le niveau des botlanes asiatiques impose une préparation spécifique.</p>"
    "<p>Chaque <strong>draft</strong> devient un duel tactique qu'il doit gagner avec son staff. Son expérience de la scène coréenne reste son meilleur atout dans cet exercice.</p>"

    "<h2>Ses champions signature</h2>"
    "<h3>Rakan et les supports d'engage</h3>"
    "<p>CoreJJ s'est illustré sur <strong>Rakan</strong>, un champion taillé pour son style d'initiation. Ses entrées en teamfight restent associées à ses meilleures performances.</p>"
    "<p>Il conserve un <strong>confort</strong> notable sur Braum, pick défensif qu'il utilise pour sécuriser les phases de lane difficiles.</p>"
    "<h3>Thresh et la maîtrise du poste</h3>"
    "<p><strong>Thresh</strong> fait partie de son répertoire historique, avec ses hooks décisifs en fin de partie. Le champion résume la polyvalence attendue au poste de support.</p>"
    "<p>Pour situer CoreJJ face aux autres <strong>stars</strong> du tournoi, consultez la liste des <a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a>. Tous les profils sont regroupés dans le <a href=\"/joueurs/\">hub des joueurs des Worlds</a>.</p>"
    "<h3>Une botlane de référence</h3>"
    "<p>Le duo formé avec son tireur a longtemps été considéré comme l'une des meilleures <strong>botlanes</strong> de la LCS. Leur coordination sur les échanges de sorts est régulièrement saluée.</p>"
    "<p>Cette entente <strong>durable</strong> explique la stabilité de Team Liquid dans le bas de la carte. Elle reste un pilier du plan de jeu de l'équipe.</p>"
)

page = {
    "slug": "joueur-corejj",
    "type": "article",
    "silo": "equipes",
    "pseudo": pseudo,
    "role": role,
    "country": country,
    "team_name": team,
    "team_slug": "equipe-team-liquid",
    "photo": "/assets/img/players/corejj.webp",
    "title": "CoreJJ — Joueur League of Legends (Team Liquid)",
    "meta_title": "CoreJJ : Support de Team Liquid | esport-lol",
    "meta_description": "CoreJJ, support coréen de Team Liquid et champion du monde 2017. Profil, style de jeu, carrière et rôle aux Worlds 2026 de League of Legends.",
    "h1": "CoreJJ",
    "intro": "<p class=\"lead\">CoreJJ est le <strong>support</strong> coréen de Team Liquid, sacré champion du monde en 2017. Découvrez son parcours et son rôle aux Worlds 2026.</p>",
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": "equipe-team-liquid", "anchor": "Fiche équipe Team Liquid"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-09",
    "date_published": "2026-11-09",
}

out = os.path.join(ROOT, "content", "joueur-corejj.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("✓ écrit", out)
