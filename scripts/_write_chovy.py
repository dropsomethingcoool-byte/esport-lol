#!/usr/bin/env python3
"""Écrit la fiche joueur Chovy (Gen.G) — Worlds 2026."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
TODAY = "2026-10-27"

hero = (
    '<div class="player-hero">'
    '<img class="player-photo" src="/assets/img/players/chovy.webp" '
    'alt="Chovy, Midlane de Gen.G — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta"><span class="player-name">Chovy</span>'
    '<ul class="player-facts">'
    '<li><span>Rôle</span>Midlane</li>'
    '<li><span>Équipe</span><a href="/equipe-gen-g/">Gen.G</a></li>'
    '<li><span>Pays</span>Corée du Sud</li>'
    "</ul></div></div>"
)

body = "".join([
    hero,

    "<h2>Profil de Chovy</h2>",

    "<h3>Le midlaner vedette de Gen.G</h3>",
    "<p>Chovy occupe le poste de <strong>midlane</strong> chez Gen.G, l'organisation coréenne qui domine la LCK depuis plusieurs saisons. Il est considéré par une large partie du circuit comme la meilleure midlane du monde.</p>",
    "<p>Son nom complet est Jeong Ji-hoon, et il évolue sur la scène professionnelle depuis <strong>2018</strong>, année de ses premières apparitions en LCK.</p>",

    "<h3>Une réputation bâtie sur la régularité</h3>",
    "<p>Chovy est réputé pour une <strong>régularité</strong> rare : il termine presque chaque saison parmi les meilleurs midlaners de LCK. Peu de joueurs affichent une telle constance sur autant d'années.</p>",
    "<p>Cette stabilité explique pourquoi les analystes le placent systématiquement parmi les <strong>favoris</strong> avant chaque tournoi international. Son nom revient dans toutes les discussions sur le meilleur joueur du monde.</p>",

    "<h2>Son style de jeu</h2>",

    "<h3>Une mécanique de référence</h3>",
    "<p>Sa <strong>mécanique</strong> individuelle est son arme principale. Chovy gère les échanges de lane avec une précision qui lui permet de gagner des duels réputés perdants.</p>",
    "<p>Il maîtrise aussi bien les mages de contrôle que les assassins. Cette <strong>polyvalence</strong> complique la préparation des drafts adverses, qui ne peuvent pas le cibler sur un seul archétype.</p>",

    "<h3>Le farming comme art de la pression</h3>",
    "<p>Chovy est célèbre pour son <strong>CS par minute</strong> très élevé, souvent supérieur à ses vis-à-vis directs. Ce farming méthodique lui donne un avantage en or constant.</p>",
    "<p>Cette avance lui permet de peser sur le milieu de partie sans dépendre des <strong>kills</strong>. Il convertit une économie supérieure en pression sur les tours et les objectifs.</p>",

    "<h3>Un joueur de contrôle, pas de chaos</h3>",
    "<p>Son style privilégie le <strong>contrôle</strong> plutôt que les actions spectaculaires. Chovy cherche à réduire la variance et à imposer un rythme lent, favorable à son équipe.</p>",
    "<p>Dans les séries longues, cette approche s'avère redoutable. Elle prive l'adversaire des <strong>teamfights</strong> désordonnés où n'importe quelle équipe peut renverser un match.</p>",

    "<h2>Sa carrière</h2>",

    "<h3>Des débuts remarqués en LCK</h3>",
    "<p>Chovy s'est révélé dès ses premières saisons en <strong>LCK</strong>, la ligue coréenne. Sa mécanique hors norme l'a rapidement installé parmi les midlaners titulaires les plus en vue.</p>",
    "<p>Il a fait ses classes dans des structures de premier plan avant de s'imposer comme un <strong>leader</strong> technique de son équipe. Sa progression a suivi une courbe ascendante continue.</p>",

    "<h3>Les titres de LCK</h3>",
    "<p>Chovy a remporté plusieurs <strong>titres de LCK</strong> au cours de sa carrière, ce qui en fait l'un des midlaners les plus décorés de la région. Les titres nationaux coréens comptent parmi les plus relevés du circuit.</p>",
    "<p>Ces sacres confirment sa capacité à performer sur la <strong>durée</strong>, au-delà d'un seul pic de forme. Peu de joueurs accumulent autant de finales nationales.</p>",

    "<h3>La quête du titre mondial</h3>",
    "<p>Le <strong>titre mondial</strong> reste le trophée manquant de son palmarès. Malgré des performances individuelles saluées, Chovy n'a pas encore soulevé la Coupe du monde.</p>",
    "<p>Cette absence nourrit une <strong>pression</strong> particulière autour de lui à chaque édition des Worlds. Elle constitue aussi la principale motivation de sa carrière à ce stade.</p>",

    "<h2>Chovy aux Worlds 2026</h2>",

    "<h3>Le statut de favori avec Gen.G</h3>",
    "<p>Gen.G aborde les Worlds 2026 avec le statut de <strong>favori</strong>, porté par un seed #1 en LCK. Chovy en est le moteur technique et le point d'ancrage de la draft.</p>",
    "<p>Son rôle consiste à sécuriser le <strong>mid game</strong> et à donner à son équipe le tempo nécessaire pour contrôler les objectifs neutres. Consultez la <a href=\"/equipe-gen-g/\">fiche équipe Gen.G</a> pour le contexte complet du roster.</p>",

    "<h3>Un calendrier à suivre de près</h3>",
    "<p>Les matchs de Gen.G se concentrent sur les <strong>phases à élimination</strong>, où une seule série peut tout décider. Chovy y affronte les meilleurs midlaners du tournoi.</p>",
    "<p>Le <a href=\"/planning/\">planning des Worlds</a> permet de suivre les horaires des rencontres. Chaque série de Gen.G constitue un <strong>test direct</strong> pour le statut de meilleure midlane du monde.</p>",

    "<h3>Les autres stars du tournoi</h3>",
    "<p>La concurrence est dense à son poste, avec des profils comme <strong>Faker</strong>, ShowMaker ou Knight. Notre sélection des <a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a> détaille les forces en présence.</p>",
    "<p>Toutes les fiches sont regroupées dans le <a href=\"/joueurs/\">hub des joueurs des Worlds 2026</a>, avec <strong>profil</strong>, palmarès et style de jeu.</p>",

    "<h2>Ses champions signature</h2>",

    "<h3>Azir, le contrôle de zone</h3>",
    "<p><strong>Azir</strong> fait partie des champions les plus associés à Chovy. Son contrôle de zone et sa capacité à déplacer les combats correspondent parfaitement à son style méthodique.</p>",
    "<p>Sur Azir, il exploite l'avantage de <strong>farming</strong> pour atteindre les paliers d'objets rapidement. Une fois équipé, il devient une menace permanente en combat d'équipe.</p>",

    "<h3>Ryze et Orianna, la précision</h3>",
    "<p><strong>Ryze</strong> et Orianna figurent parmi ses picks historiques. Ces mages de contrôle récompensent la gestion de distance et la lecture du jeu, deux qualités qu'il maîtrise.</p>",
    "<p>Il utilise aussi des <strong>midlaners</strong> plus agressifs selon les métas. Cette adaptabilité lui permet de rester performant à travers les différents équilibrages du jeu.</p>",
    "<h3>Une draft construite autour de lui</h3>",
    "<p>Gen.G adapte régulièrement sa <strong>draft</strong> pour lui offrir le dernier pick au milieu. Ce confort de sélection renforce encore son avance en lane et sa liberté d'action.</p>",
])

page = {
    "slug": "joueur-chovy",
    "type": "article",
    "silo": "equipes",
    "pseudo": "Chovy",
    "role": "Midlane",
    "country": "Corée du Sud",
    "team_code": "GEN",
    "team_name": "Gen.G",
    "team_slug": "equipe-gen-g",
    "title": "Chovy — Joueur League of Legends (Gen.G)",
    "meta_title": "Chovy : midlaner vedette de Gen.G | esport-lol",
    "meta_description": "Chovy, midlaner star de Gen.G et référence mondiale à son poste. Profil, style de jeu, palmarès et rôle aux Worlds 2026.",
    "h1": "Chovy",
    "_keyword": "Chovy",
    "intro": "<p class=\"lead\">Chovy est le <strong>midlaner</strong> vedette de Gen.G et l'une des références mondiales à son poste. Profil, style de jeu et rôle aux Worlds 2026.</p>",
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": "equipe-gen-g", "anchor": "Fiche équipe Gen.G"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
        {"slug": "joueur-faker", "anchor": "Faker, la légende de T1"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
    "photo": "/assets/img/players/chovy.webp",
}

path = os.path.join(ROOT, "content", "joueur-chovy.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print(f"✓ écrit {path}")
