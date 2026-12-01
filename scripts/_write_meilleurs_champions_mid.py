#!/usr/bin/env python3
# Génère content/meilleurs-champions-mid.json (page SEO classique, silo blog).
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

body = """
<h2>Ce qui fait un bon champion mid sur LoL</h2>
<h3>Le mid, carrefour de la carte</h3>
<p>La voie du milieu est la plus courte et la plus exposée. Un <strong>mid</strong> qui gagne sa lane peut rejoindre une side lane en dix secondes, ce que personne d'autre ne peut faire.</p>
<p>Cette position centrale donne un accès direct aux deux objectifs neutres. Le contrôle du <strong>dragon</strong> et du Baron commence souvent par une priorité posée au mid.</p>
<h3>Les trois qualités qui comptent</h3>
<p>Un bon champion mid combine une <strong>poussée</strong> rapide, un impact en rotation et une échelle correcte en fin de partie. Ces trois axes définissent la valeur réelle d'un pick.</p>
<p>La poussée arrive en premier : sans elle, pas de rotation possible. Un champion qui clear sa wave lentement reste cloué sous sa tour et subit la <strong>pression</strong> adverse.</p>
<h3>Le piège du pick populaire</h3>
<p>Le champion le plus joué de la <a href="/tier-list-lol/">tier list LoL</a> n'est pas forcément le vôtre. Un pick fort sur le papier mais mal <strong>maîtrisé</strong> perd son avantage dès la première erreur.</p>
<p>La maîtrise du wave management et des timings de rotation pèse plus lourd qu'un écart de winrate. Choisissez donc un <strong>mid</strong> que vous savez conduire sous pression.</p>

<h2>Les meilleurs champions mid par profil</h2>
<h3>Les mages de contrôle, rois de la poussée</h3>
<p>Orianna, Syndra, Viktor ou Azir dominent la wave à distance. Ils imposent un <strong>contrôle</strong> de zone qui empêche l'adversaire de s'approcher de la vague sans payer.</p>
<p>Leur force est la certitude de la priorité : ils poussent vite et peuvent <strong>rotater</strong> en premier sur les objectifs. Ils restent dépendants d'un positionnement irréprochable en combat.</p>
<h3>Les assassins, punisseurs d'erreurs</h3>
<p>Zed, Katarina, Akali ou Talon punissent immédiatement une position trop avancée. Ce sont des champions qui cherchent le <strong>kill</strong> solide plutôt qu'un échange de farm prolongé.</p>
<p>Leur faiblesse se situe face aux compositions blindées de contrôle. Un assassin qui n'obtient pas son <strong>snowball</strong> en début de partie devient vite une cible facile en teamfight.</p>
<h3>Les combattants mid, la polyvalence</h3>
<p>Yone, Irelia ou Sylas apportent une pression constante en mêlée. Ils offrent un <strong>duel</strong> solide et une présence latérale que les mages ne peuvent pas égaler.</p>
<p>Ces profils exigent une bonne lecture des powerspikes. Enchaîner les <strong>échanges</strong> au bon niveau transforme une lane serrée en domination totale.</p>
<h3>Les mages de poke et de zone</h3>
<p>Xerath, Vel'Koz ou Ziggs harcèlent depuis la distance maximale. Ils punissent les compositions sans <strong>gap close</strong> et sécurisent les sieges de tour.</p>
<p>Leur faiblesse : la mobilité adverse. Un <strong>split push</strong> bien mené les force à choisir entre défendre et suivre, et ils perdent souvent ce duel de tempo.</p>

<h2>Choisir son champion mid selon la draft</h2>
<h3>Lire la composition adverse</h3>
<p>Face à beaucoup de mêlée, un mage de contrôle brille. Face à des assassins, un combattant capable de <strong>tenir</strong> les échanges rapprochés devient plus sûr.</p>
<p>Le nombre de cibles fragiles oriente aussi le choix : une backline sans tank invite un assassin à <strong>punir</strong> chaque erreur de position.</p>
<h3>Adapter son plan de wave</h3>
<p>Un mage de contrôle recherche la poussée constante et le reset rapide. Un assassin préfère au contraire un <strong>gel</strong> de wave près de sa tour pour créer une opportunité de kill.</p>
<p>Le plan de wave décide du tempo de la lane. Bien le choisir évite de se retrouver coincé sous sa tour au moment où le <strong>jungler</strong> allié veut contester un objectif.</p>
<h3>Anticiper les powerspikes</h3>
<p>Chaque champion mid possède un seuil de niveau ou d'objet qui change tout. Programmer ses <strong>rotations</strong> autour de ce moment évite de gaspiller les premières minutes.</p>
<p>Un mid qui connaît son spike choisit ses combats avec <strong>discernement</strong>. Cette rigueur sépare une avance convertie d'une avance laissée en friche.</p>

<h2>Runes, objets et réflexes du mid</h2>
<h3>Les runes les plus fiables</h3>
<p>Comète arcanique sert les mages de poke, Électrocution les assassins, Conquérant les combattants. La rune <strong>principale</strong> change la façon d'aborder chaque échange.</p>
<p>Les branches secondaires font souvent la vraie différence : Célérité pour la mobilité, ou la branche de précision pour <strong>convertir</strong> un échange en kill net.</p>
<h3>Les objets qui font la lane</h3>
<p>Les mages cherchent le mana et la pénétration magique, les assassins l'explosion rapide. Le premier <strong>achat</strong> définit la cadence de la lane et le confort de farm.</p>
<p>Le <a href="/runes-league-of-legends/">guide des runes LoL</a> complète cette base en expliquant comment adapter l'arbre au <strong>matchup</strong> plutôt qu'à une recette figée.</p>
<h3>Contrôler la vision du mid</h3>
<p>Le mid est le poste le plus ganké du jeu. Placer une <strong>ward</strong> dans la rivière avant la troisième vague vaut plus que deux camps de farm supplémentaires.</p>
<p>Un mid sans vision joue à l'aveugle et perd sa lane sur une rotation adverse. Le <a href="/classement/">classement des Worlds</a> montre d'ailleurs combien les mid laners pros vivent de cette <strong>information</strong>.</p>

<h2>Progresser au mid : les erreurs qui coûtent</h2>
<h3>Farmer sans regarder la carte</h3>
<p>Enchaîner les vagues sans surveiller la rivière est l'erreur la plus fréquente. Un <strong>mid</strong> qui ne signale aucune rotation perd la pression que son rôle doit créer.</p>
<p>Chaque vague doit poser une question : où est le jungler adverse, quel objectif se prépare. Sans cette <strong>intention</strong>, la lane devient un simple farming contesté.</p>
<h3>Forcer un échange perdu d'avance</h3>
<p>Un échange sur un champion plus fort à ce niveau devient souvent un kill concédé. Il faut savoir abandonner une vague et <strong>attendre</strong> son propre spike avant de re-tenter.</p>
<p>La bonne lecture : comparer les deux champions au niveau actuel. Un échange perdu coûte plus qu'un <strong>farm</strong> abandonné, et le mid doit assumer ce choix.</p>
<h3>Synchroniser avec son jungler</h3>
<p>Les meilleurs mid laners annoncent leurs intentions avant d'agir. Un ping clair transforme une rotation moyenne en <strong>kill</strong> certain et évite les déplacements inutiles au pire moment.</p>
<p>La priorité de lane se partage : le <a href="/planning/">planning des Worlds</a> rappelle combien les mouvements collectifs décident des matchs, et le mid en est le <strong>premier moteur</strong>.</p>
""".strip()

page = {
    "slug": "meilleurs-champions-mid",
    "type": "article",
    "silo": "blog",
    "title": "Meilleurs champions mid LoL : le classement par profil",
    "meta_title": "Meilleurs champions mid LoL : guide 2026",
    "meta_description": "Quels sont les meilleurs champions mid sur LoL ? Mages, assassins, combattants : profils, wave management, runes et réflexes pour dominer la voie du milieu.",
    "h1": "Meilleurs champions mid LoL",
    "intro": "<p class=\"lead\">Les <strong>meilleurs champions mid</strong> de League of Legends ne sont pas seulement ceux qui poussent le plus vite. Ce guide classe les profils — mages de contrôle, assassins, combattants — et explique comment choisir son mid selon la draft et le tempo de la partie.</p>",
    "body": body,
    "related": [
        {"slug": "tier-list-lol", "anchor": "Tier List LoL"},
        {"slug": "runes-league-of-legends", "anchor": "Runes League of Legends"},
        {"slug": "meilleurs-champions-jungle", "anchor": "Meilleurs champions jungle"}
    ],
    "date_modified": "2026-11-18",
    "date_published": "2026-11-18",
    "_keyword": "meilleurs champions mid",
}

path = os.path.join(ROOT, "content", "meilleurs-champions-mid.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(page, f, ensure_ascii=False, indent=2)
print("written", path)
