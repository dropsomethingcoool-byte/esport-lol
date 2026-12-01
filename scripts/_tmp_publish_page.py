import json, re

slug = "monter-diamant-lol"
kw = "comment monter diamant lol"

body = """
<h2>Comprendre le palier Diamant sur League of Legends</h2>

<h3>Ce que Diamant change vraiment</h3>
<p>Le palier <strong>Diamant</strong> marque la frontière entre la progression mécanique et la progression stratégique. Sous Diamant, gagner repose surtout sur l'exécution individuelle : last hit propre, trade gagné, kill converti en objectif.</p>
<p>Au-dessus, les adversaires font peu d'erreurs gratuites. Le <strong>taux de fautes</strong> des joueurs diminue fortement, et une seule mort évitable suffit souvent à perdre une vague de sbires puis un objectif majeur.</p>

<h3>Les chiffres du palier</h3>
<p>Diamant regroupe quatre divisions, de <strong>Diamant IV à Diamant I</strong>, avant le Master. Chaque division demande environ 100 points de ligue, ce qui place la marche complète autour de 400 LP à gravir.</p>
<p>Les <strong>promotions de palier</strong> restent les passages les plus stressants, car une série perdue renvoie plusieurs parties en arrière dans la même division. Prévoir un créneau long évite d'aborder une promotion fatigué.</p>

<h2>Fixer un plan de progression réaliste</h2>

<h3>Choisir un rôle unique</h3>
<p>Monter Diamant demande de la <strong>répétition</strong> : un seul rôle, deux champions, un plan de jeu répétable. Alterner cinq picks différents dilue les automatismes et rallonge le nombre de parties nécessaires.</p>
<p>Un rôle stable permet de comparer les parties entre elles. Le <strong>score de sbires</strong> reste la première statistique à surveiller : une moyenne de 7 par minute avant la quinzième minute garde un retard de gold sous contrôle.</p>

<h3>Définir un objectif par partie</h3>
<p>Travaillez <strong>un seul axe</strong> par session : vision, gestion des vagues ou prises d'objectif. Un axe isolé se corrige en quinze parties, tandis que tout changer en même temps rend l'analyse illisible.</p>
<p>Une session de <strong>trois parties maximum</strong> suffit pour progresser. Au-delà, la concentration chute et les défaites s'enchaînent, ce qui détruit le gain mental de la journée.</p>

<h2>Les leviers mécaniques qui font la différence</h2>

<h3>La gestion des vagues de sbires</h3>
<p>Au palier Diamant, la <strong>vague</strong> devient l'unité de décision. Freeze en lane, slow push avant une prise de dragon, shove rapide avant un retour : chaque mouvement se prépare deux vagues à l'avance.</p>
<p>Un <strong>back à 1300 gold</strong> converti en avance d'item vaut souvent plus qu'un kill à 300. Comprendre ce tempo évite les rappels tardifs qui coûtent deux vagues complètes.</p>

<h3>La vision avant les objectifs</h3>
<p>Placer de la <strong>vision trente secondes</strong> avant le dragon plutôt qu'à son réveil transforme la prise d'objectif. Le <a href="/lexique-lol/">lexique LoL</a> rappelle les bases d'un contrôle de vision efficace.</p>
<p>Deux <strong>contrôles wards</strong> posés sur les chemins de rotation adverses suffisent souvent. Certains objectifs se gagnent même sur la simple <a href="/lexique-lol/">anticipation de la vision</a>, sans un seul combat.</p>

<h2>Le mental, facteur sous-estimé du grind</h2>

<h3>Gérer les séries de défaites</h3>
<p>Trois défaites consécutives sont un <strong>signal d'arrêt</strong>, pas un défi. Poursuivre dans cet état multiplie les décisions impulsives et gonfle le nombre de parties perdues sur une journée.</p>
<p>Une pause de <strong>vingt minutes</strong> avec relecture de la dernière défaite vaut mieux qu'une quatrième partie en pilote automatique. La progression monte par constance, pas par volume brut.</p>

<h3>Analyser ses replays courts</h3>
<p>Regarder uniquement les <strong>trois premières morts</strong> d'une partie révèle la majorité des erreurs structurelles : position, timing de recall, absence de ward. Dix minutes d'analyse par session suffisent.</p>
<p>Notez <strong>une seule correction</strong> par replay. Accumuler cinq remarques rend la mise en pratique impossible et fausse le suivi de progression dans les <a href="/rangs-league-of-legends/">rangs de League of Legends</a>.</p>

<h2>Choisir ses champions pour monter</h2>

<h3>Privilégier des picks stables</h3>
<p>Le <strong>pool de champions</strong> optimal compte deux à trois picks à courbe d'apprentissage courte. Les champions à haute exécution, comme beaucoup de figures de la <a href="/tier-list-lol/">tier list LoL</a>, coûtent trop de parties pour être rentabilisés sur un palier.</p>
<p>Un <strong>pick de confort</strong> permet de concentrer l'attention sur la macro plutôt que sur les combos. À ce niveau, la macro gagne plus de points que la mécanique pure.</p>

<h3>Éviter les counterpicks tardifs</h3>
<p>Prendre un <strong>pick aveugle</strong> en première sélection expose au counter adverse. Mieux vaut un champion polyvalent qu'un duo gagnant sur le papier mais jamais maîtrisé en pratique.</p>
<p>Le <a href="/guide-champions-lol/">guide des champions LoL</a> aide à repérer les picks les plus <strong>simples à maîtriser</strong> pour un joueur en progression.</p>

<h2>Conclure la montée vers Diamant</h2>

<h3>Rythme et régularité</h3>
<p>Trois à cinq parties par jour, <strong>cinq jours par semaine</strong>, produisent une progression régulière. Les sessions massives du week-end créent un pic puis un plateau, souvent plus frustrant que le volume réparti.</p>
<p>Suivre son <strong>winrate glissant</strong> sur vingt parties donne une lecture fiable. Un taux supérieur à 55 % sur ce volume signifie que la montée est en cours, quel que soit le détail des séries.</p>

<h3>Le dernier palier avant Master</h3>
<p>Diamant I est le filtre réel : la qualité de sélection et la gestion du <strong>draft</strong> y pèsent autant que l'exécution. Un bon draft ne compense pas une mauvaise exécution, mais un mauvais draft la rend inutile.</p>
<p>Rester <strong>patient</strong> sur ce dernier palier évite les séries de tilt. La montée vers Master vient souvent d'une seule correction bien appliquée plutôt que d'un changement de champion.</p>
"""

data = {
    "slug": slug,
    "type": "article",
    "lang": "fr",
    "title": "Comment monter Diamant LoL : le guide de progression",
    "meta_title": "Comment monter Diamant LoL : le guide complet",
    "meta_description": "Comment monter Diamant LoL : gestion des vagues, vision, pool de champions et mental. Les leviers concrets pour franchir le palier et viser le Master.",
    "h1": "Comment monter Diamant sur League of Legends",
    "silo": "guides",
    "category": "progression",
    "_keyword": kw,
    "intro": "Savoir comment monter Diamant LoL demande plus que de la mécanique : il faut un plan, un pool réduit et une vraie gestion du mental. Ce guide détaille les leviers qui font franchir le palier, du farming à la vision.",
    "body": body.strip(),
    "related": [{"slug": "rangs-league-of-legends"}, {"slug": "tier-list-lol"}, {"slug": "guide-champions-lol"}],
}

with open("content/%s.json" % slug, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("écrit content/%s.json" % slug)
print("meta_title len", len(data["meta_title"]), "meta_desc len", len(data["meta_description"]))
print("intro words", len(re.sub(r"<[^>]+>", " ", data["intro"]).split()))
print("body words", len(re.sub(r"<[^>]+>", " ", data["body"]).split()))
