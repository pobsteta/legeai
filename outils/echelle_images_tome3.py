# -*- coding: utf-8 -*-
"""Tome 3 — pose une règle et une pièce de 1 € sous les dessins de parties de l'épicéa.

La règle et la pièce sont dessinées ici, jamais générées. L'échelle est calée sur une dimension sourcée :
cône de 10 à 16 cm (Flore forestière française, t. 2, p. 391), galerie maternelle de 8 à 15 cm et
typographe de 4,5 à 6 mm (Nageleisen et Grégoire, 2021). La pièce de 1 € mesure 23,25 mm de diamètre.
Les images dont la dimension réelle n'est pas sourcée (graine, fleurs, galle) ne reçoivent pas d'échelle.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent.parent; I = R / "tomes/03-l-epicea/images"
FT = "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"; FB = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
SEP = (70, 50, 30)
def piece(d, cx, cy, diam):
    r = diam / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(201, 168, 86), outline=SEP, width=2)          # couronne dorée
    ri = r * 0.72
    d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill=(205, 205, 205), outline=SEP, width=1)      # cœur argenté
    f = ImageFont.truetype(FB, max(10, int(diam * 0.42)))
    d.text((cx, cy), "1 €", font=f, fill=SEP, anchor="mm")
def bande(nom, px_cm, n_cm=None, mm=False, avec_piece=True):
    im = Image.open(I / nom).convert("RGB"); W, H = im.size
    hb = int(max(64, (px_cm * 2.325 + 26) if avec_piece else 64))
    out = Image.new("RGB", (W, H + hb), "white"); out.paste(im, (0, 0)); d = ImageDraw.Draw(out)
    f = ImageFont.truetype(FT, 17)
    x0 = 28; y = H + hb // 2 + 4
    if mm:                                            # px_cm est ici le nombre de pixels par millimètre
        d.rectangle([x0, y - 4, x0 + px_cm, y + 4], fill=SEP)
        d.text((x0 + px_cm + 12, y), "1 mm", font=f, fill=SEP, anchor="lm")
    else:
        if n_cm is None: n_cm = int((W * 0.55) // px_cm)
        for k in range(n_cm):
            d.rectangle([x0 + k * px_cm, y - 6, x0 + (k + 1) * px_cm, y + 6], fill=SEP if k % 2 == 0 else "white", outline=SEP)
        for k in range(0, n_cm + 1, 5 if n_cm >= 10 else 1):
            d.text((x0 + k * px_cm, y - 12), str(k), font=f, fill=SEP, anchor="mb")
        d.text((x0 + n_cm * px_cm + 10, y), "cm", font=f, fill=SEP, anchor="lm")
        if avec_piece:
            piece(d, W - 30 - px_cm * 2.325 / 2, H + hb / 2, px_cm * 2.325)
    dst = I / nom.replace(".jpg", "-echelle.jpg"); out.save(dst, quality=92); print(dst.name, out.size)
bande("p04-05-rameau-cone_IfGEEbjtvE.jpg", 36.3, 10)          # cône : 580 px pour 16 cm
bande("p15-galeries_WDJoSURcXe.jpg", 38.0, 10)                # galerie maternelle : environ 340 px, soit 9 cm (fourchette 8-15 cm)
bande("p19-trois-cones-manges_WDJmnbFcXe.jpg", 48.0, 10)        # cône du pic : environ 660 px, soit près de 14 cm (Flore : 10 à 16 cm)
bande("p26-cone-sec-mouille_ks8ggAV16B-recadre.jpg", 37.8, 10)        # cône fermé : 492 px pour 13 cm
bande("p11-typographe-planche_4RKMqV89Aa.jpg", 187, mm=True, avec_piece=False)   # corps : environ 935 px, posé à 5 mm (4,5 à 6 mm)
