#!/usr/bin/env python3
"""Génère le visuel de pitch « review bookmaker » pour esport-lol.com.
Format 1600x1000, style éditorial sombre (or + vert), cohérent avec la marque."""
import math
from PIL import Image, ImageDraw, ImageFont

# --- palette (design system esport-lol) ---
BG      = (11, 11, 13)
PANEL   = (20, 20, 22)
PANEL2  = (24, 24, 27)
BORDER  = (35, 35, 38)
BORDER2 = (46, 46, 50)
GOLD    = (200, 169, 106)
GOLD2   = (224, 197, 143)
GREEN   = (34, 197, 94)
GREEN_D = (21, 128, 61)
TEXT    = (236, 236, 233)
MUTED   = (154, 154, 148)
FAINT   = (98, 98, 93)
DARK    = (4, 18, 10)
GREEN_BG = (17, 33, 24)

W, H = 1600, 1000
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

NEWYORK = "/System/Library/Fonts/NewYork.ttf"
ARIAL   = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIAL_B = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

def tw(s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1]

def text(x, y, s, font, fill, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def ctext(cx, y, s, font, fill):
    w, _ = tw(s, font)
    text(cx - w / 2, y, s, font, fill)

def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    d.polygon(pts, fill=fill)

def card(x0, y0, x1, y1, radius=16, fill=PANEL, outline=BORDER, width=1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill, outline=outline, width=width)

def bar(x0, y0, x1, y1, radius=None, fill=PANEL2):
    r = radius if radius is not None else (y1 - y0) // 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)

# ============================================================
# HEADER (pitch)
# ============================================================
eyebrow = F(ARIAL_B, 20)
text(70, 66, "P A C K   R E V I E W   B O O K M A K E R", eyebrow, GOLD)

title = F(NEWYORK, 68)
text(70, 112, "Une page review qui ranke", title, TEXT)
text(70, 200, "et convertit", title, GOLD)

sub = F(ARIAL, 23)
text(70, 278, "Review clé en main pour bookmakers — SEO + conversion, sur un site qui génère déjà du trafic organique qualifié.", sub, MUTED)

# ============================================================
# MOCKUP PAGE REVIEW (colonne gauche)
# ============================================================
mx0, my0 = 70, 340
mx1, my1 = 950, 930
card(mx0, my0, mx1, my1, radius=18, fill=BG, outline=BORDER2)

# barre navigateur
nav_h = 52
d.rounded_rectangle([mx0, my0, mx1, my0 + nav_h], radius=18, fill=PANEL2)
d.rectangle([mx0, my0 + nav_h - 18, mx1, my0 + nav_h], fill=PANEL2)
for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
    d.ellipse([mx0 + 26 + i * 28, my0 + 21, mx0 + 38 + i * 28, my0 + 33], fill=col)
# barre URL
bar(mx0 + 120, my0 + 16, mx1 - 26, my0 + 36, radius=10, fill=(17, 17, 20))
d.ellipse([mx0 + 140, my0 + 23, mx0 + 152, my0 + 35], outline=FAINT, width=2)  # cadenas
text(mx0 + 162, my0 + 26, "esport-lol.com/avis-betninja", F(ARIAL, 16), FAINT)

# contenu
cx = mx0 + 34
# breadcrumb
text(cx, my0 + nav_h + 22, "Accueil  ›  Pari esport  ›  BetNinja", F(ARIAL, 13), FAINT)
# H1
text(cx, my0 + nav_h + 46, "BetNinja Avis 2026", F(NEWYORK, 40), TEXT)
# note étoiles
sy = my0 + nav_h + 108
for i in range(5):
    star(cx + 8 + i * 30, sy, 13, GOLD)
text(cx + 8 + 5 * 30 + 12, sy - 1, "4,7/5", F(ARIAL_B, 22), GOLD2, anchor="lm")
w_note, _ = tw("4,7/5", F(ARIAL_B, 22))
text(cx + 8 + 5 * 30 + 12 + w_note + 10, sy - 1, "· notre avis", F(ARIAL, 17), MUTED, anchor="lm")

# bandeau bonus (vert)
bx0, by0 = cx, my0 + nav_h + 150
bx1, by1 = mx1 - 34, by0 + 96
card(bx0, by0, bx1, by1, radius=14, fill=GREEN_BG, outline=GREEN, width=1)
d.rectangle([bx0, by0, bx0 + 5, by1], fill=GREEN)
# badge bonus
badge = "BONUS"
bw, bh = tw(badge, F(ARIAL_B, 14))
bar(bx0 + 22, by0 + 16, bx0 + 22 + bw + 20, by0 + 16 + bh + 10, radius=8, fill=GREEN)
text(bx0 + 22 + (bw + 20) / 2, by0 + 16 + bh / 2 + 5, badge, F(ARIAL_B, 14), DARK, anchor="mm")
text(bx0 + 22 + bw + 38, by0 + 18, "75 % jusqu'à 500 €", F(ARIAL_B, 26), TEXT, anchor="lm")
text(bx0 + 22 + bw + 38, by0 + 52, "Code promo exclusif — sans condition de mise [exemple]", F(ARIAL, 15), MUTED, anchor="lm")
# bouton CTA
btn = "Récupérer le bonus"
btw, bth = tw(btn, F(ARIAL_B, 19))
px0, py0 = bx1 - 24 - btw - 46, by0 + 24
px1, py1 = bx1 - 24, py0 + 48
d.rounded_rectangle([px0, py0, px1, py1], radius=12, fill=GREEN)
text((px0 + px1) / 2, (py0 + py1) / 2, btn, F(ARIAL_B, 19), DARK, anchor="mm")

# lignes de texte simulées
ly = by1 + 34
for i, wfrac in enumerate([0.96, 1.0, 0.88, 0.94, 0.62]):
    bar(cx, ly + i * 26, cx + int((mx1 - 34 - cx) * wfrac), ly + i * 26 + 10, radius=5, fill=(30, 30, 34))

# fiche identité mini
fy = ly + 5 * 26 + 26
card(cx, fy, mx1 - 34, fy + 128, radius=12, fill=PANEL, outline=BORDER)
fh = F(ARIAL, 15)
rows = [("Bonus", "75 % jusqu'à 500 €"), ("Licence", "Offshore [à vérifier]"), ("Spécialité", "Esport · LoL / CS2"), ("Dépôts", "Crypto-monnaies")]
for i, (k, v) in enumerate(rows):
    ry = fy + 16 + i * 26
    text(cx + 20, ry, k, F(ARIAL_B, 14), MUTED)
    text(cx + 180, ry, v, fh, TEXT)

# ============================================================
# COLONNE DROITE (métriques + livrables)
# ============================================================
rx0 = 990
rx1 = 1530
text(rx0, 340, "Ce que votre marque obtient", F(NEWYORK, 30), GOLD)

metrics = [
    ("150K+", "impressions / mois"),
    ("3 200+", "clics / mois"),
    ("2,4 %", "CTR mobile (organique)"),
]
my = 390
for val, lab in metrics:
    card(rx0, my, rx1, my + 108, radius=14, fill=PANEL, outline=BORDER)
    text(rx0 + 26, my + 18, val, F(NEWYORK, 46), GOLD2)
    text(rx0 + 26, my + 78, lab, F(ARIAL, 18), MUTED)
    my += 108 + 16

# livrables
text(rx0, my + 10, "Livrables inclus", F(ARIAL_B, 17), TEXT)
items = [
    "Page review optimisée SEO (title, H1, maillage)",
    "Schema Review + FAQ — résultats enrichis",
    "CTA affiliés + code promo dédié",
    "Design éditorial premium, mobile-first",
    "Intégrée au silo « pari esport » indexé",
]
iy = my + 44
for it in items:
    d.ellipse([rx0 + 4, iy + 5, rx0 + 14, iy + 15], fill=GOLD)
    text(rx0 + 28, iy, it, F(ARIAL, 18), TEXT)
    iy += 34

# ============================================================
# BAS (CTA contact)
# ============================================================
card(70, 950, 1530, 1000, radius=16, fill=PANEL, outline=BORDER)
cta_txt = "Votre bookmaker, même structure, même optimisation"
text(70 + 30, 966, cta_txt, F(NEWYORK, 26), TEXT)
text(70 + 30 + tw(cta_txt, F(NEWYORK, 26))[0] + 16, 968, "→  esport-lol.com/contact", F(ARIAL_B, 24), GOLD, anchor="lm")

out = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir/drafts/pitch-review-bookmaker.jpg"
img.save(out, "JPEG", quality=92)
print("OK ->", out)
print("size:", img.size)
