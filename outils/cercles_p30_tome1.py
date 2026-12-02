"""Tome 1, page 30 du manuscrit (page 63 du livre) : les trois distances du gland, posées sur la vue aérienne.

Trois cercles couchés sur le sol (donc des ellipses, la vue étant oblique), centrés sur le pied du grand chêne :
la gravité (le bord du houppier), le mulot (une trentaine de mètres), le geai (plusieurs centaines de mètres).
Les deux premiers sont à l'échelle approximative du dessin ; le troisième ne l'est pas : il sortirait de l'image.
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import Ellipse
from PIL import Image
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import figures_vectorielles as fv  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(REPO, "tomes", "01-le-chene", "images")
SRC = os.path.join(IMG, "p30-chateau-vue-aerienne_hun20y1vqL.jpg")
OUT = os.path.join(IMG, "p30-chateau-trois-cercles.jpg")
CX, CY = 535, 985          # le pied du chêne
APLAT = 0.38               # écrasement des cercles par la perspective
PAPIER = "#F6F1E4"
# (demi-grand axe en px, numéro, texte, position de l'étiquette, point d'attache sur l'ellipse en degrés)
CERCLES = [
    (190, "1", "La gravité :\nquelques mètres", (330, 1330), 205),
    (520, "2", "Le mulot :\nune trentaine de mètres", (1010, 1380), 300),
    (1440, "3", "Le geai : plusieurs centaines de mètres,\nparfois plus d'un kilomètre", (1500, 250), 50),
]


def main():
    im = np.asarray(Image.open(SRC).convert("RGB"))
    h, w = im.shape[:2]
    fig = plt.figure(figsize=(9, 9 * h / w))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(im, extent=(0, w, h, 0)); ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off")
    halo = [pe.Stroke(linewidth=7, foreground="white", alpha=0.85), pe.Normal()]
    for a, num, txt, (lx, ly), ang in CERCLES:
        e = Ellipse((CX, CY), 2 * a, 2 * a * APLAT, fill=False, edgecolor=fv.RED, lw=3.2,
                    ls="--" if num == "3" else "-", zorder=4)
        e.set_path_effects(halo); ax.add_patch(e)
        t = np.radians(ang)
        px, py = CX + a * np.cos(t), CY - a * APLAT * np.sin(t)
        ax.annotate(txt, xy=(px, py), xytext=(lx, ly), ha="center", va="center", fontsize=12.5, color=fv.INK,
                    linespacing=1.1, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.35", fc=PAPIER, ec=fv.RED, lw=1.2),
                    arrowprops=dict(arrowstyle="-", color=fv.RED, lw=1.4, shrinkB=0))
        ax.plot([px], [py], "o", ms=6, color=fv.RED, mec="white", mew=1.2, zorder=5)
    ax.plot([CX], [CY], "o", ms=7, color=fv.RED, mec="white", mew=1.5, zorder=5)
    fig.savefig(OUT, dpi=330, pil_kwargs={"quality": 93})
    print(OUT)


if __name__ == "__main__":
    main()
