#!/usr/bin/env python3
import json

def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)

def save(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write('\n')

TODAY = "2026-11-02"

# ==================== 1) FR planning ====================
fr = load('content/planning.json')

fr['meta_title'] = "Arbre Worlds 2026 : planning et phase finale | esport-lol"
fr['meta_description'] = ("Arbre des Worlds 2026 : quarts de finale, demi-finales et finale. "
                          "Le calendrier complet de la phase finale des Worlds LoL, avec dates, horaires et équipes.")
fr['h1'] = "Arbre des Worlds 2026 : planning de la phase finale"
fr['intro'] = ("<p class=\"lead\">L'<strong>arbre des Worlds 2026</strong> : le bracket complet de la "
               "<strong>phase finale</strong> — quarts de finale, demi-finales et finale, avec dates, "
               "horaires et équipes (heure de Paris).</p>")

fr['body'] = (
'<div class="cta-affiliate"><div class="cta-box">\n'
'<span class="cta-bonus">Bonus de dépôt 75 % jusqu\'à 500 €</span>\n'
'<div class="cta-box-title">Parier sur la phase finale des Worlds</div>\n'
'<p>Retrouvez les cotes de tous les matchs de la phase finale et profitez du bonus de bienvenue BetNinja.</p>\n'
'<a class="cta-btn" href="/parier-worlds-lol/" data-go="L2dvL2xvbA==" rel="nofollow sponsored noopener" target="_blank">Parier sur les Worlds <span class="cta-arrow">→</span></a>\n'
'<p class="cta-disclosure">18+ · Jouer comporte des risques · Lien partenaire.</p>\n'
'</div></div>\n\n'
'<h2>L\'arbre des Worlds 2026 : le bracket de la phase finale</h2>\n'
'<p>Le <strong>swiss stage est terminé</strong> : les huit équipes qualifiées sont connues. Place à l\'<strong>arbre de la phase finale</strong> — quatre <strong>quarts de finale</strong>, deux <strong>demi-finales</strong> et une <strong>finale</strong>, toutes disputées en <strong>Bo5</strong>.</p>\n'
'<div id="live-matches" class="match-list"></div>\n'
'<p>Les matchs se jouent à <strong>Allen (Texas)</strong>, avec un coup d\'envoi à <strong>23h heure de Paris</strong> pour les quarts et les demies, et à <strong>20h</strong> pour la finale.</p>\n\n'
'<h2>Quarts de finale — du 3 au 6 novembre</h2>\n'
'<p>Les quatre <strong>quarts de finale</strong> de l\'arbre : <strong>Top Esports – Invictus Gaming</strong> (mardi 3 nov.), <strong>Gen.G – LYON</strong> (mercredi 4 nov.), <strong>Dplus KIA – Bilibili Gaming</strong> (jeudi 5 nov.) et <strong>T1 – Karmine Corp</strong> (vendredi 6 nov.).</p>\n'
'<p>Chaque vainqueur rejoint les <strong>demi-finales</strong>, disputées en <strong>Bo5</strong> les 7 et 8 novembre. Retrouvez la fiche de chaque équipe sur la page <a href="/equipes/">des équipes des Worlds</a>.</p>\n\n'
'<h2>Demi-finales et finale</h2>\n'
'<p>Les <strong>demi-finales</strong> se jouent le <strong>samedi 7</strong> et le <strong>dimanche 8 novembre</strong> : les deux vainqueurs décrochent leur place en finale.</p>\n'
'<p>La <strong>finale des Worlds 2026</strong> se tiendra le <strong>samedi 14 novembre</strong> et désignera le champion du monde. Suivez le parcours complet sur la page des <a href="/resultats/">résultats des Worlds</a>.</p>\n\n'
'<h2>Le swiss stage est terminé</h2>\n'
'<p>Le <strong>swiss stage</strong> (du 23 au 31 octobre) a qualifié les huit équipes de la phase finale. Consultez le <a href="/classement/">classement des Worlds</a> pour le détail des bilans et éliminations.</p>\n'
'<p>Le <strong>play-in</strong> est lui aussi terminé : retrouvez les résultats sur la <a href="/play-in-worlds-lol/">page dédiée au play-in</a>.</p>\n\n'
'<p><a class="pill" href="/resultats/">Voir les résultats <span class="arrow">→</span></a><a class="pill" href="/classement/">Voir le classement <span class="arrow">→</span></a><a class="pill" href="/parier-worlds-lol/">Parier sur les Worlds <span class="arrow">→</span></a></p>\n'
)
fr['date_modified'] = TODAY
save('content/planning.json', fr)

# ==================== 2) FR home (index.json) hero ====================
home = load('content/index.json')
body = home['body']
repls = [
    ('<span class="hero-eyebrow"><span class="dot"></span>Worlds 2026 · Swiss stage</span>',
     '<span class="hero-eyebrow"><span class="dot"></span>Worlds 2026 · Phase finale</span>'),
    ('<div class="stat"><span class="stat-value">23 oct.</span><span class="stat-label">Début du swiss stage</span></div>',
     '<div class="stat"><span class="stat-value">3 nov.</span><span class="stat-label">Début de la phase finale</span></div>'),
    ('<div class="stat"><span class="stat-value">33</span><span class="stat-label">Matchs du swiss stage</span></div>',
     '<div class="stat"><span class="stat-value">7</span><span class="stat-label">Matchs de la phase finale</span></div>'),
]
for old, new in repls:
    assert body.count(old) == 1, f"HOME: expected 1 of {old[:60]!r}, got {body.count(old)}"
    body = body.replace(old, new)
home['body'] = body
home['date_modified'] = TODAY
save('content/index.json', home)

# ==================== 3) DE spielplan ====================
de = load('content/spielplan.json')
de['meta_title'] = "Worlds 2026: Bracket & Spielplan der K.o.-Phase | esport-lol"
de['meta_description'] = ("Der komplette Worlds 2026 Bracket: Viertelfinale, Halbfinale und Finale "
                          "der K.o.-Phase mit Terminen, Uhrzeiten und Teams.")
de['h1'] = "Der Worlds 2026 Bracket: Spielplan der K.o.-Phase"
de['intro'] = ("<p class=\"lead\">Der <strong>K.o.-Baum der Worlds 2026</strong>: das Bracket der "
               "<strong>K.o.-Phase</strong> mit Viertelfinale, Halbfinale und Finale (deutsche Zeit).</p>")
de['body'] = (
'<p>Der <strong>Swiss Stage ist beendet</strong>: Die acht qualifizierten Teams stehen fest. Es folgt der <strong>K.o.-Baum</strong> mit vier <strong>Viertelfinals</strong>, zwei <strong>Halbfinals</strong> und dem <strong>Finale</strong> – alle im <strong>Best-of-Five</strong>.</p>\n'
'<div id="live-matches" class="match-list"></div>\n'
'<p>Gespielt wird in <strong>Allen (Texas)</strong>, Anstoß um <strong>23 Uhr deutscher Zeit</strong> (das Finale um 20 Uhr).</p>\n'
'<h2>Viertelfinale – 3. bis 6. November</h2>\n'
'<p>Die vier <strong>Viertelfinals</strong>: <strong>Top Esports – Invictus Gaming</strong> (Di. 3. Nov.), <strong>Gen.G – LYON</strong> (Mi. 4. Nov.), <strong>Dplus KIA – Bilibili Gaming</strong> (Do. 5. Nov.) und <strong>T1 – Karmine Corp</strong> (Fr. 6. Nov.).</p>\n'
'<p>Jeder Sieger zieht ins <strong>Halbfinale</strong> ein (7. und 8. November). Alle Teams findest du in der <a href="/de/teams/">Teamübersicht</a>.</p>\n'
'<h2>Halbfinale und Finale</h2>\n'
'<p>Die <strong>Halbfinals</strong> finden am <strong>7. und 8. November</strong> statt; die beiden Sieger stehen im Finale.</p>\n'
'<p>Das <strong>Finale der Worlds 2026</strong> steigt am <strong>Samstag, 14. November</strong>. Alle Ergebnisse findest du im <a href="/de/ergebnisse/">Ergebnisbereich</a>.</p>\n'
'<h2>Der Swiss Stage ist beendet</h2>\n'
'<p>Der <strong>Swiss Stage</strong> (23. bis 31. Oktober) hat die acht Finalisten bestimmt. Details zu Bilanzen und Ausscheiden in der <a href="/de/tabelle/">Tabelle</a>.</p>\n'
'<p>Der <strong>Play-in</strong> ist ebenfalls abgeschlossen.</p>\n'
'<p><a class="pill" href="/de/ergebnisse/">Ergebnisse ansehen <span class="arrow">→</span></a><a class="pill" href="/de/tabelle/">Tabelle ansehen <span class="arrow">→</span></a></p>\n'
)
de['date_modified'] = TODAY
save('content/spielplan.json', de)

# ==================== verify meta lengths ====================
for name, d in [('FR planning', fr), ('FR home', home), ('DE spielplan', de)]:
    print(f"{name}: meta_title={len(d['meta_title'])} meta_desc={len(d['meta_description'])}")
print("Done.")
