#!/usr/bin/env python3
"""Génère content/guide-ahri.json (guide champion Ahri, page SEO evergreen)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "guide-ahri.json")

body = """<h2>Guide Ahri : la mage renarde de la Faille</h2>
<h3>Pourquoi jouer Ahri en 2026</h3>
<p>Ahri reste l'une des mages les plus jouées en mid lane. Son <strong>charme</strong> et sa mobilité en font une championne polyvalente, capable d'ouvrir un combat ou de fuir proprement.</p>
<p>Ce guide ahri couvre les runes, les builds, l'ordre des sorts et le déroulé d'une partie. Il vise le joueur qui veut <strong>progresser</strong> au mid sans dépendre d'un pic de puissance fragile.</p>
<h3>Les points forts et les limites</h3>
<p>Son atout principal est la <strong>portée</strong> de son kit : elle poke, se déplace vite et repère les cibles isolées. Sa mobilité de base reste supérieure à celle de la plupart des mages du mid.</p>
<p>Sa faiblesse tient à sa <strong>survie</strong> : sans son ultime, elle est vulnérable aux assassins et aux junglers qui campent le couloir central. Le placement prime sur l'agressivité.</p>
<h3>Le compromis pression / sécurité</h3>
<p>Ahri se joue en <strong>compromis</strong> permanent entre pression et sécurité. Une vague poussée sans vision expose immédiatement le mid à un gank, ce qui coûte souvent plus qu'un sbire manqué.</p>
<p>Ce dosage explique l'écart entre une Ahri qui domine et une Ahri qui subit le <strong>couloir</strong>. La maîtrise du tempo vaut mieux que la recherche constante du duel.</p>

<h2>Runes recommandées pour Ahri</h2>
<h3>Page principale : Domination</h3>
<p>La branche <strong>Domination</strong> soutient son style de poker-élimination. La rune clé Électrocution déclenche un burst rapide sur trois sorts, idéal pour punir une cible mal positionnée.</p>
<p>La combinaison de la <a href="/runes-league-of-legends/">page de runes</a> avec le kit d'Ahri explique pourquoi elle gagne les échanges courts. Chaque sort touché compte dans le <strong>calcul</strong> de la rune clé.</p>
<h3>Branche secondaire et éclats</h3>
<p>En secondaire, la branche <strong>Sorcellerie</strong> apporte de la pénétration et de la mana. C'est le compromis le plus stable pour tenir le mid sur 25 minutes.</p>
<p>Pour les éclats, privilégier la <strong>puissance</strong> des sorts, l'adaptatif et la résistance. Ajuster selon l'adversaire de couloir pour ne pas subir les premiers levels.</p>
<h3>Alternatives selon le matchup</h3>
<p>Contre beaucoup de mêlée, une rune clé plus <strong>défensive</strong> peut stabiliser la lane. L'objectif reste le même : survivre au couloir puis peser en milieu de partie.</p>
<p>Contre des tireurs fragiles, la version <strong>agressive</strong> prend l'avantage. Il suffit d'un échange réussi pour prendre le contrôle de la vague suivante.</p>

<h2>Builds et objets d'Ahri</h2>
<h3>Le build standard en mana</h3>
<p>L'item mana reste la <strong>base</strong> du build Ahri. Il lui donne la réserve nécessaire pour poke et gérer les vagues sans retourner à la base toutes les deux minutes.</p>
<p>Ensuite, les objets de puissance des sorts et de <strong>pénétration</strong> magique prennent le relais. La combinaison permet de tuer un tireur adverse en un combo complet en milieu de partie.</p>
<h3>L'ordre d'achat selon le tempo</h3>
<p>Le choix de l'ordre dépend surtout du <strong>tempo</strong> du couloir. Une avance précoce justifie une composante offensive, un retard impose de sécuriser la survivabilité avant tout.</p>
<p>Une première base réussie change la suite de la <strong>partie</strong> : la pression exercée sur le mid conditionne les rotations vers les objectifs.</p>
<h3>Adaptations selon la partie</h3>
<p>Face à des tanks, une pièce de <strong>pénétration</strong> en pourcentage devient prioritaire. Contre des assassins, un item défensif de mage vaut mieux qu'un troisième item offensif.</p>
<p>Les bottes se choisissent selon les <a href="/tier-list-lol/">tier list</a> et le tempo de la partie. Des bottes de magie accélèrent le snowball, des bottes <strong>résistantes</strong> sécurisent le farm.</p>

<h2>Gameplay : comment jouer Ahri au mid</h2>
<h3>Début de partie</h3>
<p>Les premiers levels servent à <strong>farmer</strong> proprement avec le Q. La priorité est de garder un couloir sain et d'éviter de perdre des sbires sur un échange inutile.</p>
<p>Une fois le niveau 6 atteint, l'ultime permet d'<strong>ouvrir</strong> ou de punir. Le charme devient alors une arme : il conditionne la réussite de tout le combat qui suit.</p>
<h3>Milieu et fin de partie</h3>
<p>Ahri brille en <strong>roaming</strong> : elle tourne vers les couloirs latéraux et les objectifs. Un charme réussi sur un carry isolé transforme une escarmouche en élimination gratuite.</p>
<p>En teamfight, elle joue en seconde ligne. Son rôle est de <strong>désorganiser</strong> la formation adverse avant que la mêlée ne s'engage, pas d'aller chercher un kill en solo.</p>
<h3>La gestion des vagues</h3>
<p>La gestion des <strong>vagues</strong> reste le vrai levier : pousser avant un objectif libère le mid pour aider ailleurs sans rien perdre au couloir.</p>
<p>Une vague gelée près de sa tour offre au contraire une <strong>sécurité</strong> maximale face à un jungler agressif, tout en gardant la lane sous contrôle.</p>

<h2>Combos et champions signature</h2>
<h3>Le combo de base</h3>
<p>Le combo de référence enchaîne le <strong>charme</strong>, puis le Q et le W pour maximiser l'Électrocution. Chaque sort doit toucher pour déclencher le bonus de la rune clé.</p>
<p>Le R sert à la fois d'<strong>engagement</strong> et de sortie. Deux charges suffisent pour entrer, tuer et repartir avant que l'adversaire ne réagisse.</p>
<h3>Matchups à connaître</h3>
<p>Face aux assassins, Ahri doit <strong>respecter</strong> sa portée et jouer sous tour. Face aux mages de poke, elle gagne en cherchant le charme plutôt qu'en duel de sorts.</p>
<p>Pour situer son style dans le méta, consulter le <a href="/guide-champions-lol/">guide des champions</a> et comparer avec les autres mages de <a href="/tier-list-lol/">la tier list</a>. La lecture des matchups reste la <strong>clé</strong> du progrès.</p>
<h3>Les erreurs fréquentes</h3>
<p>L'erreur la plus courante est d'utiliser le <strong>R</strong> pour entrer sans plan de sortie. Sans charge restante, la mage renarde n'a plus aucun moyen d'échapper à la riposte.</p>
<p>La seconde est de <strong>forcer</strong> un charme à longue distance sans vision. Un sort raté ouvre une fenêtre d'engagement que l'adversaire exploite immédiatement.</p>

<h2>Ahri en compétition : contexte Worlds</h2>
<h3>Un pick de Worlds</h3>
<p>Ahri apparaît régulièrement aux <strong>Worlds</strong>, portée par les mid laners coréens et chinois. Sa polyvalence en fait un choix sûr dans les compositions de contrôle.</p>
<p>Les équipes qui la jouent cherchent un <strong>mid stable</strong> capable de tenir la lane et de créer des picks. Le suivi des <a href="/equipes/">équipes des Worlds</a> aide à comprendre ces choix.</p>
<h3>Apprendre en regardant</h3>
<p>Les parties professionnelles montrent comment un mid gère son <strong>tempo</strong>. Regarder un pro jouer Ahri enseigne le placement et la gestion des vagues mieux qu'un guide statique.</p>
<p>Le calendrier complet se trouve sur la page du <a href="/planning/">planning des Worlds</a>. Les résultats et le <a href="/classement/">classement</a> complètent l'analyse des <strong>compositions</strong>.</p>
"""

page = {
    "slug": "guide-ahri",
    "type": "article",
    "title": "Guide Ahri LoL : runes, builds et gameplay",
    "meta_title": "Guide Ahri LoL : runes, builds et gameplay",
    "meta_description": "Guide Ahri League of Legends : runes Domination, builds, ordre des sorts et combos pour jouer la mage renarde au mid lane.",
    "h1": "Guide Ahri LoL : runes, builds et gameplay",
    "intro": "<p class=\"lead\">Ce <strong>guide ahri</strong> détaille les runes, les builds et le gameplay de la mage renarde au mid. De l'Électrocution au combo charme, tout ce qu'il faut pour jouer Ahri et gagner ses couloirs.</p>",
    "body": body,
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Page de runes LoL"},
        {"slug": "equipes", "anchor": "Équipes des Worlds LoL"},
    ],
    "date_modified": "2026-11-28",
    "date_published": "2026-11-28",
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("écrit", OUT)
