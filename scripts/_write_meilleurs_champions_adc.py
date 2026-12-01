#!/usr/bin/env python3
"""Écrit content/meilleurs-champions-adc.json (page SEO « meilleurs champions adc »).

Pattern calqué sur meilleurs-champions-mid.json / -jungle.json :
H2 → ≥2 H3, ≥2 <p> par H3, <60 mots, exactement 1 <strong> par <p>.
Body cible ~1150 mots (< 1400 imposé par validate_seo.py).
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "content", "meilleurs-champions-adc.json")

SLUG = "meilleurs-champions-adc"
KEYWORD = "meilleurs champions adc"
TODAY = "2026-11-19"

BODY = """
<h2>Ce qui fait un bon champion ADC sur LoL</h2>
<h3>L'ADC, moteur de dégâts à distance</h3>
<p>L'ADC est le rôle qui produit le plus de <strong>dégâts</strong> physiques continus sur la durée d'un combat. Sa valeur ne se juge pas à la première seconde, mais sur les dix suivantes.</p>
<p>Cette spécialisation impose une dépendance forte à l'équipe. Sans front line pour absorber l'engage, un <strong>ADC</strong> même très bien farmé ne peut pas s'exprimer.</p>
<h3>Les trois qualités qui comptent</h3>
<p>Un bon champion ADC combine une <strong>portée</strong> exploitable, un pic de puissance clair et une capacité à survivre au dive. Ces trois axes déterminent sa place réelle dans la méta.</p>
<p>Le pic de puissance arrive en premier : savoir quand l'on devient fort évite les combats inutiles. Un ADC qui respecte son <strong>timing</strong> double son impact sans changer de build.</p>
<h3>Le piège du champion le plus joué</h3>
<p>Le pick le mieux classé de la <a href="/tier-list-lol/">tier list LoL</a> ne garantit <strong>rien</strong> entre vos mains. Un champion exigeant mal maîtrisé perd son avantage dès le premier trade raté.</p>
<p>Mieux vaut un ADC que vous savez <strong>kiter</strong> qu'un pick théoriquement supérieur. La maîtrise du positionnement pèse plus lourd qu'un écart de statistiques brutes.</p>

<h2>Les meilleurs champions ADC par profil</h2>
<h3>Les hypercarry, rois de la fin de partie</h3>
<p>Jinx, Kog'Maw, Vayne et Aphelios écrasent les combats d'équipe une fois leur <strong>build</strong> complet. Leur courbe de puissance monte en flèche après trois à quatre objets.</p>
<p>Leur faiblesse est connue : une early game fragile et une dépendance totale au <strong>peel</strong> allié. Il faut accepter de farmer sous tour et de refuser les fights prématurés.</p>
<h3>Les ADC d'engage, punisseurs de position</h3>
<p>Ashe, Jhin ou Caitlyn imposent une pression constante dès les premières minutes de lane. Leur <strong>contrôle</strong> à distance sécurise les objectifs et gèle la wave adverse.</p>
<p>Ces champions convertissent un léger avantage en avantage décisif. Un <strong>stun</strong> ou un piège bien placé ouvre une rotation vers le dragon sans risquer de perdre sa lane.</p>
<h3>Les ADC mobiles, rois du kiting</h3>
<p>Ezreal, Kai'Sa, Zeri et Lucian reposent sur le repositionnement permanent plutôt que sur les dégâts bruts. Leur <strong>mobilité</strong> transforme un dive adverse en occasion de trade.</p>
<p>Ils pardonnent davantage les erreurs de placement, mais punissent l'imprécision. Un <strong>dash</strong> mal utilisé laisse l'ADC à découvert et le rend inutile pendant tout le combat.</p>

<h2>Jinx, Vayne et Kog'Maw : les hypercarry de référence</h2>
<h3>Jinx, la terreur des late game</h3>
<p>Jinx reste la référence des <strong>hypercarry</strong> grâce à son passif qui accélère chaque kill. Un simple trade gagné peut enchaîner en séquence de teamfight entière.</p>
<p>Sa faiblesse demeure la phase de lane. Sans support agressif, Jinx subit la pression et doit se contenter d'un <strong>farm</strong> prudent jusqu'à son deuxième objet.</p>
<h3>Vayne, la duelliste de l'ombre</h3>
<p>Vayne excelle contre les compositions lourdes en tank grâce à ses dégâts <strong>vrais</strong> proportionnels aux points de vie. Peu d'ADC rivalisent avec elle en fin de partie.</p>
<p>Son early game exige une patience absolue. Un mauvais trade avant le niveau six peut coûter la <strong>lane</strong> entière et retarder son pic de puissance de plusieurs minutes.</p>
<h3>Kog'Maw, le canon immobile</h3>
<p>Kog'Maw produit des dégâts continus parmi les plus élevés du jeu, mais reste totalement <strong>immobile</strong>. Son rendement dépend directement de la qualité du peel allié.</p>
<p>Joué sans protecteur dédié, il devient une cible facile. Le pick n'a de sens qu'en draft <strong>coordonnée</strong> avec un support de type Lulu ou Janna.</p>

<h2>Choisir son ADC selon sa composition</h2>
<h3>La lecture de la draft</h3>
<p>Le bon <a href="/guide-champions-lol/">guide des champions LoL</a> rappelle une règle simple : l'ADC se choisit en <strong>réaction</strong> à la composition adverse, pas avant elle.</p>
<p>Face à deux tanks, Vayne ou Kog'Maw prennent tout leur sens. Face à une composition mobile, un ADC à <strong>contrôle</strong> comme Ashe stabilise davantage le combat.</p>
<h3>Le duo bot, une unité</h3>
<p>L'ADC ne se joue jamais seul. La synergie avec le support détermine la moitié de la <strong>lane</strong>, plus encore que le choix du champion lui-même.</p>
<p>Un duo agressif impose la pression et prend la priorité de wave. Un duo passif sécurise le <strong>farm</strong> et attend les objectifs plutôt que de chercher le premier sang.</p>
<h3>Les runes qui font la différence</h3>
<p>Les runes du <a href="/runes-league-of-legends/">guide des runes League of Legends</a> changent l'échelle de puissance d'un même champion. La rune clé oriente tout le <strong>style</strong> de jeu.</p>
<p>Précision reste le socle quasi universel de l'ADC pour ses dégâts continus. Le second arbre, <strong>Domination</strong> ou Inspiration, ajuste le tempo selon la lane attendue.</p>

<h2>Les réflexes qui séparent un bon ADC d'un grand ADC</h2>
<h3>Le positionnement, avant les dégâts</h3>
<p>Un ADC mort ne fait aucun <strong>dégât</strong>. Cette évidence explique pourquoi le placement importe plus que le nombre de clics par seconde.</p>
<p>Rester à la portée maximale de son attaque permet de toucher sans être touché. Chaque pas de trop vers l'avant ouvre une <strong>fenêtre</strong> que l'adversaire exploitera.</p>
<h3>Gérer l'aggro et le dive</h3>
<p>L'ADC attire les engages et les dives dès qu'il devient menaçant. Savoir <strong>feinter</strong> un dive en reculant sous tour retourne souvent le combat en sa faveur.</p>
<p>Ne jamais engager le combat en premier reste la règle d'or. Un ADC qui laisse la front line <strong>ouvrir</strong> le fight frappe ensuite sans risque de représailles aveugles.</p>
<h3>Utiliser les objectifs comme ancrage</h3>
<p>Un ADC doit être présent sur chaque <strong>dragon</strong> et chaque Baron contesté. Le meilleur DPS du jeu ne sert à rien s'il farm sa side lane au mauvais moment.</p>
<p>Anticiper la rotation de trente secondes avant l'objectif vaut mieux qu'un <strong>farm</strong> supplémentaire. La priorité de lane se transforme ainsi en contrôle de carte concret.</p>

<h2>Conclusion : quel ADC jouer en 2026</h2>
<h3>Un pick stable plutôt qu'un pick à la mode</h3>
<p>Les meilleurs champions ADC ne sont pas ceux qui changent chaque patch, mais ceux que l'on <strong>maîtrise</strong>. Un pool de trois picks solides suffit largement.</p>
<p>Jinx, Caitlyn et Ezreal forment une base équilibrée couvrant l'hypercarry, le contrôle à distance et la <strong>mobilité</strong>. Ce triptyque reste jouable sur presque tous les patchs.</p>
<h3>Progresser sur la durée</h3>
<p>La progression du poste se joue sur le <strong>positionnement</strong> et la lecture de draft, pas sur l'accumulation de champions. Le temps investi sur un pick paie davantage.</p>
<p>Relire ses parties perdues permet de corriger ses erreurs de placement plus vite qu'aucun build. C'est la <strong>routine</strong> qui fait monter un ADC, davantage que la méta du moment.</p>
"""


def text(html_s):
    return re.sub(r"<[^>]+>", " ", html_s)


def check(body):
    errs = []
    paras = re.findall(r"<p>(.*?)</p>", body, re.S)
    for x in paras:
        w = len(text(x).split())
        if w >= 60:
            errs.append(f"para {w} mots : {text(x)[:60]}")
        if len(re.findall(r"<strong>", x)) != 1:
            errs.append(f"strong {len(re.findall(r'<strong>', x))} : {text(x)[:60]}")
    if re.search(r"<h4", body):
        errs.append("h4 présent")
    for part in re.split(r"<h2>", body)[1:]:
        title = re.match(r"(.*?)</h2>", part).group(1)
        if len(re.findall(r"<h3>", part)) < 2:
            errs.append(f"H2 sans 2 H3 : {title}")
    for s in re.split(r"<h3>", body)[1:]:
        if len(re.findall(r"<p>", s)) > 2:
            errs.append("H3 avec >2 <p>")
    return errs


errs = check(BODY)
total = len(text(BODY).split())
if errs:
    raise SystemExit("ERREURS STRUCTURE :\n" + "\n".join(errs))

page = {
    "slug": SLUG,
    "type": "article",
    "silo": "blog",
    "title": "Meilleurs champions ADC LoL : le classement par profil",
    "meta_title": "Meilleurs champions ADC LoL : guide 2026",
    "meta_description": "Quels sont les meilleurs champions ADC sur LoL ? Hypercarry, contrôle, mobilité : profils, lane, runes et réflexes pour dominer la bot lane.",
    "h1": "Meilleurs champions ADC LoL",
    "intro": "<p class=\"lead\">Les <strong>meilleurs champions adc</strong> de League of Legends se jugent sur trois axes : portée, pic de puissance et kiting. Ce guide classe les profils — hypercarry, contrôle, mobilité — et explique comment choisir son pick selon la draft.</p>",
    "body": BODY.strip(),
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "meilleurs-champions-jungle", "anchor": "Meilleurs champions jungle"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
    "_keyword": KEYWORD,
}

for k in ("meta_title", "meta_description"):
    print(f"{k}: {len(page[k])} car.")
print(f"intro: {len(text(page['intro']).split())} mots")
print(f"body: {total} mots")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("✓ écrit", PATH)
