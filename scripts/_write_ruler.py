#!/usr/bin/env python3
"""Écrit content/joueur-ruler.json (fiche annuaire Worlds 2026)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

PSEUDO = "Ruler"
ROLE = "ADC"
COUNTRY = "Corée du Sud"
TEAM = "Gen.G"
TEAM_SLUG = "equipe-gen-g"
PHOTO = "/assets/img/players/ruler.webp"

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
    ("Profil de Ruler", [
        ("Le tireur d'élite de Gen.G", [
            "Ruler occupe le poste d'<strong>ADC</strong> chez Gen.G, la formation coréenne qui domine la LCK depuis plusieurs saisons. Il est considéré comme l'un des tireurs les plus complets du circuit mondial.",
            "Son nom complet est Park Jae-hyuk, et il évolue sur la scène professionnelle depuis <strong>2016</strong>, année de ses débuts avec Samsung Galaxy en LCK.",
        ]),
        ("Un palmarès parmi les plus fournis", [
            "Ruler a été sacré <strong>champion du monde en 2017</strong> avec Samsung Galaxy, au terme d'une finale remportée 3-0 face à SK Telecom T1 à Pékin.",
            "À ce titre mondial s'ajoutent une victoire au Mid-Season Invitational 2023 avec JDG et plusieurs <strong>titres de LCK</strong>. Peu d'ADC affichent une collection aussi complète.",
        ]),
        ("Une longévité rare au poste d'ADC", [
            "Peu de tireurs restent au sommet aussi longtemps. Ruler enchaîne les saisons à un niveau <strong>international</strong> depuis près d'une décennie, un exploit rare à un poste aussi dépendant de la méta.",
            "Cette longévité tient à une hygiène de préparation stricte et à une capacité constante à <strong>réapprendre</strong> les champions du moment. Chaque nouveau patch le replace dans les discussions sur les meilleurs ADC.",
        ]),
    ]),
    ("Son style de jeu", [
        ("Une mécanique de très haut niveau", [
            "Ruler se distingue par une <strong>mécanique</strong> individuelle irréprochable, en particulier dans les échanges de lane prolongés. Sa gestion des distances lui permet de gagner des duels réputés défavorables.",
            "Sa précision au clic et son placement en teamfight en font une cible difficile à atteindre pour les <strong>assassins</strong> adverses, qui doivent souvent consacrer plusieurs ressources pour le neutraliser.",
        ]),
        ("Un tireur qui prend le contrôle du tempo", [
            "Là où certains ADC se contentent de suivre le rythme imposé, Ruler <strong>oriente</strong> les rotations de son équipe. Il dicte quand la botlane doit pousser et quand elle doit reculer.",
            "Cette lecture du jeu explique pourquoi il reste performant sur des méta très différentes. Son <strong>impact</strong> dépasse largement les chiffres de dégâts.",
        ]),
        ("Une gestion de lane très méthodique", [
            "En lane, Ruler privilégie souvent un <strong>contrôle</strong> patient de la vague plutôt que des échanges risqués. Il fait durer la phase de lane jusqu'à ce que son support puisse créer l'ouverture.",
            "Ce tempo lent déroute les duos agressifs, qui doivent forcer la décision. Son taux de <strong>CS</strong> élevé lui garantit un retard nul même quand la botlane adverse domine les premiers échanges.",
        ]),
    ]),
    ("Sa carrière", [
        ("Les années Samsung et le titre de 2017", [
            "Formé à la <strong>Gen.G</strong> académie, Ruler est promu en équipe première avec Samsung Galaxy en 2017. Il devient immédiatement titulaire au poste d'ADC.",
            "Sa saison rookie culmine aux Worlds 2017, où il soulève le trophée à <strong>18 ans</strong>. Il reste l'un des plus jeunes champions du monde de l'histoire du jeu.",
        ]),
        ("L'exil chinois et le retour en Corée", [
            "Après plusieurs saisons à haut niveau mais sans titre mondial supplémentaire, Ruler rejoint la <strong>LPL</strong> et JDG en 2023. Il y remporte le MSI dès sa première année.",
            "Son retour en LCK sous les couleurs de Gen.G marque une nouvelle étape. Le tireur retrouve une structure <strong>coréenne</strong> taillée pour viser le titre mondial.",
        ]),
        ("Un leadership reconnu dans le vestiaire", [
            "Au fil des saisons, Ruler est devenu une voix écoutée de son effectif. Les jeunes joueurs de Gen.G s'appuient sur son expérience des <strong>finales</strong> internationales pour aborder les matchs couperets.",
            "Ce rôle de vétéran complète son apport individuel. Son <strong>calme</strong> en série décisive est régulièrement cité comme un facteur de stabilité pour la formation coréenne.",
        ]),
    ]),
    ("Ruler aux Worlds 2026", [
        ("Un statut de favori assumé", [
            "Avec Gen.G, Ruler aborde les Worlds 2026 dans la peau d'un <strong>favori</strong> naturel. La formation coréenne arrive avec le statut de tête de série numéro 1 de la LCK.",
            "Pour le tireur, l'enjeu est clair : ajouter un second titre mondial à un palmarès déjà exceptionnel. Une performance d'<strong>ADC</strong> décisive peut faire basculer une série entière.",
        ]),
        ("Le facteur X des séries longues", [
            "Dans les formats au meilleur des cinq manches, l'expérience de Ruler devient un atout majeur. Il a déjà disputé des <strong>finales</strong> mondiales et sait gérer la pression des matchs couperets.",
            "Son duo avec la botlane de Gen.G constitue l'une des forces offensives les plus redoutées du <strong>tournoi</strong>. Les équipes adverses devront souvent choisir entre le cibler ou le laisser libre.",
        ]),
        ("Les adversaires à surveiller sur sa route", [
            "Sur la route du titre, Ruler croisera les autres grands <strong>ADC</strong> du tournoi, notamment les tireurs chinois et coréens. Ces duels directs pèseront lourd dans les séries à élimination.",
            "Un seul teamfight mal négocié peut suffire à faire basculer une manche. Son <strong>expérience</strong> des gros rendez-vous reste son meilleur atout dans ces face-à-face.",
        ]),
    ]),
    ("Champions signature", [
        ("Jinx, son champion emblématique", [
            "Jinx est le champion le plus associé à Ruler, notamment depuis sa <strong>finale mondiale 2017</strong> remportée sur cette championne. Son positionnement à distance exploite parfaitement le kit de la tireuse.",
            "Sa maîtrise des <strong>passifs</strong> de Jinx en teamfight lui permet d'enchaîner les réinitialisations et de nettoyer les combats une fois l'avantage acquis.",
        ]),
        ("Aphelios et Xayah", [
            "Ruler a également marqué les esprits sur <strong>Aphelios</strong>, champion complexe qui exige une gestion millimétrée des armes. Son usage de la Lune pour les dégâts à distance fait référence.",
            "Xayah complète son répertoire avec un profil plus <strong>défensif</strong>. Ce choix lui offre une option fiable quand la composition adverse compte beaucoup d'engagements.",
        ]),
        ("Kai'Sa, l'option polyvalente", [
            "Kai'Sa figure parmi les picks récurrents du tireur coréen. Sa capacité à passer d'un style <strong>assassin</strong> à un style continu en fait une réponse solide à de nombreuses compositions.",
            "Le répertoire de Ruler est consultable aux côtés des autres profils du <a href=\"/joueurs/\">hub des joueurs des Worlds 2026</a>. Sa <strong>polyvalence</strong> de draft reste l'un de ses avantages les plus cités par les analystes.",
        ]),
    ]),
]

parts = [hero]
for h2, subs in sections:
    parts.append(f"<h2>{h2}</h2>")
    for h3, paras in subs:
        parts.append(f"<h3>{h3}</h3>")
        for p in paras:
            parts.append(f"<p>{p}</p>")

body = "".join(parts)

# Liens internes contextualisés (ancres exact-match, URLs propres)
body = body.replace(
    "chez Gen.G, la formation coréenne",
    'chez <a href="/equipe-gen-g/">Gen.G</a>, la formation coréenne',
    1,
)
body = body.replace(
    "Avec Gen.G, Ruler aborde",
    'Avec <a href="/equipe-gen-g/">Gen.G</a>, Ruler aborde',
    1,
)
body = body.replace(
    "Là où certains ADC se contentent",
    'Ruler figure parmi les <a href="/joueurs-a-suivre-worlds-2026/">joueurs à suivre aux Worlds 2026</a>. Là où certains ADC se contentent',
    1,
)

page = {
    "slug": "joueur-ruler",
    "type": "article",
    "silo": "equipes",
    "pseudo": PSEUDO,
    "role": ROLE,
    "country": COUNTRY,
    "team_code": "GEN",
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": f"{PSEUDO} — Joueur League of Legends ({TEAM})",
    "meta_title": f"{PSEUDO} : ADC de {TEAM} | esport-lol",
    "meta_description": (
        "Ruler, ADC champion du monde 2017, désormais titulaire chez Gen.G. Profil, "
        "palmarès, style de jeu et rôle aux Worlds 2026."
    ),
    "h1": PSEUDO,
    "_keyword": PSEUDO,
    "intro": (
        '<p class="lead">Ruler est l\'<strong>ADC</strong> de Gen.G et champion du monde 2017 '
        "avec Samsung Galaxy. Profil, palmarès et rôle aux Worlds 2026.</p>"
    ),
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": f"Fiche équipe {TEAM}"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
        {"slug": "joueur-chovy", "anchor": "Chovy, le midlaner de Gen.G"},
    ],
    "date_modified": "2026-10-28",
    "date_published": "2026-10-28",
    "photo": PHOTO,
}

print("meta_title:", len(page["meta_title"]), repr(page["meta_title"]))
print("meta_description:", len(page["meta_description"]), repr(page["meta_description"]))
print("intro words:", len(page["intro"].replace("<p class=\"lead\">", " ").replace("<strong>", " ").replace("</strong>", " ").split()))

with open(os.path.join(CONTENT, "joueur-ruler.json"), "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("✓ content/joueur-ruler.json écrit")
