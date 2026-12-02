"""Tome 2, page 25 du livre : la rondelle de sapin et quelques dates de l'histoire de France.

Schéma, pas mesure : on suppose un sapin germé vers 1800, resté un siècle à l'ombre (cernes serrés du cœur,
jusqu'au rayon 210 px du dessin), puis libéré vers 1900 et abattu en 2025 (bord du bois, rayon 348 px).
Le rayon de chaque date est interpolé linéairement dans ces deux phases.
"""
import math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import figures_vectorielles as fv  # noqa: E402  (polices et couleurs « encre » de la collection)

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(REPO, "tomes", "02-le-sapin", "images")
SRC = os.path.join(IMG, "p25-rondelle-cernes_tCA3Hg7mZJ.jpg")
OUT = os.path.join(IMG, "p25-rondelle-dates-histoire.jpg")
CX, CY = 405, 410


def rayon(an):
    if an <= 1900:
        return (an - 1800) / 100 * 210
    return 210 + (an - 1900) / 125 * 138


# (année, texte, angle du rayon en degrés : 0 = droite, 90 = haut, abscisse de l'étiquette)
# La rondelle garde toute la largeur de la figure, qui a le format de la page (3:4 environ) : les étiquettes
# sont rangées dans deux bandes, au-dessus et au-dessous, et un filet les relie à leur cerne.
HAUT, BAS = -66, 866          # ordonnée des deux rangées d'étiquettes
DATES = [
    (1804, "vers 1800 :\nla graine germe ;\n1804, Napoléon\nempereur", 150, 80),
    (1848, "1848 :\nIIe République,\nabolition de\nl'esclavage", 122, 245),
    (1870, "1870 : l'Alsace\net la Moselle\ndeviennent\nallemandes", 95, 405),
    (1900, "vers 1900 :\nun voisin tombe,\nles cernes\ns'élargissent", 66, 565),
    (1914, "1914-1918 :\nla Grande\nGuerre", 38, 720),
    (1944, "1944 :\nla Libération", -40, 705),
    (1999, "décembre 1999 :\ntempêtes\nLothar et Martin", -72, 510),
    (2003, "été 2003 :\nla canicule", -106, 300),
    (2025, "2025 :\nl'arbre\nest abattu", -133, 100),
]


def main():
    im = np.asarray(Image.open(SRC).convert("RGB"))
    y0, y1 = -124, 924
    fig = plt.figure(figsize=(9, 9 * (y1 - y0) / 800))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(im, extent=(0, 800, 800, 0))
    ax.set_xlim(0, 800); ax.set_ylim(y1, y0); ax.axis("off")
    for an, txt, ang, lx in DATES:
        r = rayon(an)
        a = math.radians(ang)
        px, py = CX + r * math.cos(a), CY - r * math.sin(a)
        ly = HAUT if ang > 0 else BAS
        ax.add_patch(Arc((CX, CY), 2 * r, 2 * r, theta1=-ang - 9, theta2=-ang + 9, color=fv.RED, lw=2.4, zorder=4))
        ax.plot([px], [py], "o", ms=5, color=fv.RED, mec="white", mew=0.8, zorder=5)
        ax.annotate(txt, xy=(px, py), xytext=(lx, ly), ha="center", va="center", fontsize=12.5, color=fv.INK,
                    linespacing=1.1, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=fv.RED, lw=1.0),
                    arrowprops=dict(arrowstyle="-", color=fv.RED, lw=1.0, shrinkA=0, shrinkB=0))
    fig.savefig(OUT, dpi=330, facecolor="white", pil_kwargs={"quality": 93})
    print(OUT)


if __name__ == "__main__":
    main()
