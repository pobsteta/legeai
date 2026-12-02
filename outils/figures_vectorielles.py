# -*- coding: utf-8 -*-
"""Figures de données du tome 1 dessinées en vectoriel (matplotlib), au gabarit de la collection :
cartes schématiques, échelle des vies, chromosomes, graphique de l'inventaire. Ces figures ne sont pas
générées par Magnific : une carte ou un graphique doivent être exacts, pas plausibles.

Sorties (PNG 2 000 px de large + PDF vectoriel) dans tomes/01-le-chene/images/ :
    p06-07-carte-deux-chenes      — présence du pédonculé et du sessile par département (schéma indicatif)
    p36-echelle-des-vies          — longévité et première fructification des 25 espèces de la collection
    p46-europe-refuges            — refuges glaciaires et remontée post-glaciaire du chêne
    p47-france-trois-chenes       — aires indicatives des trois chênes et essais de migration assistée
    p50-carte-toponymes           — quelques noms de lieux du chêne (cassanos, robur, garric)
    p51-chromosomes               — les douze chromosomes du chêne pédonculé, schéma
    p52-graphique-ign             — mortalité et dépérissement d'après l'IGN
    p53-carte-petits-bois         — densité de bois feuillus par département, comptée dans la BD TOPO (IGN) via le MCP Géoplateforme

Données géographiques (non versionnées, ~10 Mo) : GEO_DIR (défaut /tmp/geo) doit contenir
ne_50m_admin_0_countries.geojson (Natural Earth) et departements.geojson, regions.geojson (france-geojson,
conversion des contours IGN Admin Express, licence ouverte : le fond de carte est donc un fond IGN).
Données IGN relevées par le MCP Géoplateforme, versionnées dans tomes/01-le-chene/donnees/ :
    ign-geocodage.json                       — positions des lieux des pages 47 et 50 (géocodeur IGN)
    bdtopo-petits-bois-departements.json     — comptes BD TOPO par département (outils/ign_bdtopo_consolide.py)
Les aires de présence par espèce (pages 6-7 et 47) restent une transcription indicative des cartes IGN/MFR :
le catalogue WFS de la Géoplateforme n'expose ni la BD Forêt ni les données d'essences de l'inventaire ;
les figures le disent en pied.
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon as MplPolygon, FancyArrowPatch, Circle
from matplotlib.collections import PatchCollection
from shapely.geometry import shape, Polygon, MultiPolygon, box

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(REPO, "tomes", "01-le-chene", "images")
DON = os.path.join(REPO, "tomes", "01-le-chene", "donnees")
GEO = os.environ.get("GEO_DIR", "/tmp/geo")
os.makedirs(OUT, exist_ok=True)
LIEU = (6.353896, 49.083583)  # château de Pange (Moselle), géocodeur IGN, objet « château », 9 novembre 2026
FOND = "Fond de carte : IGN Admin Express (via france-geojson)."


def donnees(name):
    with open(os.path.join(DON, name), encoding="utf-8") as fh:
        return json.load(fh)

# ---- polices et couleurs de la collection
FD = "/usr/share/fonts/truetype/crosextra/"
for f in ("Carlito-Regular.ttf", "Carlito-Bold.ttf", "Carlito-Italic.ttf", "Caladea-Regular.ttf", "Caladea-Italic.ttf"):
    if os.path.exists(FD + f):
        font_manager.fontManager.addfont(FD + f)
plt.rcParams["font.family"] = "Carlito"
GREEN, GREEN_L, OCHRE, OCHRE_L = "#2E5339", "#B9CDB4", "#8F6418", "#E6D3A8"
GREY, GREY_L, DARK, RED, BLUE, ICE = "#6A6A66", "#D9DBD4", "#222222", "#A3392B", "#3C6E9C", "#EAF2F7"
NOTE = dict(fontsize=8, color=GREY, style="italic")


# ---- style ancien (décidé par l'auteur le 29 novembre 2026) : les cartes à la manière de Cassini,
# les graphiques comme dessinés sur une peau de chèvre, les tableaux comme écrits à la plume sur un vieux registre.
# Les données ne changent pas : seul l'habillage change (encre sépia, papier, cadre, polices anciennes).
POL = os.path.join(REPO, "collection", "polices")
for f in ("IMFeENrm28P.ttf", "IMFeENit28P.ttf", "IMFeENsc28P.ttf", "PetitFormalScript-Regular.ttf"):
    if os.path.exists(os.path.join(POL, f)):
        font_manager.fontManager.addfont(os.path.join(POL, f))
ANCIEN = "IM FELL English"
PLUME = "Petit Formal Script"
plt.rcParams["font.family"] = [ANCIEN, "Caladea", "DejaVu Serif"]
INK = "#2b2418"
GREEN, GREEN_L, OCHRE, OCHRE_L = "#3f5a33", "#b7c49d", "#8a5a1c", "#e2cd94"
GREY, GREY_L, DARK, RED, BLUE, ICE = "#6e5f49", "#cdbd98", INK, "#9b2d1f", "#4e6378", "#dde3dc"
PAPER, PAPER_D = "#efe3c6", "#e6d7b2"
NOTE = dict(fontsize=8, color=GREY, style="italic")
plt.rcParams["text.color"] = INK
plt.rcParams["axes.edgecolor"] = INK
plt.rcParams["xtick.color"] = INK
plt.rcParams["ytick.color"] = INK
plt.rcParams["hatch.color"] = GREY

DPI = 150  # résolution des PNG ; le tome 2 la monte à 330 pour l'impression (300 ppp)
GENRES = {}  # nom de figure -> 'carte' | 'graphique' | 'tableau'


def _bruit(h, w, echelle, graine):
    import numpy as np
    from PIL import Image, ImageFilter
    rng = np.random.default_rng(graine)
    petit = rng.random((max(2, h // echelle), max(2, w // echelle)))
    im = Image.fromarray((petit * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(echelle / 3))
    return np.asarray(im).astype(float) / 255.0


def _texture(genre, w, h, graine=7, S=1.0):
    """Papier de Cassini, peau de chèvre ou registre : une texture tirée au sort mais reproductible."""
    import numpy as np
    from PIL import Image
    base = {"carte": (239, 227, 198), "graphique": (233, 212, 166), "tableau": (242, 233, 210)}[genre]
    taches = _bruit(h, w, int(round(60 * S)), graine)
    grain = np.random.default_rng(graine + 1).normal(0, 1, (h, w))
    if S > 1:  # grain à la même taille apparente qu'à 150 ppp
        from PIL import Image as _I
        g0 = np.random.default_rng(graine + 1).normal(0, 1, (max(2, int(h / S)), max(2, int(w / S))))
        grain = np.asarray(_I.fromarray(g0.astype("float32"), "F").resize((w, h), _I.BILINEAR))
    fort = {"carte": 10, "graphique": 26, "tableau": 8}[genre]
    lum = (taches - 0.5) * fort + grain * 3.0
    if genre == "graphique":  # la peau fonce vers les bords
        yy, xx = np.mgrid[0:h, 0:w]
        d = np.maximum(np.abs(xx / w - 0.5), np.abs(yy / h - 0.5)) * 2
        lum -= np.clip(d - 0.55, 0, 1) ** 1.6 * 70
    arr = np.clip(np.array(base, float)[None, None, :] + lum[..., None] * np.array([1.0, 0.95, 0.8]), 0, 255)
    return Image.fromarray(arr.astype("uint8"), "RGB")


def _habiller(png, genre):
    """Pose la figure (fond transparent) sur son papier et dessine le cadre du genre."""
    import numpy as np
    from PIL import Image, ImageDraw
    fig_im = Image.open(png).convert("RGBA")
    S = DPI / 150.0
    p = lambda v: int(round(v * S))
    m = p({"carte": 70, "graphique": 80, "tableau": 70}[genre])
    W, H = fig_im.width + 2 * m, fig_im.height + 2 * m
    fond = _texture(genre, W, H, graine=W * 7 + H, S=S).convert("RGBA")
    d = ImageDraw.Draw(fond)
    ink = (43, 36, 24, 255)
    if genre == "carte":  # double filet et bordure graduée, comme les feuilles de Cassini
        o, i2 = p(18), p(34)
        d.rectangle([o, o, W - o, H - o], outline=ink, width=p(5))
        d.rectangle([i2, i2, W - i2, H - i2], outline=ink, width=p(2))
        pas, k = p(46), 0
        for x in range(i2, W - i2, pas):
            if k % 2 == 0:
                d.rectangle([x, o + p(3), min(x + pas, W - i2), i2 - p(3)], fill=ink)
                d.rectangle([x, H - i2 + p(3), min(x + pas, W - i2), H - o - p(3)], fill=ink)
            k += 1
        k = 0
        for y in range(i2, H - i2, pas):
            if k % 2 == 0:
                d.rectangle([o + p(3), y, i2 - p(3), min(y + pas, H - i2)], fill=ink)
                d.rectangle([W - i2 + p(3), y, W - o - p(3), min(y + pas, H - i2)], fill=ink)
            k += 1
    elif genre == "tableau":  # registre : lignes réglées, marge rouge, double filet à la plume
        for y in list(range(p(40), m - p(8), p(22))) + list(range(H - m + p(14), H - p(36), p(22))):  # réglure dans les marges haute et basse
            d.line([(p(40), y), (W - p(40), y)], fill=(120, 140, 160, 60), width=p(2))
        for x in (m - p(22), m - p(14)):
            d.line([(x, p(30)), (x, H - p(30))], fill=(160, 50, 40, 150), width=p(2))
        d.rectangle([p(22), p(22), W - p(22), H - p(22)], outline=ink, width=p(3))
        d.rectangle([p(30), p(30), W - p(30), H - p(30)], outline=ink, width=max(1, p(1)))
    fond.alpha_composite(fig_im, (m, m))
    out = fond.convert("RGB")
    if genre == "graphique":  # bord irrégulier d'une peau, sur page blanche
        h, w = out.height, out.width
        yy, xx = np.mgrid[0:h, 0:w]
        r = _bruit(h, w, p(90), 3) * 26 * S + _bruit(h, w, p(18), 4) * 8 * S
        dist = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(float)
        masque = (dist > p(10) + r).astype("uint8") * 255
        blanc = Image.new("RGB", out.size, "white")
        out = Image.composite(out, blanc, Image.fromarray(masque, "L"))
    out.save(png, optimize=True)


def save(fig, name, genre=None):
    genre = genre or GENRES.get(name, "carte")
    for ext in ("png", "pdf"):
        path = os.path.join(OUT, name + "." + ext)
        if ext == "png":
            fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True)
            _habiller(path, genre)
        else:
            fig.savefig(path, bbox_inches="tight", facecolor=PAPER)
    plt.close(fig)
    print("OK", name, "(%s)" % genre)


_TERRES = {}


def _terres():
    if not _TERRES:
        from shapely.ops import unary_union
        pays = geoms(os.path.join(GEO, "ne_50m_admin_0_countries.geojson"))
        win = box(-25, 30, 45, 72)
        parts = []
        for g in pays.values():
            try:
                c = g.buffer(0).intersection(win)
            except Exception:
                continue
            if not c.is_empty:
                parts.append(c)
        _TERRES["europe"] = unary_union(parts)
    return _TERRES["europe"]


def lignes_d_eau(ax, xlim, ylim, n=4, pas=0.09, couleur=BLUE):
    """Les lignes d'eau parallèles aux côtes, comme sur les cartes gravées du XVIIIe siècle."""
    terre = _terres().intersection(box(xlim[0] - 1, ylim[0] - 1, xlim[1] + 1, ylim[1] + 1))
    for k in range(1, n + 1):
        anneau = terre.buffer(pas * k, resolution=4).boundary.difference(terre.buffer(pas * (k - 0.5)))
        lignes = getattr(anneau, "geoms", [anneau])
        for li in lignes:
            if li.is_empty or li.length < 0.05:
                continue
            xs, ys = li.xy
            ax.plot(xs, ys, color=couleur, lw=0.55 - 0.08 * k, alpha=0.75 - 0.12 * k, zorder=0.5)


def rose_des_vents(ax, x, y, r=0.42):
    from matplotlib.patches import Polygon as P
    ax.add_patch(Circle((x, y), r, facecolor="none", edgecolor=INK, lw=0.7, zorder=5))
    ax.add_patch(Circle((x, y), r * 0.82, facecolor="none", edgecolor=INK, lw=0.35, zorder=5))
    for ang, lon_ in ((90, 1.45), (270, 1.0), (0, 1.0), (180, 1.0)):
        a = math.radians(ang)
        tip = (x + math.cos(a) * r * lon_, y + math.sin(a) * r * lon_ / math.cos(math.radians(46.5)) * math.cos(math.radians(46.5)))
        b1 = (x + math.cos(a + 1.57) * r * 0.16, y + math.sin(a + 1.57) * r * 0.16)
        b2 = (x + math.cos(a - 1.57) * r * 0.16, y + math.sin(a - 1.57) * r * 0.16)
        ax.add_patch(P([b1, tip, (x, y)], closed=True, facecolor=INK, edgecolor=INK, lw=0.4, zorder=6))
        ax.add_patch(P([b2, tip, (x, y)], closed=True, facecolor=PAPER, edgecolor=INK, lw=0.4, zorder=6))
    ax.text(x, y + r * 1.75, "N", ha="center", va="center", fontsize=10, color=INK, zorder=6)


def geoms(path, keyname=None):
    with open(path, encoding="utf-8") as fh:
        gj = json.load(fh)
    out = {}
    for ft in gj["features"]:
        key = ft["properties"].get(keyname) if keyname else ft["properties"].get("ADMIN", ft["properties"].get("nom"))
        out[key] = shape(ft["geometry"])
    return out


def draw_geom(ax, geom, **kw):
    polys = geom.geoms if isinstance(geom, MultiPolygon) else [geom]
    for p in polys:
        ax.add_patch(MplPolygon(list(p.exterior.coords), closed=True, **kw))
        for ring in p.interiors:
            ax.add_patch(MplPolygon(list(ring.coords), closed=True, facecolor="white", edgecolor="none"))


def france_axes(ax, rose=True, ouest=-5.4):
    """Cadre de la France. « ouest » repousse le bord gauche dans l'Atlantique : la carte s'élargit jusqu'à la
    largeur de la page sans grandir en hauteur, et la marge de mer reçoit titre et légende."""
    ax.set_xlim(ouest, 9.8); ax.set_ylim(41.2, 51.4)
    ax.set_aspect(1 / math.cos(math.radians(46.5)))
    ax.axis("off")
    lignes_d_eau(ax, (ouest, 9.8), (41.2, 51.4))
    if rose:
        rose_des_vents(ax, 9.05, 50.3)


# ---- présence par département (schéma indicatif, à vérifier sur les cartes IGN / fiches MFR)
MEDITERRANEE = {"06", "83", "13", "84", "30", "34", "11", "66", "2A", "2B"}
PEDONCULE_ABSENT = MEDITERRANEE | {"04", "05"}
SESSILE_ABSENT = MEDITERRANEE | {"04", "05", "29", "40", "64", "65"}
PUBESCENT_PRESENT = MEDITERRANEE | {"04", "05", "26", "07", "48", "12", "81", "82", "31", "32", "09", "65", "64", "47",
                                    "46", "24", "19", "15", "43", "42", "69", "01", "38", "73", "74", "39", "25", "21",
                                    "71", "58", "89", "10", "52", "70", "90", "68", "67", "54", "55", "57", "16", "17",
                                    "86", "36", "18", "03", "63", "87", "33", "40"}


def fig_carte_deux_chenes():
    deps = geoms(os.path.join(GEO, "departements.geojson"), "code")
    # cadre serré sur la France : elle occupe toute la largeur de la carte ; titre et légende sont dans la carte
    X, Y = (-5.22, 9.64), (41.25, 51.2)
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    ax.set_xlim(*X); ax.set_ylim(*Y)
    ax.set_aspect(1 / math.cos(math.radians(46.5)))
    ax.axis("off")
    lignes_d_eau(ax, X, Y)
    rose_des_vents(ax, 8.95, 50.35)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        ped = code not in PEDONCULE_ABSENT
        ses = code not in SESSILE_ABSENT
        if ped and ses:
            draw_geom(ax, g, facecolor=GREEN, edgecolor=PAPER, linewidth=0.4, alpha=0.6)
        elif ped:
            draw_geom(ax, g, facecolor=GREEN_L, edgecolor=PAPER, linewidth=0.4)
        elif ses:
            draw_geom(ax, g, facecolor=GREEN, edgecolor=PAPER, linewidth=0.4, alpha=0.5)
        else:
            draw_geom(ax, g, facecolor=PAPER_D, edgecolor=PAPER, linewidth=0.4)
    ax.plot([LIEU[0]], [LIEU[1]], marker="o", ms=7, color=RED, mec=PAPER, mew=1.2)
    ax.text(LIEU[0], LIEU[1] - 0.3, "Pange (Moselle), notre chêne", fontsize=8.5, color=RED, ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.2", facecolor=PAPER, edgecolor="none", alpha=0.9))
    # titre sur deux lignes, en haut à gauche, sur la Manche
    ax.text(-5.1, 51.05, "Schéma indicatif par département,\nd'après les cartes de l'inventaire forestier.",
            ha="left", va="top", linespacing=1.35, **dict(NOTE, fontsize=9.5))
    # légende en bas à gauche, sur le golfe de Gascogne
    ax.add_patch(plt.Rectangle((-5.1, 42.55), 0.45, 0.32, facecolor=GREEN_L)); ax.text(-4.5, 42.71, "pédonculé seul", fontsize=9, va="center")
    ax.add_patch(plt.Rectangle((-5.1, 42.1), 0.45, 0.32, facecolor=GREEN, alpha=0.85)); ax.text(-4.5, 42.26, "pédonculé et sessile", fontsize=9, va="center")
    ax.add_patch(plt.Rectangle((-5.1, 41.65), 0.45, 0.32, facecolor=PAPER_D, edgecolor=GREY_L)); ax.text(-4.5, 41.81, "ni l'un ni l'autre (ou rares)", fontsize=9, va="center")
    ax.text(8.2, 41.42, FOND, ha="right", va="bottom", **dict(NOTE, fontsize=6.5))
    save(fig, "p06-07-carte-deux-chenes")


def fig_echelle_des_vies():
    rows = [  # (espèce, tome, première fructification min, longévité courante max, maximum connu ou None)
        ("Chêne pédonculé / sessile", 1, 20, 800, 1000), ("Sapin pectiné", 2, 30, 500, 600), ("Épicéa commun", 3, 30, 500, 600),
        ("Douglas", 4, 15, 1000, 1200), ("Pin sylvestre", 5, 15, 400, 600), ("Chêne pubescent", 6, 30, 500, None),
        ("Charme", 7, 20, 200, 300), ("Hêtre", 8, 40, 300, 500), ("Frêne", 9, 20, 250, 300),
        ("Châtaignier", 10, 20, 1000, 1500), ("Chêne vert", 11, 15, 500, 1000), ("Pin maritime", 12, 10, 300, None),
        ("Fusain", 13, 5, 100, None), ("Houx", 14, 10, 300, 500), ("Noisetier", 15, 5, 80, None),
        ("Cornouiller sanguin", 16, 5, 80, None), ("Buis", 17, 10, 600, None), ("Prunellier", 18, 5, 100, None),
        ("Genêt à balais", 19, 2, 15, 25), ("Aubépine monogyne", 20, 10, 500, 700), ("Troène", 21, 5, 100, None),
        ("Bourdaine", 22, 5, 60, None), ("Églantier", 23, 3, 100, None), ("Sureau noir", 24, 3, 80, 100), ("Lierre", 25, 10, 500, 1000),
    ]
    fig, ax = plt.subplots(figsize=(8.4, 8.6))
    ax.set_xscale("log"); ax.set_xlim(1, 2000)
    n = len(rows)
    for i, (nom, tome, f1, lc, mx) in enumerate(rows):
        y = n - i
        col = GREEN if tome == 1 else GREY_L
        ax.barh(y, lc - f1, left=f1, height=0.62, color=col, edgecolor="none")
        if mx:
            ax.plot([lc, mx], [y, y], color=GREEN if tome == 1 else GREY, lw=1.1, ls=(0, (1.5, 2.5)))
        ax.plot([f1], [y], marker="|", ms=11, color=DARK if tome == 1 else GREY, mew=1.4)
        ax.text(0.93, y, "%s  (t. %d)" % (nom, tome), ha="right", va="center", fontsize=9,
                color=DARK if tome == 1 else GREY, fontweight="bold" if tome == 1 else "normal")
    ax.set_ylim(0.3, n + 0.8); ax.set_yticks([])
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]); ax.set_xticklabels(["1", "2", "5", "10", "20", "50", "100", "200", "500", "1 000"], fontsize=8.5)
    ax.set_xlabel("années (échelle logarithmique)", fontsize=9, color=GREY)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    ax.grid(axis="x", color=GREY_L, lw=0.5)
    ax.set_axisbelow(True)
    ax.set_ylim(0.3, n + 1.6)
    ax.text(1.05, n + 1.1, "trait : première graine  ·  barre : vie courante  ·  pointillé : record connu ou revendiqué",
            fontsize=8.5, color=GREY, style="italic")
    fig.text(0.125, 0.01, "Valeurs indicatives (annexe A du chemin de fer), à confirmer espèce par espèce ; les records sont rarement mesurés. "
             "Le chêne en couleur du tome ; les autres se coloreront au fil des parutions.", **NOTE)
    save(fig, "p36-echelle-des-vies")


def fig_europe():
    countries = geoms(os.path.join(GEO, "ne_50m_admin_0_countries.geojson"))
    fig, ax = plt.subplots(figsize=(8.4, 4.95))
    ax.set_xlim(-12, 36); ax.set_ylim(36.0, 54.2); ax.set_aspect(1 / math.cos(math.radians(50))); ax.axis("off")
    win = box(-12, 35.2, 36, 56.6)   # cadre large et bas : la carte tient sur toute la largeur de la page
    land = None
    for g in countries.values():
        try:
            c = g.intersection(win)
        except Exception:
            continue
        if c.is_empty:
            continue
        land = c if land is None else land.union(c)
    lignes_d_eau(ax, (-12, 36), (36.0, 54.2), n=4, pas=0.22)
    rose_des_vents(ax, 33.0, 37.2, r=1.1)
    # steppe froide : toute la terre émergée en ocre très pâle
    draw_geom(ax, land, facecolor=PAPER_D, edgecolor=INK, linewidth=0.5)
    # calotte glaciaire du dernier maximum (tracé schématique)
    ice = Polygon([(-12, 51.5), (-5.5, 51.3), (0.5, 52.8), (8, 53.4), (13, 52.4), (20, 51.8), (28, 52.5), (36, 56), (36, 57), (-12, 57)])
    draw_geom(ax, ice.intersection(win), facecolor=ICE, edgecolor=BLUE, linewidth=0.9, alpha=0.95)
    ax.text(26, 53.1, "glace", fontsize=11, color=BLUE, ha="center", style="italic")
    ax.text(2, 46.2, "steppe froide", fontsize=10, color=GREY, ha="center", style="italic")
    # refuges
    for (x, y, lab, dx, ha) in [(-3.5, 37.3, "refuge ibérique", 2.9, "left"), (16.2, 39.6, "refuge italien", -2.9, "right"),
                                (21.5, 39.8, "refuge balkanique", 2.9, "left")]:
        ax.plot([x], [y], marker="o", ms=26, color=GREEN, alpha=0.9, mec="none")
        ax.text(x + dx, y, lab, fontsize=8.5, color=GREEN, ha=ha, va="center")
    # flèches de la remontée (deux temps)
    def arrow(p0, p1, rad, txt=None, tpos=None):
        a = FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=%.2f" % rad, arrowstyle="-|>,head_length=6,head_width=3",
                            color=GREEN, lw=1.6)
        ax.add_patch(a)
        if txt:
            ax.text(tpos[0], tpos[1], txt, fontsize=8, color=GREEN, ha="center",
                    bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPER, edgecolor="none", alpha=0.8))
    arrow((-3.2, 39), (-1, 46), 0.25, "il y a 13 000 à 11 000 ans", (-6.5, 43.2))
    arrow((16, 41.2), (12, 47), -0.2)
    arrow((21.5, 41.4), (22, 47.5), 0.1)
    arrow((-1, 46.5), (0.5, 52), 0.15, "puis vers le nord,\n500 m par an en moyenne,\njusqu'à 1 000", (-8.5, 50.5))
    arrow((12, 47.5), (12.5, 52.8), -0.1)
    arrow((22, 48), (24, 52), 0.05, "il y a 6 000 ans :\naire actuelle atteinte", (29, 49))
    # le lieu
    ax.plot([LIEU[0]], [LIEU[1]], marker="o", ms=9, mfc="none", mec=RED, mew=2)
    ax.text(7.3, 48.7, "Pange", fontsize=9, color=RED)
    # la mention « schéma, limite des glaces simplifiée » est dans la légende de la page ; les sources, dans les notes
    save(fig, "p46-europe-refuges")


def fig_france_trois_chenes():
    """Trois France sur deux rangs (pédonculé et sessile en haut, pubescent en bas) : la figure occupe toute la
    largeur de la page et une bonne part de sa hauteur ; les explications sont de part et d'autre de la troisième."""
    deps = geoms(os.path.join(GEO, "departements.geojson"), "code")
    fig = plt.figure(figsize=(12.6, 10.0))
    axes = [fig.add_axes(r) for r in ([0.015, 0.50, 0.48, 0.455], [0.505, 0.50, 0.48, 0.455], [0.26, 0.015, 0.48, 0.455])]
    specs = [("Chêne pédonculé", lambda c: c not in PEDONCULE_ABSENT, GREEN_L),
             ("Chêne sessile", lambda c: c not in SESSILE_ABSENT, GREEN),
             ("Chêne pubescent", lambda c: c in PUBESCENT_PRESENT, OCHRE_L)]
    for ax, (titre, test, col) in zip(axes, specs):
        france_axes(ax, rose=(titre == "Chêne sessile"))
        for code, g in deps.items():
            if code.startswith("97"):
                continue
            draw_geom(ax, g, facecolor=col if test(code) else PAPER_D, edgecolor=PAPER, linewidth=0.5,
                      alpha=0.9 if test(code) else 1)
        ax.set_title(titre, fontsize=21, color=DARK, pad=2)
    # flèches du déplacement attendu (pubescent vers le nord ; pédonculé qui recule au sud-ouest)
    ax = axes[2]
    for x in (1.5, 4.0, 6.5):
        ax.add_patch(FancyArrowPatch((x, 45.2), (x, 48.3), arrowstyle="-|>,head_length=11,head_width=5.5", color=OCHRE, lw=2.6))
    ax.text(2.0, 49.75, "attendu plus au nord", fontsize=15, color=OCHRE, ha="center",
            bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPER, edgecolor="none", alpha=0.85))
    forets = {f["nom"]: f for f in donnees("ign-geocodage.json")["forets_page_47"]}
    for nom in ("Verdun", "Tronçais"):
        f = forets[nom]
        ax.plot([f["lon"]], [f["lat"]], marker="o", ms=10, color=GREEN, mec=PAPER, mew=1.4)
        ax.text(f["lon"] + 0.3, f["lat"], nom, fontsize=14.5, color=GREEN, va="center")
    # panneau du sessile : les trois forêts où l'INRAE a lu l'évolution des chênes depuis 1680 (Saleh et al. 2022)
    ax = axes[1]
    for nom, dx, dy in (("Tronçais", 0.3, 0), ("Bercé", -0.3, -0.3), ("Réno-Valdieu", 0.3, 0.1)):
        f = forets[nom]
        ax.plot([f["lon"]], [f["lat"]], marker="s", ms=10.5, color=OCHRE, mec=PAPER, mew=1.4)
        ax.text(f["lon"] + dx, f["lat"] + dy, nom, fontsize=14.5, color=OCHRE, va="center", ha="left" if dx > 0 else "right",
                bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPER, edgecolor="none", alpha=0.85))
    ax = axes[0]
    ax.add_patch(FancyArrowPatch((0.5, 44.0), (-0.5, 46.5), arrowstyle="-|>,head_length=11,head_width=5.5", color=RED, lw=2.4))
    ax.text(-5.0, 42.6, "recul attendu\nau sud-ouest", fontsize=15, color=RED, linespacing=1.1)
    # de part et d'autre de la troisième carte : ce que disent les points, les carrés et les flèches
    fig.text(0.035, 0.34, "Carrés : les trois forêts\noù l'on a lu l'évolution\ndu sessile depuis 1680\n(INRAE).", fontsize=15, color=OCHRE,
             va="top", linespacing=1.25)
    fig.text(0.035, 0.19, "Points : essais de\nmigration assistée\n(ONF).", fontsize=15, color=GREEN, va="top", linespacing=1.25)
    fig.text(0.765, 0.34, "Aires de présence\nindicatives par département,\nd'après les cartes de\nl'inventaire forestier\net les fiches MFR.\n\n"
             "Les flèches donnent\nle sens, pas la date.", va="top", linespacing=1.3, **dict(NOTE, fontsize=13.5))
    fig.text(0.765, 0.035, FOND.replace(" — ", "\n").replace(" (", "\n("), va="bottom", linespacing=1.2, **dict(NOTE, fontsize=9.5))
    save(fig, "p47-france-trois-chenes")


def fig_toponymes():
    regs = geoms(os.path.join(GEO, "regions.geojson"), "code")
    OUEST = -15.2   # cadre large : 148 × 95 mm sous la frise
    fig, ax = plt.subplots(figsize=(11.7, 7.0))
    france_axes(ax, ouest=OUEST)
    for code, g in regs.items():
        if code in ("01", "02", "03", "04", "06"):
            continue
        draw_geom(ax, g, facecolor=PAPER_D, edgecolor=GREY, linewidth=0.5)
    # positions relevées par le géocodeur IGN (tomes/01-le-chene/donnees/ign-geocodage.json)
    villes = [(v["nom"], v["lon"], v["lat"], v["racine"]) for v in donnees("ign-geocodage.json")["toponymes_page_50"]]
    col = {"cassanos": GREEN, "robur": "#6b4a1e", "garric": OCHRE}
    decal = {("Rouvray", "robur"): (-0.14, -0.3), ("Rouvres-en-Plaine", "robur"): (0.14, 0.14), ("Chenay", "cassanos"): (0.14, 0.12),
             ("Chassagne-Montrachet", "cassanos"): (-0.14, -0.3), ("Rouvres", "robur"): (-0.14, 0.05), ("Garrigues", "garric"): (0.14, -0.22),
             ("Saint-Étienne-du-Rouvray", "robur"): (-0.14, 0.05),
             ("Sainte-Marie-aux-Chênes", "cassanos"): (-0.14, 0.12), ("Bouxières-aux-Chênes", "cassanos"): (0.14, -0.3)}
    for nom, x, y, r in villes:
        ax.plot([x], [y], marker="o", ms=6.5, color=col[r], mec=PAPER, mew=0.8)
        dx, dy = decal.get((nom, r), (0.14, 0.05))
        ax.text(x + dx, y + dy, nom, fontsize=7.8, color=col[r], ha="right" if dx < 0 else "left")
    ax.text(3.5, 43.97, "la garrigue", fontsize=8.5, color=OCHRE, style="italic", ha="center")
    ax.text(OUEST + 0.35, 50.9, "Les noms du chêne", fontsize=15, color=DARK, va="top")
    for i, (r, lab) in enumerate([("cassanos", "cassanos, le gaulois\n→ chêne, chesne, casse"), ("robur", "robur, le latin\n→ rouvre"), ("garric", "garric, le mot du Midi\n→ garrigue")]):
        ax.plot([OUEST + 0.6], [49.55 - 1.15 * i], marker="o", ms=9, color=col[r], mec=PAPER)
        ax.text(OUEST + 1.0, 49.55 - 1.15 * i, lab, fontsize=11.5, va="center", color=col[r], linespacing=1.15)
    ax.text(OUEST + 0.35, 45.6, "Quelques exemples parmi\ndes centaines (Dauzat &\nRostaing ; Nègre ; Zéliqzon\npour la Lorraine).\n\nCommunes positionnées par\nle géocodeur de l'IGN.", va="top", linespacing=1.3, **dict(NOTE, fontsize=9.5))
    ax.text(OUEST + 0.35, 41.45, FOND, **dict(NOTE, fontsize=7.5))
    save(fig, "p50-carte-toponymes")


def fig_chromosomes():
    # longueurs relatives indicatives des 12 chromosomes du chêne pédonculé (Plomion et al. 2018), ordre Qrob_Chr01..12
    L = [56, 116, 57, 44, 70, 57, 52, 71, 51, 52, 52, 38]
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    import random
    random.seed(2018)
    for i, l in enumerate(L):
        x = i + 1
        ax.add_patch(plt.Rectangle((x - 0.22, 0), 0.44, l, facecolor=GREY_L, edgecolor=GREY, linewidth=0.8, joinstyle="round"))
        # mutations somatiques : positions indicatives
        for _ in range(random.choice([1, 1, 2, 2, 3])):
            y = random.uniform(3, l - 3)
            ax.plot([x - 0.22, x + 0.22], [y, y], color=RED, lw=1.6)
        if x in (3, 10):  # régions de résistance à l'oïdium (Bartholomé et al. 2020)
            y0 = l * (0.55 if x == 3 else 0.25)
            ax.add_patch(plt.Rectangle((x - 0.22, y0), 0.44, l * 0.16, facecolor=BLUE, edgecolor="none", alpha=0.9))
        ax.text(x, -4, str(x), ha="center", va="top", fontsize=9, color=GREY)
    ax.set_xlim(0.3, 12.7); ax.set_ylim(-14, 125); ax.axis("off")
    ax.plot([10.3, 10.7], [116, 116], color=RED, lw=1.6); ax.text(10.85, 116, "mutations apparues dans une branche d'un vieil arbre", fontsize=8.5, va="center", color=RED)
    ax.add_patch(plt.Rectangle((10.3, 104), 0.4, 5, facecolor=BLUE)); ax.text(10.85, 106.5, "régions liées à la résistance à l'oïdium", fontsize=8.5, va="center", color=BLUE)
    ax.text(0.3, -12, "Schéma redessiné d'après Plomion et al. 2018 et Bartholomé et al. 2020 : longueurs et positions indicatives, pas une carte génétique.", **NOTE)
    save(fig, "p51-chromosomes")


def fig_graphique_ign():
    fig, (ax, ins) = plt.subplots(1, 2, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.45))
    periods = ["2005-2013", "2013-2021", "2015-2024"]
    vals = [7.4, 13.1, None]
    ax.bar([0, 1], vals[:2], width=0.58, color=GREEN, edgecolor="none")
    ax.bar([2], [7.4 * 2.25], width=0.58, color=PAPER, edgecolor=GREEN, hatch="////", linewidth=1.2)
    for i, v in enumerate(vals[:2]):
        ax.text(i, v + 0.35, "%s millions de m³ par an" % str(v).replace(".", ","), ha="center", fontsize=9.5, color=DARK)
    ax.text(2, 7.4 * 2.25 + 0.35, "+ 125 % en dix ans\n(IGN, octobre 2025 ; hauteur indicative)", ha="center", fontsize=9, color=GREEN)
    ax.set_xticks([0, 1, 2]); ax.set_xticklabels(periods, fontsize=10)
    ax.set_ylim(0, 21); ax.set_yticks([]); ax.set_title("Volume d'arbres morts chaque année\nen forêt française", fontsize=12, color=DARK, loc="left")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    # second panneau : part d'arbres avec symptômes, campagne 2025
    ess = ["frêne", "châtaignier", "chêne pédonculé", "épicéa"]
    pc = [26, 21, 10, 10]
    cols = [GREY_L, GREY_L, GREEN, GREY_L]
    ins.barh(range(4)[::-1], pc, color=cols, height=0.6)
    for i, v in enumerate(pc):
        ins.text(v + 0.8, 3 - i, "%d %%" % v, va="center", fontsize=8.5, color=DARK)
    ins.set_yticks(range(4)[::-1]); ins.set_yticklabels(ess, fontsize=8.5); ins.set_xticks([]); ins.set_xlim(0, 34)
    for s in ("top", "right", "bottom"):
        ins.spines[s].set_visible(False)
    ins.set_title("Arbres avec symptômes\nde dépérissement, campagne 2025", fontsize=12, color=DARK, loc="left")
    fig.text(0.125, -0.04, "Chiffres IGN : Mémento 2023 (7,4 puis 13,1 Mm³/an) ; résultats 2025 (+ 125 % en dix ans ; 26 %, 21 %, 10 %, 10 %). Cités avec leur année.", **NOTE)
    save(fig, "p52-graphique-ign")


def fig_petits_bois():
    """La France des petits bois : nombre d'objets « forêt fermée de feuillus » de la BD TOPO (IGN) pour 100 km²,
    par département, comptés via le MCP Géoplateforme (voir outils/ign_bdtopo_consolide.py)."""
    deps = geoms(os.path.join(GEO, "departements.geojson"), "code")
    data = donnees("bdtopo-petits-bois-departements.json")
    recs = {r["code"]: r for r in data["departements"]}
    # Paris et la petite couronne forment une seule unité : quatre départements minuscules brouilleraient la lecture
    pc = ["75", "92", "93", "94"]
    fus = dict(code="75+", nom="Paris et petite couronne", feuillus=sum(recs[c]["feuillus"] for c in pc),
               surface_km2=sum(recs[c]["surface_km2"] for c in pc), complet=True, cartographie=True)
    fus["densite_100km2"] = fus["feuillus"] / fus["surface_km2"] * 100
    bornes = [0, 100, 140, 180, 230, 10_000]
    palette = ["#efe3c6", "#d6d4ad", "#b2bb8b", "#7f9466", GREEN]
    labels = ["moins de 100", "100 à 140", "140 à 180", "180 à 230", "plus de 230"]

    def classe(d):
        for i in range(5):
            if bornes[i] <= d < bornes[i + 1]:
                return i
        return 4

    OUEST = -19.6   # cadre large : 148 × 82 mm, au-dessus du dessin de la haie
    fig, ax = plt.subplots(figsize=(13.6, 7.0))
    france_axes(ax, ouest=OUEST)
    effectifs = [0] * 5
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        r = fus if code in pc else recs[code]
        if not r.get("cartographie"):
            draw_geom(ax, g, facecolor=PAPER, edgecolor=GREY, linewidth=0.5, hatch="////")
            continue
        k = classe(r["densite_100km2"])
        if code not in pc or code == "75":
            effectifs[k] += 1
        draw_geom(ax, g, facecolor=palette[k], edgecolor=PAPER, linewidth=0.45)
        if not r.get("complet"):
            draw_geom(ax, g, facecolor="none", edgecolor=GREY, linewidth=0.5, hatch="\\\\\\\\\\\\", alpha=0.6)
    # titre et légende à l'ouest, dans la marge de mer
    x0 = OUEST + 0.5
    ax.text(x0, 50.9, "La France des petits bois", fontsize=16, color=DARK, va="top")
    ax.text(x0, 49.75, "Bois et forêts fermés de feuillus\npour 100 km², par département", fontsize=11.5, color=DARK, va="top", linespacing=1.2)
    y0 = 47.75
    for i, lab in enumerate(labels[::-1]):
        k = 4 - i
        ax.add_patch(plt.Rectangle((x0, y0 - 0.55 * i), 0.75, 0.42, facecolor=palette[k], edgecolor=GREY_L, linewidth=0.4))
        ax.text(x0 + 1.0, y0 - 0.55 * i + 0.21, lab, fontsize=11, va="center", color=DARK)
    ax.add_patch(plt.Rectangle((x0, y0 - 0.55 * 5 - 0.1), 0.75, 0.42, facecolor="none", edgecolor=GREY, linewidth=0.5, hatch="\\\\\\\\\\\\"))
    ax.text(x0 + 1.0, y0 - 0.55 * 5 + 0.11, "compte incomplet (Finistère, Var)", fontsize=9.5, va="center", color=GREY)
    ax.add_patch(plt.Rectangle((x0, y0 - 0.55 * 6 - 0.1), 0.75, 0.42, facecolor=PAPER, edgecolor=GREY, linewidth=0.5, hatch="////"))
    ax.text(x0 + 1.0, y0 - 0.55 * 6 + 0.11, "non calculé (Corse-du-Sud)", fontsize=9.5, va="center", color=GREY)
    # le lieu
    ax.plot([LIEU[0]], [LIEU[1]], marker="o", ms=8, mfc="none", mec=RED, mew=1.8)
    ax.text(LIEU[0] + 0.35, LIEU[1], "Pange", fontsize=8.5, color=RED, va="center")
    ax.text(x0, 43.55, "Nombre de bois distincts de la BD TOPO (IGN)\ndont le contour touche le département,\nrapporté à sa surface : un compte,\npas une surface boisée.",
            va="top", linespacing=1.3, **dict(NOTE, fontsize=9.5))
    ax.text(x0, 41.45, FOND, **dict(NOTE, fontsize=7.5))
    save(fig, "p53-carte-petits-bois")
    print("  effectifs par classe :", effectifs, "| Paris et petite couronne :", round(fus["densite_100km2"]), "/100 km²")


# ---- pages de fin (livraison 4)

def _case(ax, x, y, s=0.32):
    ax.add_patch(plt.Rectangle((x, y - s / 2), s, s, facecolor=PAPER, edgecolor=DARK, linewidth=0.9))


def _ligne(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=GREY, lw=0.7, ls=(0, (1, 2)))


def fig_fiche_mon_chene():
    """La fiche d'observation de la page 54, au gabarit de la collection : cases à cocher, lignes de mesure, cadre à croquis."""
    fig, ax = plt.subplots(figsize=(7.4, 10.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 147); ax.axis("off")
    ax.add_patch(plt.Rectangle((1, 1), 98, 145, facecolor="none", edgecolor=INK, linewidth=1.2))
    ax.plot([1, 99], [136, 136], color=INK, lw=0.8); ax.plot([1, 99], [135.2, 135.2], color=INK, lw=0.4)
    ax.text(4, 141, "Mon chêne", fontsize=22, color=INK, fontweight="bold", va="center")
    ax.text(96, 141, "fiche d'observation · Le Geai, tome 1 · page 54", fontsize=7, color=GREY, va="center", ha="right", style="italic")
    y = 131
    def titre(txt):
        nonlocal y
        ax.text(4, y, txt, fontsize=10, color=GREEN, fontweight="bold", va="center"); y -= 5
    def champ(label, x0=4, x1=96):
        nonlocal y
        ax.text(x0, y, label, fontsize=7.4, color=DARK, va="center")
        _ligne(ax, x0 + len(label) * 1.05 + 1.5, x1, y - 1.2); y -= 5
    def cases(items, cols=2, x0=4, w=46):
        nonlocal y
        for i, it in enumerate(items):
            cx = x0 + (i % cols) * w
            if i and i % cols == 0:
                y -= 4.6
            _case(ax, cx, y, 2.6)
            ax.text(cx + 3.8, y, it, fontsize=7.4, color=DARK, va="center")
        y -= 5.5
    titre("Où et quand")
    champ("Lieu (commune, lieu-dit, repère) :"); champ("Date :", 4, 48); ax.text(52, y + 5, "Météo :", fontsize=7.4, color=DARK, va="center"); _ligne(ax, 60, 96, y + 3.8)
    titre("Qui est-il ? — les quatre gestes (pages 4-5)")
    cases(["pétiole court comme un ongle (pédonculé)", "pétiole long comme une allumette (sessile)",
           "gland au bout d'une queue (pédonculé)", "gland assis sur le rameau (sessile)",
           "base de la feuille à oreillettes (pédonculé)", "base de la feuille en coin (sessile)",
           "nervures sans lobe : trois ou plus (pédonculé)", "nervures sans lobe : moins de trois (sessile)"])
    cases(["pédonculé", "sessile", "je ne sais pas (hybride ?)"], cols=3, w=30)
    titre("Comment vit-il ? (page 44)")
    cases(["seul (haie, pré, parc, rue)", "accompagné (forêt mélangée)", "en peuplement pur (futaie)"], cols=3, w=31)
    titre("Ses mesures")
    champ("Hauteur, méthode du bâton (pas d'un mètre) :", 4, 70); ax.text(71, y + 5, "m", fontsize=7.4, color=DARK, va="center")
    champ("Tour du tronc à 1,30 m du sol :", 4, 60); ax.text(61, y + 5, "cm", fontsize=7.4, color=DARK, va="center")
    ax.text(4, y, "Âge, à peu près : tour ÷ 2,5 s'il a poussé seul · tour ÷ 1,5 en forêt  →", fontsize=7.4, color=DARK, va="center")
    _ligne(ax, 78, 92, y - 1.2); ax.text(93, y, "ans", fontsize=7.4, color=DARK, va="center"); y -= 6
    titre("Qui habite là ?")
    cases(["galles sur les feuilles", "chenilles, feuilles trouées", "lichens sur l'écorce",
           "champignons au pied", "une cavité", "du bois mort dans la cime",
           "un pic, ou ses trous", "une mésange", "un écureuil",
           "un geai — ou ses cris", "autre chose (dessinez-le)", ""], cols=3, w=31)
    titre("La saison")
    cases(["bourgeons fermés", "feuilles qui sortent", "feuilles d'été", "glands", "feuilles brunes", "branches nues, feuilles accrochées"], cols=3, w=31)
    # cadre à croquis
    hc = y - 6
    ax.add_patch(plt.Rectangle((4, 7), 92, hc, facecolor=PAPER, edgecolor=GREY, linewidth=0.8))
    ax.text(6, 7 + hc - 2.5, "Croquis : la silhouette, une feuille, un gland — et ce que vous ne savez pas nommer.", fontsize=7, color=GREY, style="italic", va="center")
    ax.text(50, 3.5, "Photocopiez-moi.", fontsize=10, color=GREEN, ha="center", va="center", style="italic")
    save(fig, "p54-fiche-mon-chene")


def fig_grille_enigme():
    """La grille des douze glands de l'énigme (page 57) : douze glands numérotés, le premier à remplir."""
    fig, ax = plt.subplots(figsize=(12.4, 3.2))
    ax.set_xlim(0, 124); ax.set_ylim(0, 32); ax.axis("off")
    from matplotlib.patches import Ellipse, Wedge, Arc
    for i in range(12):
        cx = 7 + i * 10
        # corps du gland
        ax.add_patch(Ellipse((cx, 13), 7.2, 11, facecolor=PAPER, edgecolor=DARK, linewidth=1.3))
        ax.plot([cx], [7.4], marker="v", ms=4, color=DARK)
        # cupule : demi-ellipse écailleuse
        ax.add_patch(Wedge((cx, 16.5), 4.2, 0, 180, facecolor=OCHRE_L, edgecolor=DARK, linewidth=1.2))
        for k in range(-3, 4):
            ax.add_patch(Arc((cx + k * 1.1, 17.2), 1.6, 1.4, theta1=0, theta2=180, color=DARK, lw=0.6))
        ax.plot([cx, cx + 0.6], [20.7, 23.5], color=DARK, lw=1.4)  # pédoncule court
        ax.text(cx, 2.2, str(i + 1), ha="center", va="center", fontsize=11, color=GREEN, fontweight="bold")
        if i == 0:
            ax.text(cx, 12.6, "?", ha="center", va="center", fontsize=13, color=GREY_L, fontweight="bold")
    ax.text(62, 29.5, "une lettre par tome — douze glands, une phrase", ha="center", fontsize=10, color=GREY, style="italic")
    save(fig, "p57-grille-douze-glands")


def fig_chenes_a_visiter():
    """Les six chênes de la page 58, positionnés par le géocodeur de l'IGN."""
    deps = geoms(os.path.join(GEO, "departements.geojson"), "code")
    pts = [c for c in donnees("ign-geocodage.json")["chenes_page_58"] if c["n"] != "réserve"]
    OUEST = -9.4   # un peu de mer à gauche pour le titre et la liste : la France tient presque toute la largeur
    fig, ax = plt.subplots(figsize=(9.3, 7.2))
    france_axes(ax, ouest=OUEST)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        draw_geom(ax, g, facecolor=PAPER_D, edgecolor=GREY, linewidth=0.45)
    decal = {1: (0.3, 0.3), 2: (0.3, -0.1), 3: (0.3, 0.2), 4: (-0.3, -0.05), 5: (0.3, -0.3), 6: (0.3, 0.3)}
    for c in pts:
        x, y = c["lon"], c["lat"]
        ax.plot([x], [y], marker="o", ms=11, color=GREEN, mec=PAPER, mew=1.4)
        ax.text(x, y, str(c["n"]), ha="center", va="center", fontsize=7.5, color=PAPER, fontweight="bold")
        dx, dy = decal[c["n"]]
        ax.text(x + dx, y + dy, c["nom"], fontsize=9, color=GREEN, va="center", ha="left" if dx > 0 else "right",
                bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPER, edgecolor="none", alpha=0.85))
    ax.plot([LIEU[0]], [LIEU[1]], marker="o", ms=9, mfc="none", mec=RED, mew=1.8)
    ax.text(LIEU[0] + 0.35, LIEU[1], "Pange", fontsize=8.5, color=RED, va="center")
    lignes = [("1  Allouville-Bellefosse (76)", "le chêne aux deux chapelles"),
              ("2  Tronçais (03)", "le chêne Stebbing, parcelle 227"),
              ("3  Bercé (72)", "la Futaie des Clos, le chêne Boppe"),
              ("4  Concoret (56)", "le chêne à Guillotin"),
              ("5  Plassay (17)", "le vieux chêne de la Jacqueterie"),
              ("6  Montmédy (55)", "le chêne de l'Attaque")]
    for i, (a, b_) in enumerate(lignes):   # dans la marge de mer, sur deux lignes chacun
        ax.text(OUEST + 0.3, 46.75 - 0.86 * i, a, fontsize=9, color=DARK, va="center")
        ax.text(OUEST + 0.72, 46.75 - 0.86 * i - 0.36, b_, fontsize=8.5, color=DARK, va="center", style="italic")
    ax.text(OUEST + 0.3, 51.15, "Six chênes à aller voir,\npositionnés par le géocodeur de l'IGN.", va="top", linespacing=1.3, **dict(NOTE, fontsize=10.5))
    ax.text(OUEST + 0.3, 41.42, FOND, **dict(NOTE, fontsize=7))
    save(fig, "p58-carte-six-chenes")


def fig_collection_dos():
    """Les vingt-cinq dos de la collection alignés (page 64) ; le tome 1 en vert bouteille, sorti d'un cran."""
    tomes = ["Le Chêne", "Le Sapin pectiné", "L'Épicéa", "Le Douglas", "Le Pin sylvestre", "Le Chêne pubescent", "Le Charme",
             "Le Hêtre", "Le Frêne", "Le Châtaignier", "Le Chêne vert", "Le Pin maritime",
             "Le Fusain", "Le Houx", "Le Cornouiller sanguin", "Le Noisetier", "Le Buis", "Le Prunellier", "L'Aubépine",
             "Le Genêt à balais", "Le Troène", "La Bourdaine", "L'Églantier", "Le Sureau", "La Ronce & le Lierre"]
    mois = [""] * 25  # pas de date de sortie : chaque tome paraît quand il est prêt
    fig, ax = plt.subplots(figsize=(12.6, 4.6))
    ax.set_xlim(0, 25 * 1.3 + 0.6); ax.set_ylim(0, 10.6); ax.axis("off")
    ax.plot([0, 25 * 1.3 + 0.6], [0.5, 0.5], color=OCHRE, lw=3)  # l'étagère
    teintes = ["#e3d3ab", "#dccb9f", "#e8dab6", "#d8c59a"]
    for i, (t, m) in enumerate(zip(tomes, mois)):
        x = 0.3 + i * 1.3
        y0 = 0.5 + (0.45 if i == 0 else 0)
        col = GREEN if i == 0 else (OCHRE_L if i == 24 else teintes[i % 4])
        txt = PAPER if i == 0 else DARK
        ax.add_patch(plt.Rectangle((x, y0), 1.1, 8.6, facecolor=col, edgecolor=GREY if i else GREEN, linewidth=0.7))
        ax.text(x + 0.55, y0 + 8.1, "HS" if i == 24 else str(i + 1), ha="center", va="center", fontsize=9, color=txt, fontweight="bold")
        ax.text(x + 0.55, y0 + 4.3, t, ha="center", va="center", fontsize=8.6, color=txt, rotation=90)
        if i in (0, 12):
            ax.text(x, 9.9 + (0.45 if i == 0 else 0), "série 1 — les arbres" if i == 0 else "série 2 — les arbustes", fontsize=9, color=GREEN if i == 0 else GREY, va="bottom")
    ax.text(0.3 + 24 * 1.3, 9.9, "hors-série", fontsize=9, color=OCHRE, va="bottom")
    ax.text(0.3, 0.1, "Les couleurs des tomes 2 à 25 seront fixées à leur parution ; le gabarit du dos est celui de la couverture (charte, section 8).", **NOTE)
    save(fig, "p64-les-25-dos")


GENRES.update({"p36-echelle-des-vies": "graphique", "p51-chromosomes": "graphique", "p52-graphique-ign": "graphique",
               "p64-les-25-dos": "graphique", "p54-fiche-mon-chene": "tableau", "p57-grille-douze-glands": "tableau"})
TRAIT_MAIN = {"path.sketch": (0.9, 70, 1.6)}           # le trait tremble un peu, comme tiré à la main
PLUME_RC = {"font.family": [PLUME, ANCIEN, "DejaVu Serif"]}


if __name__ == "__main__":
    import sys
    seul = set(sys.argv[1:])
    def faire(f, rc=None):
        if seul and f.__name__ not in seul:
            return
        with plt.rc_context(rc or {}):
            f()
    faire(fig_carte_deux_chenes)
    faire(fig_echelle_des_vies, TRAIT_MAIN)
    faire(fig_europe)
    faire(fig_france_trois_chenes)
    faire(fig_toponymes)
    faire(fig_chromosomes, TRAIT_MAIN)
    faire(fig_graphique_ign, TRAIT_MAIN)
    faire(fig_petits_bois)
    faire(fig_fiche_mon_chene, PLUME_RC)
    faire(fig_grille_enigme, PLUME_RC)
    faire(fig_chenes_a_visiter)
    faire(fig_collection_dos, TRAIT_MAIN)
