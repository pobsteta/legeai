"""Tome 4, page 25 du livre : la rondelle de douglas et les dates du dossier.

La rondelle est DESSINÉE ICI, cerne par cerne, pour que le compte soit exact : cinquante cernes, un douglas de
plantation planté en 1975 et coupé en 2025 (l'âge ordinaire d'une coupe, page 33). Le cerne n° k est celui de
l'année 1975 + k ; un cerne sur dix est tracé plus fort, et son année est écrite sur le rayon de comptage.
Chaque date est posée sur le cerne de son année. Largeurs des cernes : schéma (larges au centre, serrés au bord).
Toutes les dates viennent du texte du tome (pages 11, 20, 29, 30, 34, 47, 51).
"""
import math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
import figures_vectorielles as fv  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "tomes", "04-le-douglas", "images", "p25-rondelle-dates.jpg")
PLANT, COUPE = 1975, 2025
N = COUPE - PLANT            # 50 cernes
RB = 300                     # rayon du bois
AUBIER = 9                   # cernes clairs sous l'écorce (schéma)
TH = np.linspace(0, 2 * math.pi, 721)
rng = np.random.default_rng(4)
ONDE = 1 + 0.018 * np.sin(3 * TH + 0.7) + 0.011 * np.sin(5 * TH + 2.1) + 0.006 * np.sin(9 * TH + 4.0)


def r_limite(k):
    """Rayon moyen de la limite extérieure du cerne k (0 = la moelle)."""
    return RB * (k / N) ** 0.62


def contour(k):
    r = r_limite(k) * ONDE
    return r * np.cos(TH), r * np.sin(TH)


def r_cerne(an, ang):
    k = an - PLANT
    i = int(round(math.degrees(ang) % 360 * 2))
    return (r_limite(k - 1) + r_limite(k)) / 2 * ONDE[i]


# (année, texte, angle du rayon en degrés, abscisse de l'étiquette) — rangée du haut, puis du bas
DATES = [
    (1976, "1975 : l'arbre du schéma\nest planté ; 1976,\nson premier cerne", 150, -330),
    (1978, "1978 : premiers\nvergers à graines", 122, -150),
    (1992, "1992 : 304 000 hectares\nde douglas en France", 95, 40),
    (1999, "1999 : la punaise\naméricaine est vue\nen Europe", 66, 215),
    (2006, "2006 : elle est vue\nen France", 40, 345),
    (2011, "2011 : plus une\ngraine importée", -38, 335),
    (2013, "2013 : 60,50 m\nà Ribeauvillé", -62, 185),
    (2015, "2015 : la cécidomyie\nest vue en France", -88, 20),
    (2021, "2021 : nouveaux\nvergers à graines", -114, -155),
    (2025, "2025 : cinquantième\ncerne, l'arbre\nest coupé", -140, -320),
]


def main():
    fig = plt.figure(figsize=(9, 11.7))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect(1); ax.axis("off")
    ax.set_xlim(-410, 410); ax.set_ylim(-533, 533)
    # écorce : contour rugueux
    rug = 1 + 0.012 * np.sin(23 * TH) + 0.02 * rng.standard_normal(TH.size).cumsum() / 30
    rug[-1] = rug[0]
    re = (RB + 26) * ONDE * rug
    ax.fill(re * np.cos(TH), re * np.sin(TH), color="#6E4630", zorder=1)
    for _ in range(260):                                   # hachures de l'écorce
        t = rng.uniform(0, 2 * math.pi); i = int(t / (2 * math.pi) * 720)
        r0 = (RB + rng.uniform(3, 14)) * ONDE[i]; r1 = r0 + rng.uniform(5, 11)
        ax.plot([r0 * math.cos(t), r1 * math.cos(t + 0.01)], [r0 * math.sin(t), r1 * math.sin(t + 0.01)], color="#3E2518", lw=0.8, zorder=2)
    # aubier clair, cœur rose saumon
    x, y = contour(N); ax.fill(x, y, color="#F2DFB4", zorder=3)
    x, y = contour(N - AUBIER); ax.fill(x, y, color="#E9A98B", zorder=4)
    x, y = contour(N - AUBIER); ax.plot(x, y, color="#C98566", lw=0.6, zorder=5)
    # les cinquante cernes : la limite sombre de chaque année
    for k in range(1, N + 1):
        x, y = contour(k)
        fort = k % 10 == 0
        ax.plot(x, y, color="#5A2E1E" if fort else "#9A5B43", lw=1.9 if fort else 0.75, zorder=6)
    ax.plot([0], [0], "o", ms=3.5, color="#5A2E1E", zorder=7)
    # rayon de comptage, vers la droite : l'année des cernes forts
    for k in range(10, N + 1, 10):
        r = r_limite(k) * ONDE[0]
        ax.text(r - 3, 0, str(PLANT + k), ha="right", va="center", fontsize=8.5, color="#3E2518", zorder=8,
                bbox=dict(boxstyle="round,pad=0.12", fc="#F7EBDD", ec="none", alpha=0.9))
    # les dates
    for an, txt, ang, lx in DATES:
        a = math.radians(ang); r = r_cerne(an, a)
        px, py = r * math.cos(a), r * math.sin(a)
        ly = 455 if ang > 0 else -455
        t = np.linspace(a - 0.11, a + 0.11, 30)
        idx = (np.degrees(t) % 360 * 2).round().astype(int) % 721
        rr = (r_limite(an - PLANT - 1) + r_limite(an - PLANT)) / 2 * ONDE[idx]
        ax.plot(rr * np.cos(t), rr * np.sin(t), color=fv.RED, lw=2.6, zorder=9, solid_capstyle="round")
        ax.plot([px], [py], "o", ms=5, color=fv.RED, mec="white", mew=0.8, zorder=10)
        ax.annotate(txt, xy=(px, py), xytext=(lx, ly), ha="center", va="center", fontsize=11, color=fv.INK,
                    linespacing=1.1, zorder=11,
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=fv.RED, lw=1.0),
                    arrowprops=dict(arrowstyle="-", color=fv.RED, lw=1.0, shrinkA=0, shrinkB=0))
    fig.savefig(OUT, dpi=300, facecolor="white", pil_kwargs={"quality": 93})
    print(OUT)


if __name__ == "__main__":
    main()
