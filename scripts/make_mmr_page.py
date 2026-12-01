#!/usr/bin/env python3
"""Génère content/mmr-league-of-legends.json (page SEO classique, backlog #1)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

body = """
<h2>Qu'est-ce que le MMR sur League of Legends</h2>
<h3>La définition du MMR</h3>
<p>Le <strong>MMR</strong> (Matchmaking Rating) est une note interne qui estime le niveau réel d'un joueur de League of Legends. Riot Games s'en sert pour construire des parties équilibrées, sans jamais l'afficher directement dans le client.</p>
<p>Chaque compte possède un MMR propre, distinct de son rang visible. Deux joueurs <strong>Silver II</strong> peuvent ainsi affronter des adversaires très différents selon leur historique de résultats.</p>
<h3>MMR et LP ne sont pas la même chose</h3>
<p>Les <strong>LP</strong> (League Points) déterminent la division affichée à l'écran. Elles montent et descendent après chaque partie classée, avec une valeur variable selon l'écart entre ton MMR et ton palier.</p>
<p>Le MMR, lui, évolue plus lentement et sert de <strong>référence</strong> au système. C'est lui qui décide du nombre de LP gagnés ou perdus à chaque victoire et chaque défaite.</p>
<h3>Pourquoi Riot garde cette note cachée</h3>
<p>Riot Games préfère masquer le MMR pour éviter les <strong>calculs mentaux</strong> permanents et les comparaisons toxiques entre joueurs. Le classement affiché suffit à se situer.</p>
<p>Cette opacité protège aussi le système des tentatives de manipulation. Un joueur qui connaîtrait sa note exacte pourrait ajuster son comportement pour <strong>profiter</strong> des règles de gain de LP.</p>
<h2>Comment fonctionne le calcul du MMR</h2>
<h3>Un système de type Elo</h3>
<p>Le MMR repose sur une logique proche du <strong>classement Elo</strong>, inventé pour les échecs. Le système compare la force estimée des deux équipes avant le match et ajuste les notes selon le résultat.</p>
<p>Battre une équipe mieux notée rapporte plus de points qu'une victoire contre un adversaire <strong>faible</strong>. À l'inverse, une défaite contre plus fort coûte moins cher qu'une contre plus faible.</p>
<h3>Le rôle de la confiance du système</h3>
<p>Un compte neuf démarre avec un MMR <strong>incertain</strong>, que Riot ajuste vite lors des premières parties. C'est pour cela que les gains de LP sont très élevés au début d'un compte classé.</p>
<p>Plus le joueur enchaîne les parties, plus la note devient <strong>stable</strong>. Les grands écarts de LP s'estompent alors, et chaque résultat pèse moins lourd.</p>
<h3>Les performances individuelles comptent peu</h3>
<p>Le MMR s'appuie avant tout sur le <strong>résultat collectif</strong> de la partie, pas sur les statistiques personnelles. Un très bon KDA dans une défaite ne sauve pas la note du match.</p>
<p>Cette règle décourage les <strong>comportements égoïstes</strong> et pousse à jouer pour l'équipe. Le score final reste le seul critère vraiment décisif du calcul.</p>
<h2>MMR et LP : comprendre les gains</h2>
<h3>Le cas des gains élevés</h3>
<p>Quand tu gagnes nettement plus de LP que tu n'en perds, ton <strong>MMR</strong> est supérieur à ton palier affiché. Le système cherche à te faire remonter rapidement vers ton vrai niveau.</p>
<p>Ce phénomène, souvent appelé <strong>climb rapide</strong>, apparaît fréquemment après une bonne série de victoires ou sur un compte qui n'a pas encore joué beaucoup de parties classées.</p>
<h3>Le cas des gains faibles</h3>
<p>À l'inverse, gagner moins de LP que tu n'en perds signale un <strong>MMR</strong> inférieur à ta division. Le jeu considère que tu joues au-dessus de ton niveau réel.</p>
<p>Il faut alors enchaîner les victoires pour réaligner les deux valeurs. Sans cela, la <strong>progression</strong> ralentit fortement, même avec un bon taux de victoires.</p>
<h3>Une série de défaites qui bloque la remontée</h3>
<p>Une <strong>série noire</strong> fait chuter le MMR plus vite qu'elle ne coûte de LP visibles. La note intérieure baisse avant que le palier affiché ne réagisse.</p>
<p>La remontée demande ensuite plusieurs victoires pour <strong>rétablir</strong> l'équilibre. C'est la raison pour laquelle certains joueurs stagnent malgré des résultats corrects.</p>
<h2>Comment connaître et améliorer son MMR</h2>
<h3>Les outils tiers de vérification</h3>
<p>Des sites comme <strong>LeagueofGraphs</strong> ou <strong>OP.GG</strong> estiment ton MMR à partir de l'historique de tes parties. Ces valeurs restent des approximations, pas la note officielle de Riot.</p>
<p>Ils restent utiles pour repérer une tendance globale. Un <strong>écart</strong> marqué entre le MMR estimé et le rang affiché confirme souvent un gain ou une perte de LP atypique.</p>
<h3>Jouer régulièrement et éviter la tilt</h3>
<p>La meilleure façon de faire progresser son <strong>MMR</strong> reste de gagner des parties de manière régulière. Les montées en série pèsent plus que les exploits isolés.</p>
<p>Éviter de jouer en tilt, ou après plusieurs défaites d'affilée, protège la note. Quelques <strong>pauses</strong> suffisent souvent à retrouver un niveau de jeu stable et éviter les pertes en chaîne.</p>
<h3>Se concentrer sur ses points forts</h3>
<p>Progresser sur un <strong>pool de champions</strong> restreint améliore la régularité et donc le MMR. La maîtrise d'un rôle précis pèse plus qu'une connaissance superficielle de tout le jeu.</p>
<p>Travailler la prise d'<strong>objectifs</strong> et la vision sécurise les parties serrées. Ces compétences collectives augmentent directement le taux de victoires sur la durée.</p>
<h2>Le MMR dans le système classé moderne</h2>
<h3>Les paliers et les divisions</h3>
<p>Le classement classé se découpe en <strong>paliers</strong> (Fer, Bronze, Argent, Or, Platine, Émeraude, Diamant, Maître, Grand Maître, Challenger) et en divisions internes. Le MMR détermine la vitesse à laquelle ces paliers se franchissent.</p>
<p>Les paliers les plus hauts, comme <strong>Maître</strong> et au-delà, reposent presque uniquement sur des points visibles. Le rang y reflète plus directement la note interne du joueur.</p>
<h3>Le MMR en mode normal et en ARAM</h3>
<p>Chaque file possède son <strong>propre MMR</strong>. Une note existe pour les parties classées en solo/duo, une autre pour la flex, et d'autres pour les modes non classés.</p>
<p>Le MMR d'ARAM ou de <strong>normal</strong> n'influence jamais le classement en solo/duo. Les deux univers restent strictement séparés, avec des historiques de matchs distincts.</p>
<h3>Le placement des nouveaux comptes</h3>
<p>Un nouveau compte n'a pas de <strong>MMR</strong> connu, donc le système le place prudemment. Les premières parties classées servent à situer le joueur, avec des gains et des pertes de LP très marqués.</p>
<p>Après une dizaine de matchs, la note se stabilise autour d'un <strong>niveau estimé</strong>. Les écarts de points se réduisent alors pour se rapprocher d'un rythme classique.</p>
<h2>Questions fréquentes sur le MMR</h2>
<h3>Peut-on voir son MMR officiel</h3>
<p>Non, Riot Games ne communique pas la <strong>valeur exacte</strong> du MMR d'un joueur. Seuls des outils tiers en donnent une estimation indirecte, jamais garantie.</p>
<p>Le classement visible et les gains de LP restent les meilleurs indicateurs. Un <strong>écart</strong> entre les deux trahit un MMR qui n'est pas aligné sur le palier.</p>
<h3>Le MMR peut-il être réinitialisé</h3>
<p>Chaque nouvelle saison classée remet partiellement les compteurs à zéro via un <strong>soft reset</strong>. Le MMR précédent reste pris en compte, mais de façon atténuée.</p>
<p>Il n'existe pas de remise à zéro <strong>totale</strong> sans changer de compte. Les joueurs gardent donc une base de note qui reflète leurs anciennes performances, issue de la <a href="/classement/">situation du classement</a> lors des saisons passées.</p>
"""

intro = '<p class="lead">Le <strong>MMR League of Legends</strong> est la note cachée qui détermine ton vrai niveau et tes gains de LP. Voici comment il fonctionne et comment le faire progresser.</p>'

page = {
    "slug": "mmr-league-of-legends",
    "type": "article",
    "title": "MMR League of Legends : comment ça marche",
    "meta_title": "MMR League of Legends : comment ça marche",
    "meta_description": "Comprendre le MMR League of Legends : différence avec les LP, calcul type Elo, gains élevés ou faibles et conseils pour faire progresser sa note cachée.",
    "h1": "MMR League of Legends",
    "intro": intro,
    "body": body,
    "related": [
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "classement", "anchor": "Classement des Worlds LoL"},
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
    ],
    "date_modified": "2026-11-27",
    "date_published": "2026-11-27",
}

# Liens internes contextuels dans le corps (en plus de /classement/ déjà présent).
body = page["body"]
body = body.replace(
    "Le système compare la force estimée des deux équipes avant le match et ajuste les notes selon le résultat.",
    'Le système compare la force estimée des deux équipes avant le match et ajuste les notes selon le résultat, comme le détaille notre <a href="/tier-list-lol/">tier list LoL</a> pour la méta en cours.',
)
body = body.replace(
    "Ces compétences collectives augmentent directement le taux de victoires sur la durée.",
    'Ces compétences collectives augmentent directement le taux de victoires sur la durée, tout comme la lecture des <a href="/planning/">matchs du planning Worlds</a> aiguise le sens du tempo.',
)
page["body"] = body

out = os.path.join(ROOT, "content", "mmr-league-of-legends.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("écrit", out)
print("meta_title len", len(page["meta_title"]), "meta_desc len", len(page["meta_description"]))
