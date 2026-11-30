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
OUT = os.path.join(IMG, "p25-rondelle-dates-histoire.png")
CX, CY = 405, 410


def rayon(an):
    if an <= 1900:
        return (an - 1800) / 100 * 210
    return 210 + (an - 1900) / 125 * 138


# (année, texte, angle en degrés : 0 = droite, 90 = haut)
DATES = [
    (1804, "vers 1800 :\nla graine germe ;\n1804, Napoléon\nempereur", 125),
    (1848, "1848 :\nIIe République,\nabolition de\nl'esclavage", 160),
    (1870, "1870 : l'Alsace\net la Moselle\ndeviennent\nallemandes", 195),
    (1900, "vers 1900 :\nun voisin tombe,\nles cernes\ns'élargissent", 232),
    (1914, "1914-1918 :\nla Grande\nGuerre", 55),
    (1944, "1944 :\nla Libération", 27),
    (1999, "décembre 1999 :\ntempêtes\nLothar et Martin", -2),
    (2003, "été 2003 :\nla canicule", -33),
    (2025, "2025 :\nl'arbre\nest abattu", -84),
]


def main():
    im = np.asarray(Image.open(SRC).convert("RGB"))
    fig, ax = plt.subplots(figsize=(9, 8.6))
    ax.imshow(im, extent=(0, 800, 800, 0))
    ax.set_xlim(-250, 1060); ax.set_ylim(900, -60); ax.set_aspect(1); ax.axis("off")
    for an, txt, ang in DATES:
        r = rayon(an)
        a = math.radians(ang)
        px, py = CX + r * math.cos(a), CY - r * math.sin(a)
        ax.add_patch(Arc((CX, CY), 2 * r, 2 * r, theta1=-ang - 9, theta2=-ang + 9, color=fv.RED, lw=2.2, zorder=4))
        ax.plot([px], [py], "o", ms=4.5, color=fv.RED, zorder=5)
        droite = math.cos(a) >= 0
        lx = 830 if droite else -20
        ly = CY - 400 * math.sin(a)
        ax.plot([px, lx], [py, ly], color=fv.INK, lw=0.7, zorder=3)
        ax.text(lx + (12 if droite else -12), ly, txt, ha="left" if droite else "right", va="center",
                fontsize=15, color=fv.INK, linespacing=1.05)
    ax.text(400, 875, "Schéma : un sapin supposé germé vers 1800 et abattu en 2025 ;\nles dates sont placées à l'échelle du dessin, pas mesurées.",
            ha="center", fontsize=11, color=fv.GREY, style="italic")
    fig.savefig(OUT, dpi=170, bbox_inches="tight", facecolor="white")
    print(OUT)


if __name__ == "__main__":
    main()
