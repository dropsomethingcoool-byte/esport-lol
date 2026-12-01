#!/usr/bin/env python3
"""Génère content/combien-de-temps-pour-monter.json (page SEO progression)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SLUG = "combien-de-temps-pour-monter"

H = []


def h2(t):
    H.append(f"<h2>{t}</h2>")


def h3(t):
    H.append(f"<h3>{t}</h3>")


def p(t):
    H.append(f"<p>{t}</p>")


# ---------------------------------------------------------------------------
h2("Combien de temps pour monter en rank LoL : les ordres de grandeur")
h3("Un chiffre de référence : environ 30 heures par division")
p("La question « <strong>combien de temps pour monter LOL</strong> » n'a pas de réponse unique, mais un ordre de grandeur fiable existe. Entre deux divisions d'un même palier, il faut compter une trentaine d'heures de jeu pour un joueur qui progresse vraiment.")
p("Ce chiffre suppose environ <strong>quinze parties gagnées</strong> avec un gain modéré de Points de Ligue. Un gain de 20 LP par victoire et une défaite qui en coûte 18 maintiennent une progression lente mais réelle.")

h3("Pourquoi une division coûte si cher")
p("Une division représente cent Points de Ligue. Avec un solde positif de <strong>2 à 4 LP par partie</strong>, il faut donc vingt-cinq à cinquante parties pour la franchir.")
p("À raison de trois parties par jour et de trente minutes chacune, cela représente <strong>deux à trois semaines</strong> de jeu régulier pour une seule division. Le calcul explique pourquoi la patience pèse autant que la mécanique.")

h3("Monter d'un palier entier n'est pas linéaire")
p("Passer de l'Argent au Platine ne se résume pas à multiplier le temps par quatre. Chaque palier ajoute des <strong>adversaires mieux coordonnés</strong> et des erreurs plus chèrement punies.")
p("La courbe de progression se redresse en <strong>fin de palier</strong>, quand les adversaires maîtrisent déjà les bases et exploitent la moindre ouverture sur la carte.")

# ---------------------------------------------------------------------------
h2("Les variables qui font varier le temps de progression")
h3("Le nombre de parties par jour")
p("La régularité compte plus que le volume brut. Jouer <strong>trois parties par jour</strong> cinq fois par semaine produit de meilleurs résultats qu'une session marathon le week-end.")
p("La mémoire des matchups s'efface vite. Un joueur qui enchaîne <strong>dix parties d'affilée</strong> le dimanche puis disparaît une semaine repart presque de zéro techniquement.")

h3("Le MMR et les gains de Points de Ligue")
p("Le MMR caché décide des gains de LP. Un compte dont le <strong>MMR est supérieur au rang affiché</strong> gagne plus de 20 LP par victoire et en perd moins.")
p("Un MMR dégradé produit l'inverse : des victoires rapportent <strong>12 à 15 LP</strong> quand une défaite en coûte 20. La progression ralentit alors sans que le niveau réel du joueur baisse. <a href=\"/rangs-league-of-legends/\">Le détail des points de Ligue</a> explique ces écarts entre gains et pertes.")

h3("Le palier de départ et le placement")
p("Un compte neuf commence après dix parties de placement. Le premier rang obtenu peut se situer <strong>deux à trois paliers</strong> sous le niveau réel du joueur.")
p("Ces premières semaines avancent donc vite : les gains sont <strong>gonflés</strong> tant que le MMR et le rang ne sont pas alignés. Le rythme se stabilise ensuite, et la <a href=\"/rangs-league-of-legends/\">liste des rangs League of Legends</a> aide à situer les paliers entre eux.")

# ---------------------------------------------------------------------------
h2("Combien de temps pour atteindre chaque palier")
h3("Du Fer à l'Argent : les premiers paliers")
p("Les premiers paliers se franchissent vite pour un joueur qui maîtrise déjà les champions. Compter <strong>une trentaine de parties</strong> pour sortir du Fer, un peu plus pour le Bronze.")
p("L'Argent demande davantage, car il concentre la plus grande population de joueurs classés. Le niveau y est <strong>irrégulier</strong>, et la progression dépend beaucoup de la capacité à créer un avantage seul.")

h3("De l'Or au Platine : le vrai palier de niveau")
p("L'Or marque le premier vrai cap technique. Les adversaires gèrent leurs <strong>retours en base</strong> et leurs timings d'objectifs correctement.")
p("Passer du Platine au Diamant reste l'objectif le plus long du système classique. Il faut compter <strong>plusieurs centaines de parties</strong> pour un joueur parti de l'Or, et un progrès réel sur la vision et la macro.")

h3("Monter avec un compte ou un rôle stable")
p("Changer de rôle à chaque partie ralentit tout. Un joueur qui <strong>enchaîne dix champions</strong> différents réapprend un matchup par partie sans capitaliser.")
p("La bonne approche consiste à garder <strong>deux à trois champions</strong> par rôle et à n'en sortir qu'en cas de contre-pick évident. Le gain de temps est immédiat sur une saison complète.")

# ---------------------------------------------------------------------------
h2("Comment monter plus vite sans jouer plus")
h3("Corriger une seule erreur par semaine")
p("La progression mécanique vient de la répétition, mais l'accélération vient de la <strong>revue de parties</strong>. Identifier un défaut récurrent vaut cinq parties supplémentaires.")
p("Une erreur ciblée par semaine, par exemple un <strong>mauvais timing de ward</strong> ou un farm raté, produit des résultats en un mois. La vision placée aux bons timings reste souvent le premier levier réel de progression.")

h3("Maîtriser le farm avant de chercher le kill")
p("Le farm régulier rapporte plus qu'une série de kills réussis. Viser <strong>sept à huit sbires par minute</strong> suffit à surpasser la majorité des adversaires en Or et en Argent.")
p("Un farm maîtrisé garantit un <strong>avantage d'objets</strong> constant, même sans faire de kills. Il se travaille dès les premières parties, comme l'explique le guide pour <a href=\"/debuter-lol/\">débuter League of Legends</a>.")

h3("Jouer contre son niveau et non au-dessus")
p("S'entraîner en flex ou en normal contre des joueurs plus faibles n'apprend rien. Une file classée solo expose justement des <strong>adversaires du même rang</strong>, ce qui accélère le calibrage.")
p("À l'inverse, affronter en permanence des joueurs bien plus forts casse la confiance et masque les vrais défauts. Le bon dosage reste <strong>une ou deux parties d'échauffement</strong> avant la file classée.")

h3("Suivre la tier list sans en changer tous les jours")
p("Copier un pick du moment ne fait pas progresser. La <a href=\"/tier-list-lol/\">tier list LoL</a> indique les <strong>champions forts du patch</strong>, mais la constance du champion reste plus rentable.")
p("Un champion joué <strong>cent fois</strong> donne de meilleurs résultats qu'un pick tier S joué trois fois. Choisir un champion solide du moment, puis ne plus en bouger, est la stratégie la plus rapide.")

# ---------------------------------------------------------------------------
h2("Estimer son propre temps de progression")
h3("Les chiffres à relever en une semaine")
p("Trois données suffisent : le nombre de parties jouées, le <strong>gain moyen de LP</strong> et le taux de victoire. Ces chiffres figurent dans l'historique du client.")
p("Avec un taux de victoire de <strong>55 %</strong>, chaque centaine de parties rapporte donc un solde net positif. C'est le seuil en dessous duquel le temps de progression devient imprévisible.")

h3("Une estimation réaliste par scénario")
p("Un joueur régulier à 55 % de victoires sur trois parties par jour gravit <strong>un palier complet en deux à trois mois</strong>. C'est le rythme le plus courant chez les joueurs assidus.")
p("Un joueur à 60 % de victoires, avec un MMR sain, peut diviser ce délai par deux. À l'inverse, un taux proche de <strong>50 %</strong> fige la progression quel que soit le volume de parties.")

h3("Le piège du temps passé à attendre")
p("La file d'attente et les remplissages consomment du temps sans rien apporter. Un joueur qui attend <strong>dix minutes</strong> entre deux parties peut jouer trois parties de moins par soirée. Ce constat rejoint le calcul global du temps de jeu sur les rangs.")
p("Rester dans son meilleur créneau horaire et accepter une file plus longue plutôt qu'un remplacement hasardeux reste <strong>plus rentable</strong> sur la durée d'une saison complète et régulière.")

body = "\n".join(H)

page = {
    "slug": SLUG,
    "type": "article",
    "silo": "blog",
    "_keyword": "combien de temps pour monter lol",
    "title": "Combien de temps pour monter LOL : le temps par rang",
    "meta_title": "Combien de temps pour monter LOL : temps par rang",
    "meta_description": "Combien de temps pour monter en rank LoL : ordres de grandeur par division, paliers Fer à Diamant, rôle du MMR et leviers pour progresser plus vite.",
    "h1": "Combien de temps pour monter en rank LoL",
    "intro": "<p class=\"lead\">Combien de temps pour monter LOL dépend surtout de la régularité et du MMR. Ce guide donne des ordres de grandeur par division et par palier, puis les leviers qui réduisent réellement ce temps de progression.</p>",
    "body": body,
    "related": [
        {"slug": "mmr-league-of-legends", "anchor": "MMR League of Legends"},
        {"slug": "rangs-league-of-legends", "anchor": "Les rangs League of Legends"},
        {"slug": "blog", "anchor": "Blog League of Legends"},
    ],
    "date_modified": "2026-11-27",
    "date_published": "2026-11-27",
}

path = os.path.join(ROOT, "content", f"{SLUG}.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
    f.write("\n")

import re
txt = re.sub(r"<[^>]+>", " ", body)
print("écrit :", path)
print("mots body :", len(txt.split()))
print("meta_title len :", len(page["meta_title"]))
print("meta_description len :", len(page["meta_description"]))
