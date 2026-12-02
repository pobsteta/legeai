"""Tome 1, page 25 du manuscrit (page 53 du livre) : la rondelle de chêne et quelques dates de la République.

Schéma, pas mesure : le texte parle d'un chêne de quatre-vingts ans ; on le suppose germé vers 1945 et abattu
en 2025. Le rayon de chaque date est interpolé linéairement entre le cœur et le bord du bois (sous l'écorce).
Même principe que outils/rondelle_dates_tome2.py, mais le dessin n'est pas réduit : la figure a son format
(3:4) et remplit la page ; les étiquettes sont posées dans les blancs du dessin.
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
IMG = os.path.join(REPO, "tomes", "01-le-chene", "images")
SRC = os.path.join(IMG, "p25-rondelle-tariere_dti47DvXSL.jpg")
OUT = os.path.join(IMG, "p25-rondelle-dates-republique.jpg")
L, H = 1792, 2389            # taille du dessin
CX, CY = 893, 926            # le cœur
R_BOIS = 690                 # du cœur au bord du bois, sous l'écorce
AN0, AN1 = 1945, 2025


def rayon(an):
    return (an - AN0) / (AN1 - AN0) * R_BOIS


# (année, texte, angle du rayon en degrés : 0 = droite, 90 = haut, centre de l'étiquette en pixels du dessin)
# Le dessin garde toute sa taille (il remplit la page) : les étiquettes se logent dans ses blancs — la bande
# au-dessus de la rondelle, le coin en bas à gauche, le coin en bas à droite — et un filet les relie à leur cerne.
DATES = [
    (1946, "vers 1945 : le gland germe\n1946 : IVe République", 205, (215, 1395)),
    (1958, "1958 :\nVe République", 150, (190, 78)),
    (1962, "1962 : président élu\nau suffrage universel", 122, (560, 78)),
    (1974, "1974 : majorité\nà dix-huit ans", 97, (905, 78)),
    (1976, "1976 : la grande\nsécheresse", 78, (1215, 78)),
    (1981, "1981 : abolition de\nla peine de mort", 40, (1570, 78)),
    (2000, "2000 :\nle quinquennat", -14, (1650, 1470)),
    (2003, "été 2003 :\nla canicule", -38, (1630, 1625)),
    (2025, "2025 : l'arbre\nest abattu", -52, (1560, 1780)),
]


def main(essai=False):
    im = np.asarray(Image.open(SRC).convert("RGB"))
    fig = plt.figure(figsize=(9, 9 * H / L))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(im, extent=(0, L, H, 0))
    ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
    papier = tuple(c / 255 for c in im[12:60, 12:60].reshape(-1, 3).mean(0))
    if essai:
        ax.add_patch(plt.Circle((CX, CY), R_BOIS, fill=False, color="red"))
    for an, txt, ang, (lx, ly) in DATES:
        r = rayon(an)
        a = math.radians(ang)
        px, py = CX + r * math.cos(a), CY - r * math.sin(a)
        ax.add_patch(Arc((CX, CY), 2 * r, 2 * r, theta1=-ang - 9, theta2=-ang + 9, color=fv.RED, lw=2.4, zorder=4))
        ax.plot([px], [py], "o", ms=5, color=fv.RED, mec="white", mew=0.8, zorder=5)
        ax.annotate(txt, xy=(px, py), xytext=(lx, ly), ha="center", va="center", fontsize=12.5, color=fv.INK,
                    linespacing=1.1, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.3", fc=papier, ec=fv.RED, lw=1.0),
                    arrowprops=dict(arrowstyle="-", color=fv.RED, lw=1.0, shrinkA=0, shrinkB=0))
    fig.savefig("/tmp/essai-rondelle.png" if essai else OUT, dpi=80 if essai else 330, **({} if essai else {"pil_kwargs": {"quality": 93}}))
    print(OUT)


if __name__ == "__main__":
    main("--essai" in sys.argv)
