#!/usr/bin/env python3
"""Génère content/guide-lee-sin.json (guide Lee Sin) + l'ajoute au hub blog (idempotent)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "content", "guide-lee-sin.json")
BLOG = os.path.join(ROOT, "content", "blog.json")
TODAY = "2026-11-29"

INTRO = (
    '<p class="lead">Ce <strong>guide lee sin</strong> détaille les runes, les builds et le '
    "gameplay du moine aveugle de la jungle. Des runes de la <strong>Domination</strong> au combo "
    "sonique, tout ce qu'il faut pour jouer Lee Sin sans perdre le tempo.</p>"
)

BODY = """<h2>Guide Lee Sin : le moine aveugle de la jungle</h2>
<h3>Pourquoi jouer Lee Sin en 2026</h3>
<p>Lee Sin reste l'un des junglers les plus joués de League of Legends. Son <strong>tempo</strong> très précoce et sa mobilité en font un champion capable de peser sur la carte dès les premières minutes.</p>
<p>Ce guide lee sin couvre les runes, les builds, l'ordre des sorts et le déroulé d'une partie. Il vise le joueur qui veut <strong>impacter</strong> la carte sans attendre une montée en puissance tardive.</p>
<h3>Les points forts et les limites</h3>
<p>Son atout principal est la <strong>mobilité</strong> : le Q qui se relance et le W sur sbire ou balise lui offrent des repositionnements impossibles à la plupart des junglers du jeu.</p>
<p>Sa faiblesse tient à sa <strong>courbe</strong> : passé le milieu de partie, il perd en puissance brute et doit convertir son avance avant que l'adversaire ne s'équipe.</p>
<h3>Le piège du champion spectaculaire</h3>
<p>Lee Sin attire les montages et les insecs réussis. Un joueur qui <strong>cherche</strong> le flashy plutôt que le gain net se retrouve souvent inutile après une avance initiale gâchée.</p>
<p>La maîtrise du clear et des <a href="/runes-league-of-legends/">runes League of Legends</a> compte davantage que le geste technique. Le temps de trajet perdu se paie en <strong>objectifs</strong>.</p>
<h2>Runes recommandées pour Lee Sin</h2>
<h3>Page principale : Domination</h3>
<p>La branche <strong>Domination</strong> soutient son style d'assassin précoce. Électrocution déclenche un burst sur trois sorts, idéal pour punir un mid ou un top trop avancé.</p>
<p>Le duo doit s'appuyer sur le <strong>Q</strong> et l'auto-attaque pour déclencher la rune clé. Chaque sort touché compte dans le calcul du burst.</p>
<h3>Précision et impact réels</h3>
<p>Certains joueurs préfèrent la branche <strong>Précision</strong> avec Conquérant, plus stable en teamfight prolongé. Le choix dépend du rôle que l'on veut tenir en milieu de partie.</p>
<p>L'Électrocution reste la référence pour les joueurs qui veulent <strong>fermer</strong> les parties rapidement, avant l'échelle adverse.</p>
<h3>Branche secondaire et éclats</h3>
<p>La branche secondaire <strong>Précision</strong> apporte Triomphe pour survivre aux échanges et un gain de ténacité. Les éclats d'attaque, d'armure et de résistance magique complètent la page.</p>
<p>Cette combinaison renforce la <strong>durabilité</strong> d'un champion qui plonge au cœur du combat. Elle évite de mourir sur le premier contrôle subi.</p>
<h2>Build et objets clés de Lee Sin</h2>
<h3>Les premiers objets</h3>
<p>La première base passe par un objet de <strong>ténacité</strong> et un composant de dégâts. Le but est de sortir du premier clear avec assez de présence pour contester la rivière.</p>
<p>Un <strong>retour</strong> raté en début de partie coûte un Drake ou un Héraut. La règle reste simple : ne jamais combattre sans objet de combat.</p>
<h3>Objets mythiques et légendaires</h3>
<p>Ensuite, Lee Sin privilégie les objets à forte <strong>pénétration</strong>. Les objets de dégâts physiques augmentent son impact sur les cibles fragiles du mid et de la botlane.</p>
<p>Une <strong>lame</strong> ou un objet à chance de coup critique accélère son clear, mais elle retarde ses vrais pics. Le compromis se paie sur les objectifs suivants.</p>
<h3>Quand acheter des objets défensifs</h3>
<p>Face à une équipe à fort <strong>burst</strong>, un objet défensif sauve la partie. Une seule pièce d'armure peut transformer un plongeon suicidaire en engage victorieux.</p>
<p>La décision se prend au troisième objet. Choisir trop tôt un <strong>objet</strong> défensif coupe net la fenêtre d'impact du moine.</p>
<h2>Compétences, ordre de sorts et combos</h2>
<h3>Le kit du moine</h3>
<p>Le <strong>passif</strong> restaure de l'énergie après chaque sort, ce qui permet d'enchaîner les compétences sans temps mort. Le Q est une projection qui se relance pour engager à distance.</p>
<p>Le <strong>W</strong> protège et repositionne, tandis que l'E révèle et ralentit. L'ultime R projette un adversaire sur les autres, pivot de tout engage réussi.</p>
<h3>Ordre des sorts</h3>
<p>Le <strong>Q</strong> progresse en premier pour maximiser les dégâts et le clear. Le W passe en second, car il apporte survie et mobilité de dash.</p>
<p>L'<strong>E</strong> monte en dernier, faute de dégâts comparables. L'ultime prend un point à chaque occasion, car son rôle dans le combat est décisif.</p>
<h3>Combos essentiels</h3>
<p>Le combo de base enchaîne <strong>Q</strong>, résonance du Q, puis E ralentissant et attaques pour finir. Sa simplicité en fait le pilier du plan de jeu.</p>
<p>L'insec consiste à repositionner l'adversaire avec le <strong>flash</strong> puis l'ultime. Ce geste demande une maîtrise du timing et ne doit jamais se substituer à un engage plus sûr.</p>
<h2>Lee Sin dans la jungle : clear et rotations</h2>
<h3>Le premier clear</h3>
<p>Lee Sin possède un clear rapide mais <strong>énergivore</strong>. La priorité est de finir les camps principaux avant la première rotation en rivière pour ne pas être surpris.</p>
<p>Chaque camp perdu se traduit par un <strong>retard</strong> sur l'adversaire. Le jungle se joue d'abord sur la lecture des points de passage.</p>
<h3>Le gank réussi</h3>
<p>Le <strong>Q</strong> posé à distance sécurise l'approche. Un gank commence par la vision des bushes et un angle d'attaque depuis la rivière, jamais par un face-à-face.</p>
<p>Une fois l'adversaire ralenti, le <strong>W</strong> sur sbire permet de se replier sur une position sûre. La sortie du gank pèse autant que son entrée.</p>
<h3>Contrôler les objectifs</h3>
<p>Le <strong>Héraut</strong> reste la priorité du moine en début de partie. Sa mobilité permet de poser une pression sur deux couloirs à la fois.</p>
<p>Le <strong>Drake</strong> vient ensuite, quand une lane est libre. Le <a href="/classement/">classement</a> des Worlds rappelle qu'un objectif monétisé vaut mieux qu'un kill isolé.</p>
<h2>Lee Sin aux Worlds 2026</h2>
<h3>Un pick de draft</h3>
<p>Aux Worlds 2026, Lee Sin apparaît régulièrement en phase de <strong>draft</strong>. Les équipes l'utilisent pour imposer un tempo fort contre des compositions plus lentes.</p>
<p>Le <a href="/planning/">planning des Worlds</a> montre combien de matchs se décident sur ce type de jungle d'engage. Le pick reste surtout <strong>réservé</strong> aux joueurs qui le maîtrisent.</p>
<h3>Les joueurs de référence</h3>
<p>Le champion est associé à des <strong>junglers</strong> coréens et chinois réputés pour leur lecture de carte. Le <a href="/joueurs/">hub des joueurs</a> recense les profils à suivre.</p>
<p>Copier le jeu d'un professionnel sans son niveau d'<strong>exécution</strong> conduit rarement au succès. La démarche vaut surtout pour la prise de décision.</p>
<h3>Ce qu'il faut retenir de la méta compétitive</h3>
<p>En compétition, Lee Sin sert de <strong>couteau</strong> qui ouvre les combats avant les objectifs. Son rôle est de créer un premier avantage, pas de porter la partie seul.</p>
<p>Le <a href="/classement/">classement</a> des meilleures équipes confirme la place du champion dans les drafts de jeu précoce. La tier list LoL nuance toutefois son usage selon le <strong>patch</strong>.</p>
<h2>Conseils pour progresser avec Lee Sin</h2>
<h3>Les erreurs à éviter</h3>
<p>La première erreur est de <strong>forcer</strong> un gank au lieu de farmer un camp disponible. Un moine qui se déplace sans intention perd son avance sur la carte.</p>
<p>La deuxième est d'ignorer la <strong>vision</strong>. Sans ward posée, chaque approche en rivière devient une loterie, surtout face à un adversaire qui camp.</p>
<h3>Travailler son tempo</h3>
<p>La clé du progrès est la régularité du <strong>tempo</strong>. Revenir au camp dès que la note d'objectif est prise évite les temps morts.</p>
<p>Une routine simple — clear, gank, retour — suffit à <strong>progresser</strong> en classée. La répétition forge une lecture de carte fiable.</p>
<h3>Quelques champions pour comparer</h3>
<p>Comparer Lee Sin à des alternatives aide à choisir selon la <strong>draft</strong>. Le <a href="/meilleurs-champions-jungle/">guide des champions jungle</a> détaille les profils voisins du moine.</p>
<p>Un jungler comme Vi offre un engage plus simple, tandis qu'un Master Yi menace davantage en fin de partie. Le moine, lui, s'impose par son <strong>équilibre</strong>.</p>
"""

PAGE = {
    "slug": "guide-lee-sin",
    "type": "article",
    "silo": "blog",
    "_keyword": "guide lee sin",
    "title": "Guide Lee Sin LoL : runes, builds et gameplay",
    "meta_title": "Guide Lee Sin LoL : runes, builds et gameplay",
    "meta_description": "Guide Lee Sin League of Legends : runes Domination, builds, ordre des sorts et combos pour jouer le moine aveugle de la jungle.",
    "h1": "Guide Lee Sin LoL",
    "intro": INTRO,
    "body": BODY,
    "related": [
        {"slug": "meilleurs-champions-jungle", "anchor": "Meilleurs champions jungle LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
}

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(PAGE, f, ensure_ascii=False, indent=2)
print("✓ content/guide-lee-sin.json écrit")

# --- Hub blog : ajout dans « Derniers guides publiés » ---
ITEM = (
    '<p><a href="/guide-lee-sin/">Guide Lee Sin LoL</a> — runes, builds et combos '
    "pour <strong>dominer</strong> la jungle avec le moine aveugle.</p>"
)
with open(BLOG, encoding="utf-8") as f:
    blog = json.load(f)
if "/guide-lee-sin/" in blog["body"]:
    print("blog : déjà présent")
else:
    anchor = "<h2>Derniers guides publiés</h2>"
    assert anchor in blog["body"], "ancre blog introuvable"
    blog["body"] = blog["body"].replace(anchor, anchor + ITEM, 1)
    blog["date_modified"] = TODAY
    with open(BLOG, "w", encoding="utf-8") as f:
        json.dump(blog, f, ensure_ascii=False, indent=2)
    print("✓ blog.json mis à jour")
