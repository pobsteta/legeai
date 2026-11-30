# -*- coding: utf-8 -*-
"""Planches d'identification du tome 2 (pages 4-5), avec la pièce de 1 € à l'échelle de chaque dessin.

Usage (depuis la racine du dépôt) : python3 outils/planches_tome2.py

Échelle : comme au tome 1, l'échelle de chaque dessin (pixels par centimètre) est ESTIMÉE d'après les dimensions
typiques données dans le texte des pages 4-5 et leurs sources (aiguille de 1,5 à 3 cm, cône de 10 à 15 cm), pas
mesurée sur photo. Pour l'édition définitive, la pièce sera dans le cadre des photographies de l'auteur.
"""
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compose_planches import piece, PIECE_MM, f_foot, INK, GREY, wrap  # noqa: E402

I = "tomes/02-le-sapin/images/"
# fichier : (pixels par cm estimés, base de l'estimation, coin préféré)
ECHELLE = {
    "p04-05-rameau-face-superieure_bxec6Rn5Y2.jpg": (62, "aiguille de 2 cm environ (125 px)"),
    "p04-05-rameau-face-inferieure_bxecdtc5Y2.jpg": (105, "aiguille de 2,5 cm environ (260 px)"),
    "p04-05-cones-dresses-axes-nus_bxeciCH5Y2.jpg": (11.5, "cône de 12 cm environ (140 px)"),
    "p04-05-cone-bractees_N2KUp146D9.jpg": (55, "cône de 12 cm environ (650 px)"),
    "p04-05-ecorce-vieux-sapin_Eb0AyheuuO.jpg": (20, "pan d'écorce d'environ 30 cm de large"),
}
# la graine est trop grossie pour une pièce entière : barre d'un centimètre
GRAINE = ("p04-05-p19-graine-et-aile_p897kqDehw.jpg", 280, "graine de 9 mm environ (250 px)")


def libre(im, cx, cy, r):
    g = im.convert("L").load()
    w, h = im.size
    for y in range(max(0, cy - r), min(h, cy + r), 3):
        for x in range(max(0, cx - r), min(w, cx + r), 3):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r and g[x, y] < 215:
                return False
    return True


def avec_piece(fn):
    im = Image.open(I + fn).convert("RGB")
    ppcm, _ = ECHELLE[fn]
    R = max(10, int(round(PIECE_MM / 10 * ppcm / 2)))
    w, h = im.size
    m = 16
    pos = None
    for cy in range(h - R - m, R + m, -6):
        for cx in list(range(w - R - m, R + m, -6)) + list(range(R + m, w - R - m, 6)):
            if libre(im, cx, cy, R + 8):
                pos = (cx, cy); break
        if pos:
            break
    if pos is None and fn.startswith("p04-05-ecorce"):  # posée sur l'écorce, en bas à droite
        pos = (w - R - 40, h - R - 40)
    elif pos is None:  # pas de place libre : une bande de papier sous le dessin, la pièce dedans
        ext = Image.new("RGB", (w, h + 2 * R + 2 * m), "white"); ext.paste(im, (0, 0)); im = ext
        pos = (w - R - m, h + R + m)
    p = piece(R)
    im.paste(p, (int(pos[0] - p.width / 2), int(pos[1] - p.height / 2)), p)
    return im


def graine_avec_barre():
    fn, ppcm, _ = GRAINE
    im = Image.open(I + fn).convert("RGB")
    d = ImageDraw.Draw(im)
    x0, y0 = 60, im.height - 60
    d.line([x0, y0, x0 + ppcm, y0], fill=INK, width=4)
    for x in (x0, x0 + ppcm):
        d.line([x, y0 - 12, x, y0 + 12], fill=INK, width=3)
    d.text((x0 + ppcm / 2, y0 - 18), "1 cm", font=f_foot, fill=INK, anchor="mb")
    return im


def pied(im, texte):
    W = im.width
    d0 = ImageDraw.Draw(im)
    lignes = wrap(d0, texte, f_foot, W - 80)
    out = Image.new("RGB", (W, im.height + 30 + 28 * len(lignes)), "white")
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    for i, ln in enumerate(lignes):
        d.text((W / 2, im.height + 18 + 28 * i), ln, font=f_foot, fill=GREY, anchor="mt")
    return out


NOTE = ("La pièce de 1 € (23 mm) est dessinée à l'échelle de chaque dessin, estimée d'après les dimensions typiques "
        "(aiguille de 1,5 à 3 cm, cône de 10 à 15 cm) ; la graine, très grossie, porte une barre d'un centimètre. "
        "Échelle à mesurer sur les photographies de l'auteur avant parution.")


def planche_I():
    ims = [avec_piece(f) for f in ("p04-05-rameau-face-superieure_bxec6Rn5Y2.jpg", "p04-05-rameau-face-inferieure_bxecdtc5Y2.jpg")]
    W = 1400
    ims = [i.resize((W, int(i.height * W / i.width))) for i in ims]
    c = Image.new("RGB", (W, sum(i.height for i in ims) + 60), "white")
    y = 0
    for i in ims:
        c.paste(i, (0, y)); y += i.height + 60
    pied(c, NOTE).save(I + "p04-05-planche-I-rameau.jpg", quality=90)


def planche_II():
    parts = [avec_piece(f) for f in ("p04-05-cones-dresses-axes-nus_bxeciCH5Y2.jpg", "p04-05-cone-bractees_N2KUp146D9.jpg",
                                      "p04-05-ecorce-vieux-sapin_Eb0AyheuuO.jpg")]
    g = graine_avec_barre()
    h = 700
    parts = [x.resize((int(x.width * h / x.height), h)) for x in parts]
    top = Image.new("RGB", (sum(x.width for x in parts) + 40 * (len(parts) - 1), h), "white")
    xx = 0
    for x in parts:
        top.paste(x, (xx, 0)); xx += x.width + 40
    g = g.resize((top.width, int(g.height * top.width / g.width)))
    c = Image.new("RGB", (top.width, h + 60 + g.height), "white"); c.paste(top, (0, 0)); c.paste(g, (0, h + 60))
    pied(c, NOTE).save(I + "p04-05-planche-II-cone-ecorce-graine.jpg", quality=90)


if __name__ == "__main__":
    planche_I()
    planche_II()
    print("OK")
