#!/usr/bin/env python3
"""Écrit content/joueur-knight.json — fiche annuaire Knight (BLG, midlane)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PSEUDO = "Knight"
ROLE = "Midlane"
COUNTRY = "Chine"
TEAM = "Bilibili Gaming"
TEAM_SLUG = "equipe-bilibili-gaming"
PHOTO = "/assets/img/players/knight.webp"

hero = (
    '<div class="player-hero">'
    f'<img class="player-photo" src="{PHOTO}" alt="{PSEUDO}, {ROLE.lower() == "adc" and "ADC" or ROLE.lower()} de {TEAM} — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta">'
    f'<span class="player-name">{PSEUDO}</span>'
    '<ul class="player-facts">'
    f'<li><span>Rôle</span>{ROLE}</li>'
    f'<li><span>Équipe</span><a href="/{TEAM_SLUG}/">{TEAM}</a></li>'
    f'<li><span>Pays</span>{COUNTRY}</li>'
    '</ul></div></div>'
)

body = hero + (
    "<h2>Profil de Knight</h2>"
    "<h3>Le midlaner star de Bilibili Gaming</h3>"
    f"<p>Knight occupe le poste de <strong>{ROLE.lower()}</strong> chez "
    f'<a href="/{TEAM_SLUG}/">{TEAM}</a>, où il forme l\'un des duos de sololaners '
    "les plus redoutés de la LPL. Son nom complet est Zhuo Ding, et il est considéré "
    "comme le meilleur joueur chinois de sa génération à son poste.</p>"
    "<p>Il a été élu <strong>MVP de la LPL</strong>, une distinction qui récompense "
    "sa régularité sur l'ensemble d'une saison régulière. Peu de midlaners chinois "
    "accumulent autant de votes du public et des analystes sur une même année.</p>"
    "<h3>Un pilier de la scène chinoise</h3>"
    "<p>Knight s'est imposé très tôt comme une référence du <strong>mid</strong> en "
    "LPL, avant même de disputer ses premières finales internationales. Sa progression "
    "lui a valu de porter le maillot de plusieurs structures de tête en Chine.</p>"
    "<p>Son transfert vers <strong>Bilibili Gaming</strong> a marqué un tournant. "
    "Il rejoint un projet construit autour de la victoire immédiate, avec un roster "
    "pensé pour rivaliser avec les meilleures équipes coréennes.</p>"

    "<h2>Son style de jeu</h2>"
    "<h3>Le contrôle de lane avant tout</h3>"
    "<p>Knight se distingue par sa capacité à <strong>gagner la lane</strong> sans "
    "recourir à l'agression permanente. Il échange quand l'échange est favorable et "
    "récupère l'espace perdu par un positionnement très précis.</p>"
    "<p>Sa gestion de la <strong>vague</strong> de sbires lui permet de créer des "
    "fenêtres de rotation qu'il exploite en priorité. Ce contrôle lui donne un "
    "avantage de tempo qui profite à toute son équipe.</p>"
    "<h3>Un facteur de teamfight constant</h3>"
    "<p>En combat d'équipe, Knight joue souvent en <strong>seconde ligne</strong>. "
    "Il attend l'engagement adverse pour placer ses sorts sur les cibles les plus "
    "exposées, plutôt que de chercher le premier contact.</p>"
    "<p>Cette patience lui vaut d'être l'une des cibles de <strong>focus</strong> "
    "les plus compliquées à atteindre en LPL. Son positionnement en fin de partie "
    "reste l'un de ses atouts les plus cités.</p>"
    "<h3>Une exécution mécanique de haut niveau</h3>"
    "<p>Sa mécanique sur les mages à forte portée est <strong>précise</strong>, "
    "notamment sur les sorts qui punissent une erreur de placement adverse. Il "
    "convertit ainsi de petites avances en pressions durables.</p>"
    "<p>Il sait aussi sortir des picks plus <strong>mobiles</strong> quand le plan "
    "de draft l'exige. Cette flexibilité permet à son staff de construire des "
    "compositions variées autour de lui.</p>"

    "<h2>Sa carrière</h2>"
    "<h3>Les débuts en LPL</h3>"
    "<p>Knight fait ses classes dans les structures chinoises de milieu de tableau "
    "avant de s'imposer comme un <strong>espoir</strong> majeur du poste. Ses "
    "performances individuelles le placent rapidement sur le radar des grosses "
    "écuries.</p>"
    "<p>Il rejoint ensuite un projet ambitieux en LPL, où il côtoie des joueurs "
    "déjà <strong>vainqueurs</strong> sur la scène internationale. Cette période "
    "forge sa compréhension du jeu au plus haut niveau.</p>"
    "<h3>Le passage chez Bilibili Gaming</h3>"
    "<p>Son arrivée chez <strong>Bilibili Gaming</strong> s'inscrit dans une "
    "stratégie de recrutement affirmée. Le club chinois assemble un roster capable "
    "de rivaliser avec les cadors en LPL comme à l'international.</p>"
    "<p>Dans cette structure, Knight obtient ses meilleurs <strong>résultats</strong> "
    "collectifs en LPL. L'équipe s'installe parmi les favoris de la ligue chinoise "
    "et dispute les compétitions majeures.</p>"
    "<h3>Un joueur de finales</h3>"
    "<p>Au fil des saisons, Knight s'est habitué aux séries à <strong>enjeu</strong> "
    "élevé. Sa capacité à rester constant sur un format au meilleur des cinq manches "
    "est l'une de ses qualités reconnues.</p>"
    "<p>Son palmarès le place parmi les midlaners les plus <strong>titularisés</strong> "
    "de la LPL moderne. Il reste l'un des rares joueurs de sa génération à n'avoir "
    "jamais quitté la scène chinoise.</p>"

    "<h2>Knight aux Worlds 2026</h2>"
    "<h3>Sa place dans le roster de Bilibili Gaming</h3>"
    f"<p>Knight dispute les Worlds 2026 avec <a href=\"/{TEAM_SLUG}/\">{TEAM}</a>, "
    "qui arrive en tant que <strong>deuxième seed</strong> de la LPL. Son rôle au "
    "mid est central dans le plan de jeu de l'équipe.</p>"
    "<p>Dans une méta orientée sur le contrôle des <strong>objectifs</strong>, son "
    "tempo de lane et sa maîtrise des rotations pèsent directement sur les "
    "résultats de la formation.</p>"
    "<h3>L'opposition au mid contre les meilleurs</h3>"
    "<p>Le tournoi mondial confronte Knight aux midlaners des <strong>grandes "
    "régions</strong>. Les duels contre les représentants coréens sont souvent "
    "présentés comme la clé des séries à élimination.</p>"
    "<p>Sa capacité à tenir la lane face à des adversaires <strong>agressifs</strong> "
    "détermine en partie la marge de manœuvre de son jungler. C'est un point "
    "d'analyse suivi de près par le staff.</p>"
    "<h3>L'objectif du titre mondial</h3>"
    "<p>Bilibili Gaming vise explicitement le <strong>titre</strong> cette année. "
    "Knight figure parmi les joueurs dont la performance conditionne cette "
    "ambition.</p>"
    "<p>Sa régularité en phase de groupes comme en <strong>série</strong> reste "
    "l'argument principal avancé par les observateurs. D'autres profils du tournoi "
    'sont détaillés dans <a href="/joueurs-a-suivre-worlds-2026/">les joueurs à '
    "suivre aux Worlds 2026</a>.</p>"

    "<h2>Champions signature</h2>"
    "<h3>Syndra et Orianna, les classiques</h3>"
    "<p>Syndra est l'un des champions les plus associés à <strong>Knight</strong>. "
    "Sa portée et son burst lui permettent d'imposer une pression constante au mid "
    "dès les premières minutes.</p>"
    "<p>Orianna complète ce répertoire avec un profil de <strong>teamfight</strong> "
    "très fiable. Elle offre une option de contrôle de zone utile dans les "
    "compositions de combat d'équipe.</p>"
    "<h3>Azir et Ahri, la mobilité</h3>"
    "<p>Azir lui donne un pick à très haute <strong>valeur</strong> sur les phases "
    "avancées. Sa maîtrise des repositionnements permet à l'équipe de jouer des "
    "compositions de front multiples.</p>"
    "<p>Ahri apporte la <strong>mobilité</strong> nécessaire aux drafts qui "
    "cherchent des rotations rapides. Ce style de pick correspond à sa lecture "
    "du tempo de map.</p>"
    "<h3>LeBlanc, la carte de l'agression</h3>"
    "<p>Knight sait aussi sortir des champions plus <strong>agressifs</strong> comme "
    "LeBlanc quand il veut créer de la pression en début de partie. Ce choix sert "
    "souvent à casser le plan adverse.</p>"
    "<p>L'ensemble des profils de la compétition est consultable dans le "
    '<a href="/joueurs/">hub des joueurs des Worlds 2026</a>. Sa <strong>flexibilité</strong> '
    "de répertoire reste l'un de ses atouts les plus cités.</p>"
)

page = {
    "slug": "joueur-knight",
    "type": "article",
    "silo": "equipes",
    "pseudo": PSEUDO,
    "role": ROLE,
    "country": COUNTRY,
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": f"{PSEUDO} — Joueur League of Legends ({TEAM})",
    "meta_title": f"{PSEUDO} : {ROLE} de {TEAM} | esport-lol",
    "meta_description": "Knight, midlaner de Bilibili Gaming et MVP de la LPL. Profil, style de jeu, carrière et rôle aux Worlds League of Legends 2026.",
    "h1": PSEUDO,
    "_keyword": PSEUDO,
    "intro": (
        '<p class="lead">Knight est le <strong>Midlane</strong> de Bilibili Gaming '
        "et MVP de la LPL. Profil, carrière et rôle aux Worlds 2026.</p>"
    ),
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": f"Fiche équipe {TEAM}"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-05",
    "date_published": "2026-11-05",
    "photo": PHOTO,
}

out = os.path.join(CONTENT, "joueur-knight.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print(f"✓ écrit {out}")
