import json
from html.parser import HTMLParser

P = "JackeyLove"
ROLE = "ADC"
TEAM = "Top Esports"
TEAM_SLUG = "equipe-top-esports"
COUNTRY = "Chine"
PHOTO = "/assets/img/players/jackeylove.webp"

hero = (
    '<div class="player-hero"><img class="player-photo" src="%s" alt="JackeyLove, ADC de Top Esports — Worlds 2026" loading="lazy">'
    '<div class="player-hero-meta"><span class="player-name">JackeyLove</span><ul class="player-facts">'
    '<li><span>Rôle</span>ADC</li>'
    '<li><span>Équipe</span><a href="/%s/">Top Esports</a></li>'
    '<li><span>Pays</span>Chine</li>'
    '</ul></div></div>'
) % (PHOTO, TEAM_SLUG)


def h2(t):
    return "<h2>%s</h2>" % t


def h3(t):
    return "<h3>%s</h3>" % t


def p(txt):
    return "<p>%s</p>" % txt


sections = []

# 1. Profil
sections.append(h2("Profil de JackeyLove"))
sections.append(h3("Le tireur vedette de Top Esports"))
sections.append(p(
    "JackeyLove occupe le poste d'<strong>ADC</strong> chez <a href=\"/%s/\">Top Esports</a>, le club chinois qui le fait jouer au plus haut niveau de la LPL. "
    "Il est l'un des rares tireurs chinois à avoir soulevé le trophée de champion du monde." % TEAM_SLUG
))
sections.append(p(
    "Son vrai nom est Yu Wen-Bo. Il a commencé à se faire connaître très jeune sur les serveurs chinois, avant de rejoindre une structure "
    "professionnelle alors qu'il n'était encore qu'un <strong>adolescent</strong>."
))
sections.append(h3("Un champion du monde 2018"))
sections.append(p(
    "JackeyLove a été sacré <strong>champion du monde en 2018</strong> avec Invictus Gaming, le premier titre mondial de l'histoire de la LPL. "
    "À l'époque, il disputait sa première saison complète au plus haut niveau."
))
sections.append(p(
    "Cette finale reste un moment fondateur pour la scène chinoise. Le tireur y a joué un rôle <strong>central</strong>, sans se cacher derrière ses coéquipiers "
    "plus expérimentés."
))
sections.append(h3("Une longévité rare au poste d'ADC"))
sections.append(p(
    "Peu de tireurs restent compétitifs aussi longtemps. JackeyLove enchaîne les saisons au sommet de la <strong>LPL</strong>, avec des passages "
    "en finale de championnat et des qualifications régulières aux compétitions internationales."
))
sections.append(p(
    "Cette régularité tient à une adaptation constante aux <strong>métas</strong> successifs. Là où beaucoup d'ADC disparaissent après un changement "
    "de saison, il continue de figurer parmi les références du poste."
))

# 2. Style de jeu
sections.append(h2("Le style de jeu de JackeyLove"))
sections.append(h3("Une agressivité assumée en lane"))
sections.append(p(
    "JackeyLove est connu pour son approche <strong>offensive</strong> de la botlane. Il cherche l'échange de sorts dès les premières vagues de sbires, "
    "quitte à prendre des risques que d'autres tireurs éviteraient."
))
sections.append(p(
    "Ce tempérament impose un rythme élevé à la partie. Son support doit suivre ce <strong>tempo</strong>, et les drafts de son équipe sont souvent "
    "construites pour exploiter cette pression précoce."
))
sections.append(h3("Le positionnement en teamfight"))
sections.append(p(
    "En combat d'équipe, JackeyLove privilégie la <strong>portée</strong> maximale de son champion. Il reste en retrait tant que les sorts d'engagement "
    "adverses n'ont pas été utilisés, puis avance pour délivrer ses dégâts."
))
sections.append(p(
    "Cette patience contraste avec son agressivité en lane. Le contraste est <strong>volontaire</strong> et explique pourquoi il reste dangereux "
    "même dans les séries longues où la moindre erreur se paie."
))
sections.append(h3("Un joueur clé dans la draft"))
sections.append(p(
    "Son répertoire de champions conditionne une partie des choix de Top Esports. Le staff peut orienter la draft vers une composition de "
    "<strong>dégâts continus</strong> ou vers un profil plus orienté burst selon le pick retenu."
))
sections.append(p(
    "Cette flexibilité est un avantage réel en série au meilleur des cinq manches. Elle empêche les adversaires de <strong>cibler</strong> un seul "
    "plan de ban évident."
))

# 3. Carrière
sections.append(h2("La carrière de JackeyLove"))
sections.append(h3("Des débuts précoces sur la scène chinoise"))
sections.append(p(
    "JackeyLove est arrivé chez Invictus Gaming avec l'étiquette de grand <strong>espoir</strong> du poste de tireur. Le club misait sur lui pour "
    "reconstruire une botlane compétitive."
))
sections.append(p(
    "Il a dû attendre ses <strong>18 ans</strong> pour disputer ses premiers matchs officiels en LPL, la réglementation interdisant alors aux mineurs "
    "de jouer dans le championnat."
))
sections.append(h3("Le titre mondial avec Invictus Gaming"))
sections.append(p(
    "Les Worlds 2018 restent le sommet de son palmarès. Invictus Gaming a dominé la compétition et JackeyLove a disputé la <strong>finale</strong> "
    "face à une formation européenne."
))
sections.append(p(
    "Ce titre a changé son statut. Il est passé d'espoir prometteur à <strong>champion du monde</strong>, avec la pression et les attentes "
    "qui accompagnent ce genre de consécration."
))
sections.append(h3("Le transfert vers Top Esports"))
sections.append(p(
    "Après plusieurs saisons chez Invictus Gaming, JackeyLove a rejoint <strong>Top Esports</strong>. Ce changement de structure lui a offert "
    "un nouveau projet autour d'un effectif ambitieux."
))
sections.append(p(
    "Avec Top Esports, il a retrouvé les phases finales de la LPL et les compétitions internationales. Le détail de son effectif est disponible "
    "sur <a href=\"/%s/\">la fiche de Top Esports</a>." % TEAM_SLUG
))

# 4. Worlds 2026
sections.append(h2("JackeyLove aux Worlds 2026"))
sections.append(h3("Un outsider crédible au poste de tireur"))
sections.append(p(
    "Avec Top Esports, JackeyLove aborde les Worlds 2026 sans l'étiquette de favori absolu. Sa <strong>crédibilité</strong> vient de son expérience "
    "des grandes scènes plutôt que d'un statut de tête de série."
))
sections.append(p(
    "Ce positionnement peut lui convenir. Moins attendu, il dispose d'une <strong>liberté</strong> de jeu plus grande que les tireurs des équipes "
    "systématiquement ciblées par les analystes."
))
sections.append(h3("Le poids de l'expérience dans les séries"))
sections.append(p(
    "Dans les formats longs, JackeyLove sait gérer la <strong>pression</strong> d'une manche décisive. Il a déjà disputé une finale mondiale et "
    "connaît le rythme particulier des matchs éliminatoires."
))
sections.append(p(
    "Cette expérience se traduit par des choix plus sobres quand la partie se resserre. Il fait partie des noms cités parmi les "
    "<a href=\"/joueurs-a-suivre-worlds-2026/\">joueurs à suivre aux Worlds 2026</a>."
))
sections.append(h3("Les duels face aux autres ADC du tournoi"))
sections.append(p(
    "Sur sa route, JackeyLove croisera des tireurs coréens et européens de très haut niveau. Ces <strong>face-à-face</strong> en botlane pèseront "
    "lourd dans chaque série."
))
sections.append(p(
    "Un seul teamfight mal négocié peut faire basculer une manche. Son <strong>expérience</strong> des finales reste son meilleur atout dans "
    "ces rendez-vous à fort enjeu."
))

# 5. Champions signature
sections.append(h2("Les champions signature de JackeyLove"))
sections.append(h3("Kai'Sa, son champion emblématique"))
sections.append(p(
    "Kai'Sa est le champion le plus associé à JackeyLove. Son profil d'<strong>assassin</strong> mobile colle à son style agressif et lui permet "
    "de punir les mauvais placements adverses."
))
sections.append(p(
    "Ce pick revient régulièrement sous sa main dans les matchs à enjeu. Sa <strong>maîtrise</strong> des repositionnements en fait une menace "
    "constante pour les backlines."
))
sections.append(h3("Caitlyn et la pression en lane"))
sections.append(p(
    "Caitlyn complète son répertoire avec une <strong>portée</strong> initiale qui colle à son envie d'imposer un rythme en lane. Il l'utilise "
    "pour contrôler la vague et prendre l'initiative."
))
sections.append(p(
    "Cette option est particulièrement utile face aux duos qui cherchent à subir la lane. Elle donne à Top Esports une <strong>réponse</strong> "
    "directe aux botlanes passives."
))
sections.append(h3("Jinx et les compositions de teamfight"))
sections.append(p(
    "Jinx offre un registre très différent, centré sur les <strong>teamfights</strong> longs. Ses réinitialisations passives peuvent nettoyer "
    "un combat entamé par ses coéquipiers."
))
sections.append(p(
    "L'ensemble de ces profils est consultable dans le <a href=\"/joueurs/\">hub des joueurs des Worlds 2026</a>. Sa <strong>profondeur</strong> "
    "de répertoire reste l'un de ses avantages les plus cités par les analystes."
))

body = hero + "".join(sections)

data = {
    "slug": "joueur-jackeylove",
    "type": "article",
    "silo": "equipes",
    "pseudo": P,
    "role": ROLE,
    "country": COUNTRY,
    "team_code": "TES",
    "team_name": TEAM,
    "team_slug": TEAM_SLUG,
    "title": "JackeyLove — Joueur League of Legends (Top Esports)",
    "meta_title": "JackeyLove : ADC de Top Esports | esport-lol",
    "meta_description": "JackeyLove, ADC de Top Esports et champion du monde 2018. Profil, style de jeu, carrière et rôle aux Worlds 2026 du tireur chinois.",
    "h1": P,
    "_keyword": P,
    "intro": '<p class="lead">JackeyLove est l\'<strong>ADC</strong> de Top Esports et champion du monde 2018 avec Invictus Gaming. Profil, palmarès et rôle aux Worlds 2026.</p>',
    "body": body,
    "related": [
        {"slug": "joueurs", "anchor": "Tous les joueurs des Worlds"},
        {"slug": TEAM_SLUG, "anchor": "Fiche équipe Top Esports"},
        {"slug": "joueurs-a-suivre-worlds-2026", "anchor": "Joueurs à suivre aux Worlds 2026"},
    ],
    "date_modified": "2026-11-04",
    "date_published": "2026-11-04",
    "photo": PHOTO,
}

json.dump(data, open("content/joueur-jackeylove.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("meta_title len", len(data["meta_title"]))
print("meta_desc len", len(data["meta_description"]))
print("intro words", len(data["intro"].replace("<p class=\"lead\">", "").replace("</p>", "").split()))


class TextP(HTMLParser):
    def __init__(self):
        super().__init__()
        self.txt = []

    def handle_data(self, d):
        self.txt.append(d)


tp = TextP()
tp.feed(body)
print("body words", len(" ".join(tp.txt).split()))
