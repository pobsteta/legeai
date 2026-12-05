# -*- coding: utf-8 -*-
"""Tome 4 — pose une règle et une pièce de 1 € sous les dessins de parties du douglas (méthode du tome 3).

La règle et la pièce sont dessinées ici, jamais générées. L'échelle est calée sur une dimension sourcée :
cône de 8 à 10 cm, fleurs mâles d'environ 2 cm (Hermann et Lavender, 1990). On a pris 9 cm pour le cône.
La pièce de 1 € mesure 23,25 mm de diamètre. Les images dont la dimension réelle n'est pas sourcée
(graine, bourgeon, rondelle, écorces, galles) ne reçoivent pas d'échelle.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent.parent; I = R / "tomes/04-le-douglas/images"
FT = "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"; FB = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
SEP = (70, 50, 30)
def piece(d, cx, cy, diam, k=1.0):
    r = diam / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(201, 168, 86), outline=SEP, width=max(2, round(2 * k)))          # couronne dorée
    ri = r * 0.72
    d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill=(205, 205, 205), outline=SEP, width=max(1, round(k)))      # cœur argenté
    f = ImageFont.truetype(FB, max(10, int(diam * 0.42)))
    d.text((cx, cy), "1 €", font=f, fill=SEP, anchor="mm")
def bande(nom, px_cm, n_cm=None, mm=False, avec_piece=True, ref=600):
    """px_cm est donné pour l'aperçu de largeur `ref` ; l'image en pleine définition est k fois plus large."""
    im = Image.open(I / nom).convert("RGB"); W, H = im.size
    k = W / ref; px_cm = px_cm * k
    hb = int(max(64 * k, (px_cm * 2.325 + 26 * k) if avec_piece else 64 * k))
    out = Image.new("RGB", (W, H + hb), "white"); out.paste(im, (0, 0)); d = ImageDraw.Draw(out)
    f = ImageFont.truetype(FT, round(17 * k))
    x0 = 28 * k; y = H + hb // 2 + 4 * k
    if mm:                                            # px_cm est ici le nombre de pixels par millimètre
        d.rectangle([x0, y - 4 * k, x0 + px_cm, y + 4 * k], fill=SEP)
        d.text((x0 + px_cm + 12 * k, y), "1 mm", font=f, fill=SEP, anchor="lm")
    else:
        if n_cm is None: n_cm = int((W * 0.55) // px_cm)
        if avec_piece:                                # la règle s'arrête avant la pièce : place pour « cm » et une marge
            n_cm = max(1, min(n_cm, int((W - 30 * k - px_cm * 2.325 - 60 * k - x0) // px_cm)))
        for i in range(n_cm):
            d.rectangle([x0 + i * px_cm, y - 6 * k, x0 + (i + 1) * px_cm, y + 6 * k], fill=SEP if i % 2 == 0 else "white", outline=SEP, width=max(1, round(k)))
        for i in range(0, n_cm + 1, 5 if n_cm >= 10 else 1):
            d.text((x0 + i * px_cm, y - 12 * k), str(i), font=f, fill=SEP, anchor="mb")
        d.text((x0 + n_cm * px_cm + 10 * k, y), "cm", font=f, fill=SEP, anchor="lm")
        if avec_piece:
            piece(d, W - 30 * k - px_cm * 2.325 / 2, H + hb / 2, px_cm * 2.325, k)
    dst = I / nom.replace(".jpg", "-echelle.jpg"); out.save(dst, quality=90); print(dst.name, out.size)
import glob
def f(prefixe):
    return [p for p in sorted(glob.glob(str(I / (prefixe + "*.jpg")))) if not p.endswith("-echelle.jpg")][0].split("/")[-1]
bande(f("p04-05-"), 52.8, 8, ref=600)      # cône : 475 px pour 9 cm
bande(f("p17-"), 64.0, 8, ref=800)         # cône : 580 px pour 9 cm
bande(f("p19-"), 71.0, 8, ref=1024)        # cône de gauche : 640 px pour 9 cm ; la bractée et la souris sont grossies
bande(f("p21-"), 46.0, 8, ref=600)         # cône ouvert : 415 px pour 9 cm
bande(f("p22-"), 78.5, 8, ref=1024)        # cône couché : environ 707 px pour 9 cm
bande(f("p28-"), 72.5, 8, ref=1024)        # cône coupé, à droite : 653 px pour 9 cm ; graine et écaille sont grossies
bande(f("p10-"), 75.0, 8, ref=1024)        # fleurs mâles : environ 150 px pour 2 cm ; la fleur femelle est grossie
bande(f("p56-"), 40.0, 10, ref=1024)       # cône : 360 px pour 9 cm
