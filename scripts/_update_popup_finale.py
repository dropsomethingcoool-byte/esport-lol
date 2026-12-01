#!/usr/bin/env python3
"""Actualise le pop-up flash pour la finale (Gen.G vs BLG) dans base.html + base_de.html.

- Détecte la finale (match knockouts au startTime max) -> libellé « La finale » / « Das Finale ».
- Logos statiques gen/blg, CTA « Parier sur la finale » / « Auf das Finale wetten ».
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, "templates")

ISFINAL_OLD = (
    "          if (!match) return;\n"
    "          var live = match.state === 'inProgress';\n"
)
ISFINAL_NEW = (
    "          if (!match) return;\n"
    "          var isFinal = false;\n"
    "          (function () {\n"
    "            var maxTs = -1, maxId = null;\n"
    "            (d.stages || []).forEach(function (st) {\n"
    "              if (st.slug !== 'knockouts') return;\n"
    "              (st.matches || []).forEach(function (m) {\n"
    "                if (m.startTime) {\n"
    "                  var ts = new Date(m.startTime).getTime();\n"
    "                  if (ts > maxTs) { maxTs = ts; maxId = m.id; }\n"
    "                }\n"
    "              });\n"
    "            });\n"
    "            isFinal = (maxId === match.id);\n"
    "          })();\n"
    "          var live = match.state === 'inProgress';\n"
)

LOGOA_OLD = (
    '          <img class="kc-flash-logo" id="kc-flash-logo-a" src="/assets/img/teams/t1.webp" alt="T1" loading="eager">\n'
    '          <div class="kc-flash-code" id="kc-flash-code-a">T1</div>\n'
)
LOGOA_NEW = (
    '          <img class="kc-flash-logo" id="kc-flash-logo-a" src="/assets/img/teams/gen.webp" alt="Gen.G Esports" loading="eager">\n'
    '          <div class="kc-flash-code" id="kc-flash-code-a">GEN</div>\n'
)

VARS_OLD = (
    "          var eyebrow = document.getElementById('kc-flash-eyebrow');\n"
    "          var count = document.getElementById('kc-flash-count');\n"
)
VARS_NEW = (
    "          var eyebrow = document.getElementById('kc-flash-eyebrow');\n"
    "          var count = document.getElementById('kc-flash-count');\n"
    "          var cta = document.getElementById('kc-flash-cta');\n"
    "          if (cta && isFinal) cta.textContent = __CTA_FINAL__;\n"
)


def sub(text, old, new, tag):
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"✗ [{tag}] occurrence attendue = 1, trouvée = {n}\n---\n{old[:200]}")
    return text.replace(old, new)


def apply(path, repl):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    for old, new, tag in repl:
        t = sub(t, old, new, tag)
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    print(f"[ok] {os.path.basename(path)}")


# ---- Commun aux deux templates ----
common = [
    (ISFINAL_OLD, ISFINAL_NEW, "isFinal-detection"),
    (LOGOA_OLD, LOGOA_NEW, "logo-a gen"),
    (VARS_OLD, VARS_NEW, "vars+cta"),
]

# ---- FR (base.html) ----
fr = common + [
    (
        "  <!-- Pop-up flash : parier sur le prochain match de la phase finale (une seule fois, réapparaît le jour J / en direct) -->\n",
        "  <!-- Pop-up flash : parier sur la finale des Worlds (une seule fois, réapparaît le jour J / en direct) -->\n",
        "comment-fr",
    ),
    (
        'aria-label="Parier sur le prochain match de la phase finale"',
        'aria-label="Parier sur la finale des Worlds 2026"',
        "aria-fr",
    ),
    (
        '<span class="kc-flash-eyebrow" id="kc-flash-eyebrow"><span class="kc-flash-dot"></span> Prochain gros match</span>',
        '<span class="kc-flash-eyebrow" id="kc-flash-eyebrow"><span class="kc-flash-dot"></span> La finale</span>',
        "eyebrow-fr",
    ),
    (
        '<a class="kc-flash-cta" href="/go/lol" rel="nofollow sponsored noopener" target="_blank">Parier sur le match →</a>',
        '<a class="kc-flash-cta" id="kc-flash-cta" href="/go/lol" rel="nofollow sponsored noopener" target="_blank">Parier sur la finale →</a>',
        "cta-fr",
    ),
    (
        "          var cta = document.getElementById('kc-flash-cta');\n"
        "          if (cta && isFinal) cta.textContent = __CTA_FINAL__;\n",
        "          var cta = document.getElementById('kc-flash-cta');\n"
        "          if (cta && isFinal) cta.textContent = 'Parier sur la finale →';\n",
        "cta-js-fr",
    ),
    (
        "              eyebrow.innerHTML = '<span class=\"kc-flash-dot\"></span> ' + (sameDay ? 'Gros match ce soir' : 'Gros match le ' + fmtDay(match.startTime));\n",
        "              var label = isFinal ? 'La finale' : 'Gros match';\n"
        "              eyebrow.innerHTML = '<span class=\"kc-flash-dot\"></span> ' + (sameDay ? label + ' ce soir' : label + ' le ' + fmtDay(match.startTime));\n",
        "render-fr",
    ),
]

# ---- DE (base_de.html) ----
de = common + [
    (
        "  <!-- Pop-up flash : auf das nächste K.o.-Spiel wetten (nur einmal, erscheint am Spieltag / live erneut) -->\n",
        "  <!-- Pop-up flash : auf das Finale der Worlds wetten (nur einmal, erscheint am Spieltag / live erneut) -->\n",
        "comment-de",
    ),
    (
        'aria-label="Auf das nächste K.o.-Spiel wetten"',
        'aria-label="Auf das Finale der Worlds 2026 wetten"',
        "aria-de",
    ),
    (
        '<span class="kc-flash-eyebrow" id="kc-flash-eyebrow"><span class="kc-flash-dot"></span> Nächstes Top-Spiel</span>',
        '<span class="kc-flash-eyebrow" id="kc-flash-eyebrow"><span class="kc-flash-dot"></span> Das Finale</span>',
        "eyebrow-de",
    ),
    (
        '<a class="kc-flash-cta" href="/de/go/" rel="nofollow sponsored noopener" target="_blank">Auf das Spiel wetten →</a>',
        '<a class="kc-flash-cta" id="kc-flash-cta" href="/de/go/" rel="nofollow sponsored noopener" target="_blank">Auf das Finale wetten →</a>',
        "cta-de",
    ),
    (
        "          var cta = document.getElementById('kc-flash-cta');\n"
        "          if (cta && isFinal) cta.textContent = __CTA_FINAL__;\n",
        "          var cta = document.getElementById('kc-flash-cta');\n"
        "          if (cta && isFinal) cta.textContent = 'Auf das Finale wetten →';\n",
        "cta-js-de",
    ),
    (
        "              eyebrow.innerHTML = '<span class=\"kc-flash-dot\"></span> ' + (sameDay ? 'Top-Spiel heute' : 'Top-Spiel am ' + fmtDay(match.startTime));\n",
        "              var label = isFinal ? 'Das Finale' : 'Top-Spiel';\n"
        "              eyebrow.innerHTML = '<span class=\"kc-flash-dot\"></span> ' + (sameDay ? label + ' heute' : label + ' am ' + fmtDay(match.startTime));\n",
        "render-de",
    ),
]

apply(os.path.join(TEMPLATES, "base.html"), fr)
apply(os.path.join(TEMPLATES, "base_de.html"), de)
print("✓ pop-up actualisé (FR + DE)")
