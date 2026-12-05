"""Tome 4, page 25 du livre : la rondelle de douglas et les dates du dossier.

La rondelle est CALCULÉE ICI, cerne par cerne (aspect d'une vraie tranche : aubier crème, cœur brun-rouge,
écorce crevassée), pour que le compte soit exact : cinquante cernes, un douglas de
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
_b = np.cumsum(rng.standard_normal(TH.size)); _b -= np.linspace(_b[0], _b[-1], TH.size)   # bruit fermé sur le tour
_b = np.convolve(np.r_[_b[-40:], _b, _b[:40]], np.ones(41) / 41, "same")[40:-40]
_b = np.convolve(np.r_[_b[-60:], _b, _b[:60]], np.hanning(121) / np.hanning(121).sum(), "same")[60:-60]
ONDE = 1 + 0.018 * np.sin(3 * TH + 0.7) + 0.011 * np.sin(5 * TH + 2.1) + 0.006 * np.sin(9 * TH + 4.0) + 0.010 * _b / np.abs(_b).max()
ONDE[-1] = ONDE[0]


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


def _bruit2(h, w, pas, graine):
    """Bruit doux (valeurs aléatoires agrandies), entre 0 et 1."""
    from PIL import Image
    g = np.random.default_rng(graine).random((max(2, h // pas + 2), max(2, w // pas + 2))).astype("float32")
    return np.asarray(Image.fromarray(g, "F").resize((w, h), Image.BICUBIC))


def fond_realiste(L=2460, H=3198):
    """La rondelle comme une vraie tranche de douglas : aubier crème, cœur brun-rouge, chaque cerne clair puis
    sombre (bois de printemps, bois d'été), écorce épaisse et crevassée. Le dessin est calculé point par point
    à partir des mêmes limites de cernes que les dates : le compte reste exact."""
    xs = np.linspace(-410, 410, L); ys = np.linspace(533, -533, H)
    X, Y = np.meshgrid(xs, ys)
    th = np.arctan2(Y, X) % (2 * math.pi)
    onde = np.interp(th, TH, ONDE)
    rho = np.hypot(X, Y) / onde                       # rayon ramené au cercle
    k = N * np.clip(rho / RB, 0, None) ** (1 / 0.62)  # numéro de cerne, continu
    frac = k % 1.0
    # bois : clair au printemps, de plus en plus sombre, limite nette en fin d'année
    ete = np.clip((frac - 0.45) / 0.55, 0, 1) ** 1.8
    coeur_c, coeur_s = np.array([214, 128, 86.0]), np.array([150, 64, 38.0])
    aub_c, aub_s = np.array([238, 222, 186.0]), np.array([196, 168, 122.0])
    part_aub = np.clip((k - (N - AUBIER) + 0.6) / 1.2, 0, 1)[..., None]      # passage cœur → aubier sur un cerne
    clair = coeur_c * (1 - part_aub) + aub_c * part_aub
    sombre = coeur_s * (1 - part_aub) + aub_s * part_aub
    img = clair * (1 - ete[..., None]) + sombre * ete[..., None]
    # liseré orangé à la limite du cœur, comme sur une tranche fraîche
    halo = np.exp(-((k - (N - AUBIER)) / 0.9) ** 2)[..., None]
    img = img * (1 - 0.35 * halo) + np.array([226, 150, 84.0]) * 0.35 * halo
    # fil du bois : fines stries rayonnantes, taches douces, grain
    stries = np.interp(th, np.linspace(0, 2 * math.pi, 2400), np.random.default_rng(8).normal(0, 1, 2400))
    stries2 = np.interp(th, np.linspace(0, 2 * math.pi, 400), np.random.default_rng(9).normal(0, 1, 400))
    lum = stries * 4.5 + stries2 * 4.0 + (_bruit2(H, L, 160, 3) - 0.5) * 26 + (_bruit2(H, L, 28, 4) - 0.5) * 10
    lum += np.random.default_rng(5).normal(0, 3.0, (H, L))
    img = img + lum[..., None] * np.array([1.0, 0.92, 0.8])
    # quelques fentes de séchage, fines, parties de la moelle
    for a0, lg in ((4.4, 120),):
        d = np.abs(np.angle(np.exp(1j * (th - a0)))) * rho
        fente = np.exp(-(d / (0.5 + rho / 260)) ** 2) * (rho < lg) * (rho > 3)
        img = img * (1 - 0.22 * fente[..., None])
    # écorce : liseré sombre du cambium, puis liège brun-rouge crevassé, bord extérieur rugueux
    bord = np.interp(th, TH, 1 + 0.012 * np.sin(13 * TH + 1.0) + 0.010 * np.sin(31 * TH + 0.3) + 0.008 * np.sin(57 * TH + 2.0)) + (_bruit2(H, L, 60, 12) - 0.5) * 0.012
    r_ext = (RB + 27) * bord
    dans_ecorce = (rho >= RB) & (rho < r_ext)
    t = np.clip((rho - RB) / (r_ext - RB), 0, 1)
    crev = np.interp(th, np.linspace(0, 2 * math.pi, 900), np.random.default_rng(21).random(900))
    plaques = _bruit2(H, L, 9, 22)
    ec = np.array([150, 78, 48.0]) * (0.62 + 0.5 * plaques[..., None]) * (0.75 + 0.35 * t[..., None])
    crev = np.clip((crev - 0.78) / 0.1, 0, 1) * np.clip((t - 0.2) / 0.3, 0, 1)
    ec = ec * (1 - 0.5 * crev[..., None])
    ec = ec * (1 - 0.6 * np.exp(-(t / 0.10) ** 2)[..., None])            # cambium sombre contre le bois
    img = np.where(dans_ecorce[..., None], ec, img)
    # dehors : papier blanc, avec une ombre légère sous la rondelle
    dehors = rho >= r_ext
    ombre = np.exp(-np.clip(np.hypot(X - 6, Y + 9) / np.interp(th, TH, ONDE) - (RB + 30), 0, None) / 9.0)
    blanc = 255 - 46 * ombre[..., None] * np.ones(3)
    img = np.where(dehors[..., None], blanc, img)
    return np.clip(img, 0, 255).astype("uint8")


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
    ax.imshow(fond_realiste(), extent=(-410, 410, -533, 533), zorder=1, interpolation="lanczos")
    # un cerne sur dix : un trait fin par-dessus le bois, pour compter
    for k in range(10, N + 1, 10):
        x, y = contour(k)
        ax.plot(x, y, color="#3B1D12", lw=1.0, alpha=0.7, zorder=6)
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
