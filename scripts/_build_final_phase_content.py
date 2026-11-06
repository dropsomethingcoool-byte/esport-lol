#!/usr/bin/env python3
"""Phase finale — contenu manquant : récap IG-LYON (FR) + article « qui sort des quarts »
(FR+DE) + mise à jour « tirage au sort » (bracket) + blog (FR/DE) + hreflang.

Idempotent par construction (remplacements de sous-chaînes uniques + création de fichiers).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

TODAY = "2026-11-04"

CTA_FR = (
    '<div class="cta-affiliate"><div class="cta-box">\n'
    '<span class="cta-bonus">Bonus de dépôt 75 % jusqu\'à 500 €</span>\n'
    '<div class="cta-box-title">Parier sur les Worlds LoL</div>\n'
    '<p>Suivez les cotes des prochains matchs des Worlds 2026 et placez vos paris esport sur BetNinja.</p>\n'
    '<a class="cta-btn" href="/parier-worlds-lol/" data-go="L2dvL2xvbA==" rel="nofollow sponsored noopener" target="_blank">Parier sur les Worlds <span class="cta-arrow">→</span></a>\n'
    '<p class="cta-disclosure">18+ · Jouer comporte des risques · Lien partenaire.</p>\n'
    '</div></div>'
)


def save(slug, data):
    path = os.path.join(CONTENT, slug + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"  créé {slug}.json")


def load(slug):
    with open(os.path.join(CONTENT, slug + ".json"), encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# 1) Récap manquant FR : ig-vs-lyon-resume (IG 2-1 LYON, swiss, 28/10)
# ---------------------------------------------------------------------------
ig_logo = "https://static.lolesports.com/teams/1634762917340_300px-Invictus_Gaming_logo.png"
lyon_logo = "https://static.lolesports.com/teams/1743717443673_isotypelyon-03.png"
recap_body = (
    CTA_FR + "\n\n"
    '<div class="matchup-hero"><div class="matchup-team">'
    f'<img class="matchup-logo" src="{ig_logo}" alt="Logo Invictus Gaming — Worlds 2026" loading="lazy">'
    '<span class="matchup-name">Invictus Gaming</span></div>'
    '<div class="matchup-score"><span class="matchup-score-val">2 – 1</span><span class="matchup-score-label">Score final</span></div>'
    '<div class="matchup-team">'
    f'<img class="matchup-logo" src="{lyon_logo}" alt="Logo Lyon — Worlds 2026" loading="lazy">'
    '<span class="matchup-name">Lyon</span></div></div>'
    '<h2>Le déroulé de la série</h2>'
    '<p>Invictus Gaming s\'impose 2-1 face à Lyon au terme d\'une série disputée.</p>\n'
    '<h2>La suite pour les deux équipes</h2>'
    '<p>Au swiss stage, il faut 3 victoires pour se qualifier et 3 défaites pour être éliminé. '
    'Invictus Gaming enchaîne et se rapproche de la phase finale, tandis que Lyon devra réagir dès le prochain tour.</p>\n'
    '<p class="source-line">Source : <a href="https://lolesports.com" rel="nofollow noopener" target="_blank">Lolesports</a> — données officielles du match.</p>'
)
save("ig-vs-lyon-resume", {
    "slug": "ig-vs-lyon-resume",
    "type": "article",
    "silo": "blog",
    "match_id": "115660540726095065",
    "title": "Invictus Gaming vs Lyon : résumé du match",
    "meta_title": "Invictus Gaming vs Lyon : résumé du match",
    "meta_description": "Invictus Gaming s'impose 2-1 face à Lyon lors des Worlds 2026.",
    "h1": "Invictus Gaming vs Lyon : résumé du match",
    "intro": '<p class="lead">Invictus Gaming a battu Lyon 2-1 aux Worlds 2026.</p>',
    "body": recap_body,
    "related": [
        {"slug": "planning", "anchor": "planning des Worlds"},
        {"slug": "classement", "anchor": "classement des Worlds"},
        {"slug": "resultats", "anchor": "résultats en direct"},
        {"slug": "blog", "anchor": "tous les résumés"},
    ],
    "date_modified": "2026-10-29",
    "date_published": "2026-10-29",
})

# ---------------------------------------------------------------------------
# 2) Article (a) FR : quarts-de-finale-worlds-2026
# ---------------------------------------------------------------------------
qf_fr_body = (
    CTA_FR + "\n\n"
    '<h2>Le bracket des quarts de finale</h2>'
    '<p>Le <strong>bracket de la phase finale</strong> des Worlds 2026 réunit huit équipes '
    'pour quatre <strong>quarts de finale</strong> disputés en Bo5 à Allen (Texas) :</p>'
    '<p><strong>Top Esports</strong> vs <strong>Invictus Gaming</strong> — mardi 3 novembre</p>'
    '<p><strong>Gen.G Esports</strong> vs <strong>Lyon</strong> — mercredi 4 novembre</p>'
    '<p><strong>Dplus KIA</strong> vs <strong>Bilibili Gaming</strong> — jeudi 5 novembre</p>'
    '<p><strong>T1</strong> vs <strong>Karmine Corp</strong> — vendredi 6 novembre</p>\n'
    '<h2>Invictus Gaming, premier qualifié</h2>'
    '<p>Le premier quart a déjà livré son verdict : <strong>Invictus Gaming a éliminé Top Esports 3-1</strong>, '
    'le 3 novembre. Le club rejoint ainsi les demi-finales, où il affrontera le vainqueur de Gen.G Esports – Lyon.</p>\n'
    '<h2>Les trois quarts à venir</h2>'
    '<p><strong>Gen.G Esports</strong> affronte <strong>Lyon</strong> le mercredi 4 novembre. '
    'La tête de série coréenne part favorite face à la surprise du swiss stage.</p>'
    '<p><strong>Dplus KIA</strong> défie <strong>Bilibili Gaming</strong> le jeudi 5 novembre, '
    'puis <strong>T1</strong> retrouve <strong>Karmine Corp</strong> le vendredi 6 novembre.</p>\n'
    '<h2>Demi-finales et finale</h2>'
    '<p>Les deux <strong>demi-finales</strong> se jouent les samedi 7 et dimanche 8 novembre. '
    'La <strong>finale</strong> aura lieu le samedi 14 novembre. Retrouvez le bracket complet sur la page du '
    '<a href="/planning/">planning des Worlds</a>.</p>\n'
    '<p><a class="pill" href="/resultats/">Voir les résultats <span class="arrow">→</span></a>'
    '<a class="pill" href="/classement/">Voir le classement <span class="arrow">→</span></a>'
    '<a class="pill" href="/parier-worlds-lol/">Parier sur les Worlds <span class="arrow">→</span></a></p>'
)
save("quarts-de-finale-worlds-2026", {
    "slug": "quarts-de-finale-worlds-2026",
    "type": "article",
    "silo": "blog",
    "title": "Quarts de finale des Worlds 2026 : qui sort vainqueur ?",
    "meta_title": "Quarts de finale Worlds 2026 : bracket et résultats",
    "meta_description": "Le bracket des quarts de finale des Worlds 2026 : affiches, dates et résultats. Invictus Gaming a éliminé Top Esports 3-1 et file en demi-finale.",
    "h1": "Quarts de finale des Worlds 2026 : qui sort vainqueur ?",
    "intro": '<p class="lead">Le <strong>swiss stage est terminé</strong> : place aux <strong>quarts de finale des Worlds 2026</strong>. Voici le bracket, les dates et les résultats des quatre affiches.</p>',
    "body": qf_fr_body,
    "related": [
        {"slug": "planning", "anchor": "planning des Worlds"},
        {"slug": "classement", "anchor": "classement des Worlds"},
        {"slug": "resultats", "anchor": "résultats en direct"},
        {"slug": "blog", "anchor": "tous les résumés"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
})

# ---------------------------------------------------------------------------
# 3) Article (a) DE : viertelfinale-worlds-2026
# ---------------------------------------------------------------------------
qf_de_body = (
    '<h2>Der Viertelfinal-Bracket</h2>'
    '<p>Der <strong>Bracket der K.o.-Phase</strong> der Worlds 2026 bringt acht Teams '
    'in vier <strong>Viertelfinals</strong> (Best-of-Five) in Allen (Texas) zusammen:</p>'
    '<p><strong>Top Esports</strong> vs <strong>Invictus Gaming</strong> — Di. 3. November</p>'
    '<p><strong>Gen.G Esports</strong> vs <strong>Lyon</strong> — Mi. 4. November</p>'
    '<p><strong>Dplus KIA</strong> vs <strong>Bilibili Gaming</strong> — Do. 5. November</p>'
    '<p><strong>T1</strong> vs <strong>Karmine Corp</strong> — Fr. 6. November</p>\n'
    '<h2>Invictus Gaming als erster Halbfinalist</h2>'
    '<p>Das erste Viertelfinale ist entschieden: <strong>Invictus Gaming hat Top Esports mit 3:1 besiegt</strong> '
    '(3. November) und steht im Halbfinale. Dort trifft das Team auf den Sieger von Gen.G Esports – Lyon.</p>\n'
    '<h2>Die drei ausstehenden Viertelfinals</h2>'
    '<p><strong>Gen.G Esports</strong> trifft am 4. November auf <strong>Lyon</strong>, '
    '<strong>Dplus KIA</strong> am 5. November auf <strong>Bilibili Gaming</strong> und '
    '<strong>T1</strong> am 6. November auf <strong>Karmine Corp</strong>.</p>\n'
    '<h2>Halbfinale und Finale</h2>'
    '<p>Die <strong>Halbfinals</strong> finden am 7. und 8. November statt, das <strong>Finale</strong> am 14. November. '
    'Den kompletten Spielplan findest du auf der Seite zum <a href="/de/spielplan/">Worlds 2026 Spielplan</a>.</p>\n'
    '<p><a class="pill" href="/de/ergebnisse/">Ergebnisse ansehen <span class="arrow">→</span></a>'
    '<a class="pill" href="/de/tabelle/">Tabelle ansehen <span class="arrow">→</span></a></p>'
)
save("viertelfinale-worlds-2026", {
    "slug": "viertelfinale-worlds-2026",
    "lang": "de",
    "type": "article",
    "silo": "blog",
    "title": "Worlds 2026 Viertelfinale: Wer kommt weiter?",
    "meta_title": "Worlds 2026 Viertelfinale: Bracket & Ergebnisse",
    "meta_description": "Das Viertelfinale der Worlds 2026: der Bracket, die Termine und die Ergebnisse. Invictus Gaming hat Top Esports 3:1 geschlagen.",
    "h1": "Worlds 2026 Viertelfinale: Wer kommt weiter?",
    "intro": '<p class="lead">Der <strong>Swiss Stage ist beendet</strong>: Jetzt folgt das <strong>Viertelfinale der Worlds 2026</strong>. Hier sind Bracket, Termine und Ergebnisse.</p>',
    "body": qf_de_body,
    "related": [
        {"slug": "spielplan", "anchor": "Spielplan der Worlds"},
        {"slug": "tabelle", "anchor": "Tabelle der Worlds"},
        {"slug": "ergebnisse", "anchor": "Ergebnisse live"},
    ],
    "date_modified": TODAY,
    "date_published": TODAY,
})

# ---------------------------------------------------------------------------
# 4) Mise à jour « tirage au sort » : bracket phase finale en tête
# ---------------------------------------------------------------------------
tirage = load("tirage-au-sort-worlds-2026")
tirage["meta_title"] = "Tirage au sort Worlds 2026 : bracket phase finale"
tirage["meta_description"] = "Le tirage au sort de la phase finale des Worlds 2026 : le bracket complet des quarts de finale, demi-finales et finale, avec dates et résultats."
tirage["h1"] = "Tirage au sort des Worlds 2026 : le bracket de la phase finale"
tirage["intro"] = '<p class="lead">Le tirage au sort des Worlds 2026 est complet : voici le <strong>bracket de la phase finale</strong> — quatre quarts de finale, deux demi-finales et la finale.</p>'

new_section = (
    '<h2>Le bracket de la phase finale</h2>'
    '<p>Le <strong>swiss stage est terminé</strong> : les huit équipes qualifiées sont connues et le tirage au sort '
    'a dessiné le <strong>bracket de la phase finale</strong>. Quatre quarts de finale en Bo5 :</p>'
    '<p><strong>Top Esports</strong> vs <strong>Invictus Gaming</strong> — 3 novembre (Invictus Gaming qualifié, 3-1)</p>'
    '<p><strong>Gen.G Esports</strong> vs <strong>Lyon</strong> — 4 novembre</p>'
    '<p><strong>Dplus KIA</strong> vs <strong>Bilibili Gaming</strong> — 5 novembre</p>'
    '<p><strong>T1</strong> vs <strong>Karmine Corp</strong> — 6 novembre</p>'
    '<p>Les deux <strong>demi-finales</strong> se jouent les 7 et 8 novembre, et la <strong>finale</strong> le 14 novembre.</p>'
    '<h2>Le tirage au sort du swiss stage</h2>'
)
body = tirage["body"]
assert '<h2>Le tirage au sort</h2>' in body, "H2 tirage au sort introuvable"
body = body.replace('<h2>Le tirage au sort</h2>', new_section, 1)
tirage["body"] = body
tirage["date_modified"] = TODAY
save("tirage-au-sort-worlds-2026", tirage)

# ---------------------------------------------------------------------------
# 5) blog.json : insérer le récap ig-vs-lyon + l'article « qui sort »
# ---------------------------------------------------------------------------
blog = load("blog")
b = blog["body"]

anchor_recap = '<p class="recap-item"><a href="/t1-vs-mkoi-resume/">'
assert anchor_recap in b, "ancre récap t1-vs-mkoi introuvable"
b = b.replace(
    anchor_recap,
    '<p class="recap-item"><a href="/ig-vs-lyon-resume/">Invictus Gaming vs Lyon : résumé du match</a><span class="recap-date">· 2026-10-29</span></p>\n' + anchor_recap,
    1,
)

anchor_actu = '<p><a href="/tirage-au-sort-worlds-2026/">Tirage au sort du swiss stage</a> — les 8 affiches de la première journée du 23 octobre.</p>'
assert anchor_actu in b, "ancre actu tirage au sort introuvable"
b = b.replace(
    anchor_actu,
    '<p><a href="/tirage-au-sort-worlds-2026/">Tirage au sort des Worlds 2026</a> — le bracket de la phase finale.</p>'
    '<p><a href="/quarts-de-finale-worlds-2026/">Quarts de finale des Worlds 2026</a> — le bracket et les résultats.</p>',
    1,
)
blog["body"] = b
blog["date_modified"] = TODAY
save("blog", blog)

# ---------------------------------------------------------------------------
# 6) blog-de.json : lien vers l'article DE
# ---------------------------------------------------------------------------
blogde = load("blog-de")
bd = blogde["body"]
anchor_de = '<p>Alle <strong>Spielberichte</strong> der Worlds 2026: Ergebnisse, Spielverlauf und die VODs zum Nachschauen.</p><h2>Spielberichte</h2>'
assert anchor_de in bd, "ancre intro blog-de introuvable"
bd = bd.replace(
    anchor_de,
    '<p>Alle <strong>Spielberichte</strong> der Worlds 2026: Ergebnisse, Spielverlauf und die VODs zum Nachschauen.</p>'
    '<p><a href="/viertelfinale-worlds-2026/">Worlds 2026 Viertelfinale</a> — der Bracket und die Ergebnisse der K.o.-Phase.</p>'
    '<h2>Spielberichte</h2>',
    1,
)
blogde["body"] = bd
blogde["date_modified"] = TODAY
save("blog-de", blogde)

print("Done.")
