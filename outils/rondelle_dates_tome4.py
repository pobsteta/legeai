"""Tome 4, page 25 du livre : la rondelle de douglas et les dates du dossier.

Schéma, pas mesure : les dates sont posées comme sur un douglas planté en 1842 (l'année du premier douglas
de France) et scié en 2025. Cernes larges au centre, serrés au bord : le rayon suit la racine carrée de l'âge.
Toutes les dates viennent du texte du tome (pages 6-7, 20, 29, 34).
"""
import math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import figures_vectorielles as fv  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(REPO, "tomes", "04-le-douglas", "images")
SRC = os.path.join(IMG, "p25-rondelle_gOCBqncSXO.jpg")
OUT = os.path.join(IMG, "p25-rondelle-dates.jpg")
CX, CY, R = 400, 398, 348


def rayon(an):
    return R * math.sqrt((an - 1842) / (2025 - 1842))


HAUT, BAS = -70, 870
DATES = [
    (1842, "1842 : le premier\ndouglas de France,\nen Bretagne", 150, 85),
    (1872, "1872 : premières\nplantations en forêt,\nen Beaujolais", 120, 255),
    (1892, "1892 : on plante\nà Renaison le futur\nplus haut de France", 92, 425),
    (1950, "1950 : son nom\nd'aujourd'hui,\nPseudotsuga menziesii", 62, 600),
    (1978, "1978 : premiers\nvergers à graines", 35, 735),
    (2006, "2006 : la punaise\naméricaine est vue\nen France", -38, 715),
    (2011, "2011 : plus une\ngraine importée", -68, 545),
    (2013, "2013 : 60,50 m\nà Ribeauvillé", -100, 370),
    (2025, "2025 : l'arbre\ndu schéma\nest scié", -132, 110),
]


def main():
    im = np.asarray(Image.open(SRC).convert("RGB"))
    y0, y1 = -128, 928
    fig = plt.figure(figsize=(9, 9 * (y1 - y0) / 800))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(im, extent=(0, 800, 800, 0))
    ax.set_xlim(0, 800); ax.set_ylim(y1, y0); ax.axis("off")
    for an, txt, ang, lx in DATES:
        r = max(rayon(an), 4)
        a = math.radians(ang)
        px, py = CX + r * math.cos(a), CY - r * math.sin(a)
        ly = HAUT if ang > 0 else BAS
        if r > 10:
            ax.add_patch(Arc((CX, CY), 2 * r, 2 * r, theta1=-ang - 9, theta2=-ang + 9, color=fv.RED, lw=2.4, zorder=4))
        ax.plot([px], [py], "o", ms=5, color=fv.RED, mec="white", mew=0.8, zorder=5)
        ax.annotate(txt, xy=(px, py), xytext=(lx, ly), ha="center", va="center", fontsize=11.5, color=fv.INK,
                    linespacing=1.1, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=fv.RED, lw=1.0),
                    arrowprops=dict(arrowstyle="-", color=fv.RED, lw=1.0, shrinkA=0, shrinkB=0))
    fig.savefig(OUT, dpi=330, facecolor="white", pil_kwargs={"quality": 93})
    print(OUT)


if __name__ == "__main__":
    main()
