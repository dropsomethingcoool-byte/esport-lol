#!/usr/bin/env python3
"""Écrit content/joueur-theshy.json (fiche joueur annuaire, silo equipes)."""
import json
import os

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"

hero = (
    '<div class="player-hero">'
    '<img class="player-photo" src="/assets/img/players/theshy.webp" '
    'alt="TheShy, Toplane de Invictus Gaming — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta"><span class="player-name">TheShy</span>'
    '<ul class="player-facts">'
    '<li><span>Rôle</span>Toplane</li>'
    '<li><span>Équipe</span><a href="/equipe-invictus-gaming/">Invictus Gaming</a></li>'
    '<li><span>Pays</span>Corée du Sud</li>'
    '</ul></div></div>'
)

sections = [
    ("Profil de TheShy", [
        ("Le toplaner qui a changé la voie du haut", [
            "TheShy est le <strong>toplaner</strong> d'Invictus Gaming, le club chinois avec lequel il a décroché le titre mondial en 2018. Le Sud-Coréen est aujourd'hui l'une des figures les plus reconnaissables de la LPL.",
            "Son parcours résume une trajectoire rare dans l'esport : arrivé en Chine comme <strong>espoir</strong>, il s'est imposé comme le visage d'une génération entière de joueurs de la voie du haut.",
        ]),
        ("Une légende du poste chez Invictus Gaming", [
            "TheShy porte le maillot d'Invictus Gaming depuis <strong>2017</strong>, une longévité exceptionnelle à ce niveau de compétition. Peu de joueurs restent fidèles à un seul club aussi longtemps.",
            "Sa présence dans la fiche de l'équipe suffit à expliquer l'attachement du public <strong>chinois</strong> : la page <a href=\"/equipe-invictus-gaming/\">Invictus Gaming</a> retrace cette histoire commune.",
        ]),
        ("Un statut de référence internationale", [
            "Au-delà de la LPL, TheShy est cité par de nombreux analystes comme l'un des <strong>toplaners</strong> les plus influents de l'histoire du jeu. Son influence dépasse largement les résultats bruts.",
            "Son nom revient régulièrement dans les débats sur le <strong>meilleur</strong> joueur de la voie du haut, y compris chez les observateurs européens.",
        ]),
    ]),
    ("Son style de jeu", [
        ("Un jeu de lane fondé sur l'agression", [
            "TheShy se distingue par une approche <strong>agressive</strong> de la lane, presque insolente pour un joueur de son poste. Il cherche l'échange dès les premières vagues de sbires.",
            "Cette prise de risque constante crée une pression psychologique sur l'adversaire : le simple fait de savoir qu'il va attaquer change la <strong>lecture</strong> de la voie du haut.",
        ]),
        ("Un pool de champions hors norme", [
            "Sa capacité à jouer des champions de <strong>topplane</strong> atypiques, souvent pensés pour d'autres rôles, a longtemps déconcerté les équipes adverses en draft.",
            "Cette flexibilité oblige les adversaires à consacrer plusieurs <strong>bans</strong> au poste, ce qui libère mécaniquement des options pour le reste de la composition.",
        ]),
        ("Le duel comme moteur", [
            "Là où beaucoup de toplaners privilégient la sécurité, TheShy construisit sa réputation sur la <strong>confrontation</strong> directe. Ses duels en un contre un restent une signature.",
            "Ce tempérament explique aussi sa capacité à porter une équipe dans les moments où la partie se <strong>débloque</strong> par un duel gagné en flanc.",
        ]),
    ]),
    ("Sa carrière", [
        ("Les débuts en solo queue puis en compétition", [
            "TheShy est d'abord identifié par son niveau en <strong>solo queue</strong>, avant d'être recruté par Invictus Gaming. Le passage du jeu solo au collectif reste son premier vrai défi.",
            "Il rejoignit l'organisation chinoise en <strong>2017</strong>, après un passage par la scène coréenne et plusieurs mois de recherche d'un projet stable.",
        ]),
        ("Le titre mondial de 2018", [
            "Le sommet de sa carrière reste la saison <strong>2018</strong>, conclue par le titre mondial d'Invictus Gaming à Incheon. Le club chinois devient ce soir-là la première équipe de LPL sacrée championne du monde.",
            "Il fut élu <strong>MVP de la finale</strong>, une distinction rare pour un toplaner. Son impact sur la série et sa lecture des combats d'équipe furent décisifs.",
        ]),
        ("Après le titre, une quête de régularité", [
            "Depuis 2018, TheShy n'a plus jamais atteint la <strong>finale</strong> mondiale, mais il reste un pilier de la LPL saison après saison.",
            "Son expérience fait de lui un <strong>repère</strong> pour les jeunes joueurs du club, et une référence dans le classement des meilleures fiches du site <a href=\"/joueurs/\">joueurs des Worlds</a>.",
        ]),
    ]),
    ("TheShy aux Worlds 2026", [
        ("Un retour en phase de groupes attendu", [
            "TheShy aborde les <strong>Worlds 2026</strong> avec Invictus Gaming dans le rôle du vétéran capable de stabiliser la phase de draft. Son expérience des grands rendez-vous reste un atout.",
            "Sa présence à une phase de groupes de <strong>Worlds</strong> rappelle le poids historique du joueur dans la compétition la plus suivie de la discipline.",
        ]),
        ("L'enjeu du matchup de la voie du haut", [
            "La méta de <strong>2026</strong> place la toplane au cœur des systèmes de split push et de contrôle de la side lane. Un profil comme le sien y trouve naturellement sa place.",
            "Son duel face aux toplaners de la LCK et de la LEC sera l'un des points de lecture les plus intéressants du <strong>groupe</strong> d'Invictus Gaming.",
        ]),
        ("L'impact attendu dans les séries longues", [
            "En série au meilleur des cinq, l'<strong>adaptation</strong> prime souvent sur la surprise. TheShy a prouvé sa capacité à changer de registre d'un match à l'autre.",
            "Pour Invictus Gaming, sa <strong>régularité</strong> sur la durée de la compétition pèsera autant que ses performances individuelles.",
        ]),
    ]),
    ("Champions signature", [
        ("Aatrox, la marque de fabrique", [
            "L'<strong>Aatrox</strong> version 2018 reste le champion associé à son titre mondial. Sa gestion des sorts et des échanges à courte portée en fit la référence de la compétition.",
            "Ce champion illustre parfaitement son style : un <strong>duelliste</strong> qui convertit une avance de lane en pression constante sur la carte.",
        ]),
        ("Fiora, le duel pur", [
            "Sur <strong>Fiora</strong>, TheShy montre l'autre versant de son jeu : la patience et le positionnement au millimètre dans les duels prolongés.",
            "Le pick sert souvent de réponse aux matchups de <strong>tank</strong>, où l'avantage vient du découpage des dégâts et de la lecture des vitales.",
        ]),
        ("Irelia et les incontournables de la LPL", [
            "L'<strong>Irelia</strong> figure également parmi les champions qu'il a le plus souvent portés en compétition chinoise, avec le même goût pour les échanges courts.",
            "Pour approfondir les profils du circuit, la sélection des <a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a> complète utilement cette <strong>fiche</strong>.",
        ]),
    ]),
]

parts = [hero]
for h2, h3s in sections:
    parts.append(f"<h2>{h2}</h2>")
    for h3, paras in h3s:
        parts.append(f"<h3>{h3}</h3>")
        for p in paras:
            parts.append(f"<p>{p}</p>")

page = {
    "slug": "joueur-theshy",
    "type": "article",
    "silo": "equipes",
    "pseudo": "TheShy",
    "role": "Toplane",
    "country": "Corée du Sud",
    "team_code": "IG",
    "team_name": "Invictus Gaming",
    "team_slug": "equipe-invictus-gaming",
    "title": "TheShy — Joueur League of Legends (Invictus Gaming)",
    "meta_title": "TheShy : toplaner d'Invictus Gaming | esport-lol",
    "meta_description": "TheShy, toplaner d'Invictus Gaming, champion du monde 2018 et MVP de la finale. Profil, style de jeu, palmarès et rôle aux Worlds LoL 2026.",
    "h1": "TheShy",
    "intro": "<p class=\"lead\">TheShy est le <strong>toplaner</strong> d'Invictus Gaming, champion du monde 2018 et élu MVP de la finale. Profil, style de jeu et rôle de TheShy aux Worlds 2026.</p>",
    "_keyword": "TheShy",
    "body": "".join(parts),
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": "equipe-invictus-gaming", "anchor": "Fiche équipe Invictus Gaming"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-03",
    "date_published": "2026-11-03",
    "photo": "/assets/img/players/theshy.webp",
}

path = os.path.join(ROOT, "content", "joueur-theshy.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)

import re
body_words = len(re.sub(r"<[^>]+>", " ", page["body"]).split())
print(f"écrit {path} — {body_words} mots body, meta_title {len(page['meta_title'])} car., meta_desc {len(page['meta_description'])} car.")
