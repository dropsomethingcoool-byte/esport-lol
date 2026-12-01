#!/usr/bin/env python3
"""Génère content/guide-jinx.json (guide champion Jinx LoL)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

intro = (
    "<p class=\"lead\">Ce <strong>guide jinx</strong> réunit les runes, les builds et le "
    "gameplay de la gâchette de Zaun, l'une des carries AD les plus populaires de la Faille. "
    "De l'Ordre de l'attaque aux reset de son passif, voici comment jouer Jinx correctement au "
    "bot lane et peser dans les combats d'équipe.</p>"
)

SECTIONS = [
    ("Guide Jinx : la gâchette de Zaun au bot lane", [
        ("Pourquoi jouer Jinx en 2026", [
            "Jinx reste une référence des carries AD à distance. Sa <strong>portée</strong> de base "
            "lui permet de farmer et de poker sans s'exposer, une qualité rare au bot lane. Elle "
            "brille dans les compositions qui protègent leur carry.",
            "Ce guide jinx s'adresse au joueur qui veut une ADC à fort plafond. Son style repose "
            "sur la <strong>position</strong> plus que sur l'agressivité, et le tempo des combats "
            "d'équipe décide souvent du résultat.",
        ]),
        ("Les points forts et les limites", [
            "Son atout majeur est le <strong>reset</strong> de son passif « Ça va faire boom ! », "
            "qui lui donne vitesse et attaque à chaque participation à une élimination. Une Jinx "
            "lancée devient quasiment inarrêtable en fin de combat.",
            "Sa faiblesse tient à l'absence de <strong>mobilité</strong> native. Sans flash ni "
            "positionnement soigné, elle meurt au premier saut d'un assassin. Le couloir bot "
            "punit immédiatement toute avance hasardeuse.",
        ]),
        ("Le compromis dégâts / sécurité", [
            "Jinx se joue en <strong>compromis</strong> constant entre coller ses attaques et "
            "rester hors de portée. Chaque seconde passée trop près du front peut coûter la "
            "partie, même avec un gros score de farm.",
            "Ce dosage sépare une Jinx qui domine d'une Jinx qui subit. La maîtrise du "
            "<strong>kiting</strong> compte davantage que la recherche systématique du duel.",
        ]),
    ]),
    ("Runes recommandées pour Jinx", [
        ("Page principale : Précision", [
            "La branche <strong>Précision</strong> soutient son profil d'attaquante continue. "
            "Tempo fatal amplifie sa vitesse d'attaque au fil du combat, ce qui colle parfaitement "
            "à sa façon d'enchaîner les tirs.",
            "Le <strong>Poignard</strong> et les runes de dégâts critiques complètent la page. "
            "L'objectif est de maximiser les dégâts par seconde en fin de partie, quand son "
            "échelle d'objets est complète.",
        ]),
        ("Branche secondaire et éclats", [
            "En secondaire, la branche <strong>Inspiration</strong> apporte de la sustain en "
            "couloir et de la polyvalence. Les éclats de vitesse d'attaque, d'adaptatif et de "
            "résistance aident à passer un early game parfois tendu.",
            "Cette configuration équilibre <strong>sécurité</strong> et dégâts, ce qui rend la "
            "page utilisable dans la majorité des matchups. Les détails par champion abondent "
            "dans notre <a href=\"/runes-league-of-legends/\">page de runes LoL</a>.",
        ]),
    ]),
    ("Builds et objets de Jinx", [
        ("Le build critique classique", [
            "Le build de référence tourne autour des objets <strong>critiques</strong> : une "
            "première pièce de vitesse d'attaque, puis les objets qui amplifient les coups "
            "critiques. Cette voie offre le meilleur plafond de dégâts en late game.",
            "Le choix entre Kraken et d'autres options dépend du <strong>matchup</strong>. "
            "Contre des tanks, privilégier les items de pénétration d'armure plutôt qu'un pur "
            "empilement de vitesse.",
        ]),
        ("Objets situationnels et bottes", [
            "Les bottes de <strong>vitesse d'attaque</strong> restent le standard pour Jinx. "
            "Face à une équipe très mobile, des bottes plus défensives peuvent sauver plusieurs "
            "combats et valent souvent le compromis de dégâts.",
            "Les objets <strong>défensifs</strong> comme un bouclier ou une protection anti-burst "
            "se justifient quand l'adversaire aligne plusieurs assassins. Un carry mort ne produit "
            "aucun dégât, aussi gros soit son inventaire.",
        ]),
    ]),
    ("Gameplay : jouer Jinx au bot lane", [
        ("L'early game et le farm", [
            "En début de partie, Jinx doit prioriser le <strong>farm</strong> et éviter les trades "
            "longs. Son early game n'est pas le plus fort, et chaque sbire manqué retarde sa "
            "montée en puissance.",
            "La pression se gère avec son support. Utiliser les <strong>pièges</strong> pour "
            "contrôler l'avancée adverse et punir un mauvais positionnement reste la base du "
            "couloir. Notre article sur le <a href=\"/blog/\">blog LoL</a> détaille "
            "le tempo des parties.",
        ]),
        ("Le mid game et les combats", [
            "Au mid game, Jinx doit se placer <strong>derrière</strong> sa ligne de front. Son "
            "rôle est de frapper ce qui est à portée sans chercher à tuer directement la cible "
            "la plus lointaine.",
            "Les <strong>combats d'équipe</strong> révèlent tout son potentiel. Une fois une "
            "première élimination obtenue, son passif s'active et elle enchaîne les dégâts. "
            "Consulter notre <a href=\"/tier-list-lol/\">tier list LoL</a> aide à comparer les ADC.",
        ]),
        ("Le late game et la victoire", [
            "En fin de partie, Jinx devient une menace à <strong>portée</strong> considérable. "
            "Elle sécurise les barons et les prises d'inhibiteurs en restant en retrait de la "
            "mêlée.",
            "La victoire passe par la <strong>patience</strong> : attendre le bon angle plutôt "
            "que forcer un tir risqué. Les compositions et les équipes du moment se retrouvent "
            "dans notre <a href=\"/equipes/\">hub des équipes</a>.",
        ]),
    ]),
    ("Champions à éviter et synergies", [
        ("Les matchups difficiles", [
            "Certaines carries à <strong>portée</strong> et aux contrôles de foule puissants "
            "compriment Jinx en couloir. Contre ces profils, jouer en sécurité et farmer sous "
            "tour est souvent plus rentable que chercher l'échange.",
            "Les assassins mobiles restent sa hantise. Une <strong>vision</strong> correcte des "
            "buissons et une distance de sécurité permanente limitent les dégâts d'un mauvais "
            "engage.",
        ]),
        ("Les supports qui la complètent", [
            "Jinx profite des supports capables de la <strong>protéger</strong> ou de tenir la "
            "ligne de front. Un support qui absorbe les engages laisse la carry frapper librement "
            "derrière.",
            "Les synergies qui apportent du <strong>contrôle</strong> ou des soins prolongent sa "
            "présence en combat. Le duo bot devient alors une menace stable en fin de partie.",
        ]),
    ]),
]

parts = []
for h2, subs in SECTIONS:
    parts.append(f"<h2>{h2}</h2>")
    for h3, paras in subs:
        parts.append(f"<h3>{h3}</h3>")
        for p in paras:
            parts.append(f"<p>{p}</p>")
body = "\n".join(parts)

page = {
    "slug": "guide-jinx",
    "type": "article",
    "title": "Guide Jinx LoL : runes, builds et gameplay",
    "meta_title": "Guide Jinx LoL : runes, builds et gameplay",
    "meta_description": "Guide Jinx League of Legends : runes Précision, builds critiques, ordre des sorts et gameplay au bot lane pour jouer la gâchette de Zaun.",
    "h1": "Guide Jinx LoL : runes, builds et gameplay",
    "intro": intro,
    "body": body,
    "_keyword": "guide jinx",
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Page de runes LoL"},
        {"slug": "equipes", "anchor": "Équipes des Worlds LoL"},
    ],
    "date_modified": "2026-12-01",
    "date_published": "2026-12-01",
}

with open(os.path.join(ROOT, "content", "guide-jinx.json"), "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2);

print("meta_title:", len(page["meta_title"]), "| meta_description:", len(page["meta_description"]))
import re
txt = re.sub(r"<[^>]+>", " ", body)
print("body words:", len(txt.split()))
