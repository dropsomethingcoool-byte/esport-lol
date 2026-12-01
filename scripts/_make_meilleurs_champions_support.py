#!/usr/bin/env python3
"""Génère content/meilleurs-champions-support.json (page guide rôle Support).

Rédaction evergreen à partir de la connaissance LoL : aucun chiffre inventé,
aucun taux de victoire fabriqué. Écrit le JSON via json.dump (échappement auto).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "meilleurs-champions-support.json")
TODAY = "2026-11-20"

SLUG = "meilleurs-champions-support"
KW = "meilleurs champions support"

TITLE = "Meilleurs champions support LoL : le guide 2026"
META_TITLE = "Meilleurs champions support LoL : guide 2026"
META_DESCRIPTION = (
    "Quels sont les meilleurs champions support sur LoL ? Engage, enchanters, "
    "tanks et mages : profils, forces, draft et réflexes pour dominer la bot lane."
)

INTRO = (
    '<p class="lead">Les <strong>meilleurs champions support</strong> de League of Legends '
    "ne se résument pas à une liste de noms : le rôle se joue sur quatre profils distincts. "
    "Ce guide explique chaque famille, ses forces réelles et la façon de choisir son pick "
    "selon la bot lane adverse.</p>"
)

H = []


def h2(t):
    H.append(f"<h2>{t}</h2>")


def h3(t):
    H.append(f"<h3>{t}</h3>")


def p(t):
    H.append(f"<p>{t}</p>")


# --------------------------------------------------------------------------
h2("Qu'est-ce qu'un bon champion support sur LoL")

h3("Un rôle qui dicte le tempo de la bot lane")
p(
    "Le support est le rôle qui <strong>gouverne</strong> les trois premières vagues de sbires "
    "en bot lane. Son positionnement, sa pression et ses sorts décident si l'ADC farme "
    "tranquillement ou subit un freeze adverse."
)
p(
    "Cette influence ne s'arrête pas à la lane. Un support qui bouge le premier libère son "
    "jungler et sécurise le <strong>premier dragon</strong>, souvent l'objectif le plus "
    "déterminant de la partie."
)

h3("Les quatre familles de supports")
p(
    "L'engage regroupe les champions qui ouvrent le combat, comme Leona ou Nautilus. "
    "L'<strong>enchanter</strong> soigne et amplifie son équipe : Lulu, Janna, Soraka en sont "
    "les figures."
)
p(
    "Les tanks protecteurs absorbent et sécurisent la portée, à l'image de Braum ou Tahm Kench. "
    "Les <strong>mages support</strong>, tels Brand ou Zyra, apportent des dégâts bruts là où "
    "les trois autres familles misent sur l'utilité."
)

h3("Les trois qualités qui font la différence")
p(
    "Un bon champion support combine une <strong>ouverture</strong> fiable, une capacité à "
    "protéger son carry et une utilité même en retard. Cette dernière qualité est la plus "
    "sous-estimée du rôle."
)
p(
    "Un support n'a pas besoin d'or pour peser. Sa <strong>valeur</strong> se mesure à la "
    "vision qu'il installe et aux combats qu'il déclenche, pas à son nombre de dégâts en fin "
    "de partie."
)

# --------------------------------------------------------------------------
h2("Les meilleurs champions support par profil")

h3("Les supports d'engage : Leona, Nautilus, Rakan")
p(
    "Leona reste la référence de l'<strong>engage</strong> pur. Son combo de contrôle bloque "
    "une cible assez longtemps pour que deux joueurs la suppriment sans réponse possible."
)
p(
    "Nautilus offre le même profil avec un <strong>lock</strong> encore plus simple à placer "
    "et une résistance supérieure. Rakan, lui, échange un peu de tankyness contre une mobilité "
    "qui lui permet d'engager puis de ressortir."
)

h3("Les enchanters : Lulu, Janna, Milio")
p(
    "Lulu est l'<strong>enchanter</strong> la plus polyvalente. Elle amplifie les dégâts d'un "
    "hypercarry, le protège d'un dive et ralentit les poursuivants avec un seul kit."
)
p(
    "Janna excelle contre les engages grâce à son <strong>désengage</strong> et son bouclier. "
    "Milio apporte une portée supplémentaire qui change le calcul des trades en bot lane."
)

h3("Les tanks protecteurs : Braum, Tahm Kench, Alistar")
p(
    "Braum transforme un ADC fragile en <strong>réceptacle</strong> de bouclier permanent. Son "
    "passif rend chaque auto-attaque alliée dangereuse dès les premiers niveaux."
)
p(
    "Tahm Kench est le <strong>filet de sécurité</strong> le plus direct du jeu : il avale son "
    "carry pour l'extraire d'un dive. Alistar combine engage et capacité à encaisser un "
    "combat d'équipe entier."
)

h3("Les mages : Brand, Zyra, Vel'Koz")
p(
    "Brand est le support <strong>mago</strong> le plus punitif en lane. Sa pression de zone "
    "empêche l'adversaire de stationner près de ses sbires, même sans soutien de son ADC."
)
p(
    "Zyra convertit chaque vague en <strong>terrain</strong> hostile grâce à ses plantes. "
    "Cette famille de supports compense une protection faible par une pression offensive "
    "immédiate."
)

# --------------------------------------------------------------------------
h2("Choisir son support selon la draft")

h3("Analyser la bot lane adverse")
p(
    "Face à une bot lane <strong>agressive</strong> type Draven-Leona, un enchanter fragile "
    "souffre. Un tank protecteur ou Janna annule au contraire la menace d'engage dès la "
    "première seconde."
)
p(
    "Face à une bot lane passsive d'enchanters, un support d'<strong>engage</strong> prend "
    "l'ascendant. L'adversaire devra céder la pression de sbires s'il ne peut pas tenir la "
    "position."
)

h3("Regarder la composition de son équipe")
p(
    "Si votre équipe aligne déjà deux sources de dégâts, un <strong>tank</strong> ou un "
    "enchanter protège mieux la menace existante. Ajouter un troisième carry dégarnit la "
    "première ligne."
)
p(
    "À l'inverse, une composition clairement défensive manque de <strong>dégâts</strong>. "
    "Un mage support y trouve sa place, à condition d'accepter une protection réduite."
)

h3("Synchroniser avec son ADC")
p(
    "Une Lulu associée à Kog'Maw crée l'une des duos les plus <strong>cohérents</strong> du "
    "jeu : le buff de vitesse et le bouclier amplifient exactement ce que l'ADC force. "
    "Ce duo est détaillé dans le guide des <a href=\"/meilleurs-champions-adc/\">meilleurs "
    "champions ADC</a>."
)
p(
    "L'inverse coûte cher. Un <strong>engage</strong> sec accompagné d'un ADC passif ne "
    "convertit jamais ses ouvertures, et le support se retrouve à engager seul."
)

# --------------------------------------------------------------------------
h2("Runes, objets et réflexes de support")

h3("Les runes selon le profil")
p(
    "Les supports d'engage privilégient l'arbre de <strong>résolution</strong>, avec Aftershock "
    "pour encaisser le focus après une ouverture. Le détail des pages se trouve dans le guide "
    "des <a href=\"/runes-league-of-legends/\">runes League of Legends</a>."
)
p(
    "Les enchanters choisissent <strong>Guardian</strong> ou Aery selon la menace, avec "
    "l'arbre d'inspiration pour la réduction de temps de recharge des sorts d'invocateur."
)

h3("Les objets qui comptent vraiment")
p(
    "L'<strong>Oeil du berger</strong> et l'équivalent en gems restent le cœur du build. "
    "Sans objet de vision, un support prive son équipe de l'information la plus utile de la "
    "partie."
)
p(
    "Les <strong>actifs</strong> défensifs — Locket, Redemption, Mikael — changent l'issue "
    "des combats d'équipe. Le guide des <a href=\"/builds-lol/\">builds LoL</a> détaille les "
    "objets qui prolongent réellement l'impact d'un support."
)

h3("Les réflexes qui séparent deux supports")
p(
    "Placer une balise en <strong>entrée de rivière</strong> avant chaque objectif vaut plus "
    "qu'un kill en lane. Cette information transforme la lecture du combat d'équipe à venir."
)
p(
    "Regarder la <strong>minimap</strong> à chaque vague de sbires coûte zéro effort et "
    "détecte un jungler qui rotte. C'est la compétence la plus rentable du rôle."
)

# --------------------------------------------------------------------------
h2("Progresser en support : les erreurs qui coûtent")

h3("Rester collé à son ADC toute la partie")
p(
    "Après la destruction de la première tour, un support immobile devient un <strong>poids</strong> "
    "pour son équipe. Il doit suivre le joueur le plus susceptible de convertir un avantage."
)
p(
    "Cette bascule dépend de l'état de la partie, pas d'une règle fixe. Un mid en avance "
    "justifie plus d'investissement qu'un ADC passif, <strong>même</strong> bien farmé."
)

h3("Négliger les combats avant objectif")
p(
    "Se présenter sur le <strong>Baron</strong> cinq secondes avant ne laisse pas le temps de "
    "poser la vision. Un support en retard prive son équipe de la seule chose qu'elle ne "
    "pouvait pas acheter."
)
p(
    "Réserver un temps de <strong>rotation</strong> pour les objectifs neutres évite les "
    "engagements à l'aveugle. La lecture des timers est aussi vitale que les mécaniques de "
    "champion."
)

h3("Ne jouer qu'un seul champion")
p(
    "Un support mono-champion s'expose à chaque <strong>draft</strong> adverse. Trois champions "
    "couvrant engage, protection et dégâts suffisent à répondre à presque toutes les "
    "situations."
)
p(
    "Le style de jeu se transfère d'un champion à l'autre. Apprendre le <strong>positionnement</strong> "
    "compte davantage que d'accumuler des picks."
)

# --------------------------------------------------------------------------
h2("Consolider ses bases : les pages à lire ensuite")

h3("Élargir à tous les rôles")
p(
    "Le support se comprend mieux en connaissant les autres rôles. Le guide des "
    "<a href=\"/meilleurs-champions-top/\">meilleurs champions top</a> et celui des "
    "<a href=\"/meilleurs-champions-jungle/\">meilleurs champions jungle</a> expliquent les "
    "priorités des <strong>laners</strong> qui viennent vous aider."
)
p(
    "Comparer les rôles permet d'anticiper les rotations adverses. Un jungler qui vient "
    "contre vous agit souvent selon les mêmes <strong>timings</strong> que ceux décrits pour "
    "son propre rôle."
)

h3("Suivre la scène Worlds 2026")
p(
    "Les Worlds 2026 restent la meilleure école pour observer ce que fait un support pro en "
    "<strong>phase finale</strong>. Les compositions y sont plus structurées qu'en classée."
)
p(
    "Le guide des <a href=\"/meilleurs-champions-worlds/\">meilleurs champions des Worlds</a> "
    "recense les picks réellement joués par les équipes qualifiées, ce qui complète utilement "
    "cette liste <strong>evergreen</strong>."
)

BODY = "\n".join(H)

pages = {
    "slug": SLUG,
    "type": "article",
    "silo": "blog",
    "title": TITLE,
    "meta_title": META_TITLE,
    "meta_description": META_DESCRIPTION,
    "h1": "Meilleurs champions support LoL",
    "intro": INTRO,
    "body": BODY,
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "meilleurs-champions-jungle", "anchor": "Meilleurs champions jungle"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
    "_keyword": KW,
}

assert len(META_TITLE) <= 60, len(META_TITLE)
assert len(META_DESCRIPTION) <= 160, len(META_DESCRIPTION)

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)
print("écrit", OUT)
