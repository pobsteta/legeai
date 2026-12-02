"""Tome 1, page 25 du manuscrit (page 53 du livre) : la rondelle de chêne et quelques dates de la République.

Schéma, pas mesure : le texte parle d'un chêne de quatre-vingts ans ; on le suppose germé vers 1945 et abattu
en 2025. Le rayon de chaque date est interpolé linéairement entre le cœur et le bord du bois (sous l'écorce).
Même principe que outils/rondelle_dates_tome2.py.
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
OUT = os.path.join(IMG, "p25-rondelle-dates-republique.png")
L, H = 1792, 2389            # taille du dessin
CX, CY = 893, 926            # le cœur
R_BOIS = 690                 # du cœur au bord du bois, sous l'écorce
AN0, AN1 = 1945, 2025


def rayon(an):
    return (an - AN0) / (AN1 - AN0) * R_BOIS


# (année, texte, angle en degrés : 0 = droite, 90 = haut)
DATES = [
    (1946, "vers 1945 :\nle gland germe ;\n1946 :\nIVe République", 128),
    (1958, "1958 :\nVe République", 160),
    (1962, "1962 : le président\nsera élu au\nsuffrage universel", 192),
    (1974, "1974 :\nla majorité\nà dix-huit ans", 226),
    (1976, "1976 :\nla grande\nsécheresse", 36),
    (1981, "1981 : abolition\nde la peine\nde mort", 12),
    (2000, "2000 :\nle quinquennat", -12),
    (2003, "été 2003 :\nla canicule", -34),
    (2025, "2025 :\nl'arbre\nest abattu", -58),
]


def main(essai=False):
    im = np.asarray(Image.open(SRC).convert("RGB"))
    M = 600                                    # marge de chaque côté pour les étiquettes
    fig, ax = plt.subplots(figsize=(9, 9 * (H + 150) / (L + 2 * M)))
    fig.subplots_adjust(0, 0, 1, 1)
    papier = tuple(c / 255 for c in im[12:60, 12:60].reshape(-1, 3).mean(0))   # le papier du dessin, prolongé sous les étiquettes
    fig.patch.set_facecolor(papier)
    ax.imshow(im, extent=(0, L, H, 0))
    ax.set_xlim(-M, L + M); ax.set_ylim(H + 150, 0); ax.set_aspect(1); ax.axis("off")
    if essai:
        ax.add_patch(plt.Circle((CX, CY), R_BOIS, fill=False, color="red"))
    for an, txt, ang in DATES:
        r = rayon(an)
        a = math.radians(ang)
        px, py = CX + r * math.cos(a), CY - r * math.sin(a)
        ax.add_patch(Arc((CX, CY), 2 * r, 2 * r, theta1=-ang - 9, theta2=-ang + 9, color=fv.RED, lw=2.2, zorder=4))
        ax.plot([px], [py], "o", ms=4.5, color=fv.RED, zorder=5)
        droite = math.cos(a) >= 0
        lx = L + 10 if droite else -10
        ly = CY - 900 * math.sin(a)
        ax.plot([px, lx], [py, ly], color=fv.INK, lw=0.7, zorder=3)
        ax.text(lx + (22 if droite else -22), ly, txt, ha="left" if droite else "right", va="center",
                fontsize=13.5, color=fv.INK, linespacing=1.05)
    ax.text(L / 2, H + 60, "Schéma : un chêne supposé germé vers 1945 et abattu en 2025 ;\nles dates sont placées à l'échelle du dessin, pas mesurées.",
            ha="center", va="center", fontsize=11, color=fv.GREY, style="italic")
    fig.savefig("/tmp/essai-rondelle.png" if essai else OUT, dpi=80 if essai else 330, facecolor=fig.get_facecolor())
    print(OUT)


if __name__ == "__main__":
    main("--essai" in sys.argv)
