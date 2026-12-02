# -*- coding: utf-8 -*-
"""Figures de données du tome 2 (Le Sapin pectiné), au gabarit des cartes du tome 1 (habillage « Cassini »).

p06-07-carte-peuplements-sapin — les 127 peuplements de sapin pectiné admis au registre national des matériels
    de base (annexe 2 de l'arrêté du 24 octobre 2003, version du 19 janvier 2026), points placés à leurs
    coordonnées, taille selon la surface ; le sapin Président de la Joux (géocodeur IGN).
    Données : tomes/02-le-sapin/donnees/registre-peuplements-sapin.csv.
Fond : GEO_DIR (défaut /tmp/geo), departements.geojson (france-geojson, contours IGN Admin Express).
"""
import csv
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures_vectorielles as fv  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

TOME = os.path.join(fv.REPO, "tomes", "02-le-sapin")
fv.OUT = os.path.join(TOME, "images")
fv.DPI = 330  # impression KDP : 300 ppp à la taille posée
BLEU_NUIT, BLEU_L = "#1F3352", "#c9cfd6"
JOUX = (6.0152, 46.859612)  # Sapin Président de la Joux, Supt (39), géocodeur IGN, 29 novembre 2026


def fig_carte_peuplements():
    with open(os.path.join(TOME, "donnees", "registre-peuplements-sapin.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter=";"))
    depts = {r["dept"] for r in rows}
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    # Page 13 du PDF : carte presque carrée pour occuper la largeur et la hauteur de la page ; la note en deux lignes.
    fig, ax = plt.subplots(figsize=(7.2, 7.5))
    X, Y = (-5.4, 9.8), (41.1, 52.1)
    ax.set_xlim(*X); ax.set_ylim(*Y); ax.set_aspect(1 / math.cos(math.radians(46.5))); ax.axis("off")
    fv.lignes_d_eau(ax, X, Y)
    fv.rose_des_vents(ax, 9.05, 50.4)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        fv.draw_geom(ax, g, facecolor=BLEU_L if code in depts else fv.PAPER_D, edgecolor=fv.PAPER, linewidth=0.4)
    for r in rows:
        s = float(r["surface_ha"])
        ax.plot(float(r["lon"]), float(r["lat"]), marker="o", ms=2.2 + 1.05 * math.sqrt(s / 10),
                color=BLEU_NUIT, alpha=0.75, mec=fv.PAPER, mew=0.5, zorder=4)
    ax.plot([JOUX[0]], [JOUX[1]], marker="*", ms=13, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=6)
    ax.text(JOUX[0] - 0.25, JOUX[1] - 0.25, "forêt de la Joux,\nle sapin Président", fontsize=8.5, color=fv.RED,
            ha="right", va="top", bbox=dict(boxstyle="round,pad=0.2", facecolor=fv.PAPER, edgecolor="none", alpha=0.9))
    for nom, x, y in (("Vosges", 8.35, 48.75), ("Jura", 6.95, 46.95), ("Alpes", 6.9, 45.2), ("Massif central", 2.2, 45.65),
                      ("Pyrénées", 0.9, 42.45), ("Normandie", -0.4, 49.15), ("Corse", 8.0, 42.0)):
        ax.text(x, y, nom, fontsize=9.5, style="italic", color=fv.INK, ha="center", va="center", zorder=7)
    ax.plot([-5.0], [42.07], marker="o", ms=4, color=BLEU_NUIT, alpha=0.75)
    ax.text(-4.75, 42.07, "un peuplement choisi pour ses graines (taille : surface)", fontsize=8.5, va="center")
    ax.add_patch(plt.Rectangle((-5.15, 41.45), 0.3, 0.3, facecolor=BLEU_L))
    ax.text(-4.75, 41.6, "département qui en compte au moins un", fontsize=8.5, va="center")
    ax.text(-5.3, 52.0, "Les %d peuplements de sapin pectiné du registre national des matériels de base\n(arrêté du 24 octobre 2003, "
            "annexe 2, version du 19 janvier 2026). " % len(rows) + fv.FOND, va="top", linespacing=1.4, zorder=8,
            bbox=dict(boxstyle="square,pad=0.3", facecolor=fv.PAPER, edgecolor="none", alpha=0.85), **fv.NOTE)
    fv.save(fig, "p06-07-carte-peuplements-sapin", "carte")


def fig_plan_de_chasse():
    """Tableaux de chasse nationaux du chevreuil et du cerf depuis 1973 (réseau Ongulés sauvages) :
    pour les deux, ce que le plan de chasse autorise (attributions) et ce qui est tiré (réalisations)."""
    rows = list(csv.DictReader(open(os.path.join(TOME, "donnees", "tableaux-chasse-cerf-chevreuil.csv"), encoding="utf-8"), delimiter=";"))
    def serie(esp, col):
        pts = [(int(r["saison"]), int(r[col])) for r in rows if r["espece"] == esp and r[col]]
        return zip(*pts) if pts else ([], [])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.4, 9.6), gridspec_kw=dict(hspace=0.55))
    x, y = serie("chevreuil", "realisations")
    x, y = list(x), [v / 1000 for v in y]
    xat, yat = serie("chevreuil", "attributions")
    xat, yat = list(xat), [v / 1000 for v in yat]

    def trace1(xs, ys, couleur, lw, label):
        for i in range(len(xs) - 1):  # trait plein d'une saison à la suivante, pointillé sur les années non relevées
            suite = xs[i + 1] - xs[i] == 1
            a1.plot(xs[i:i + 2], ys[i:i + 2], color=couleur, lw=lw if suite else lw * 0.7, ls="-" if suite else (0, (3, 3)))
        a1.plot([a for a in xs if a > 2001], [b for a, b in zip(xs, ys) if a > 2001], "o", color=couleur, ms=4)
        a1.plot([], [], "o-", color=couleur, lw=lw, ms=3, label=label)
    trace1(xat, yat, fv.GREY, 1.4, "chevreuils que le plan de chasse autorise à tirer (relevé depuis 2005)")
    trace1(x, y, BLEU_NUIT, 2, "chevreuils réellement tirés")
    a1.text(1973, 51 + 30, "51 000", ha="center", fontsize=9.5, color=fv.DARK)
    a1.text(2021.6, 611 - 130, "sommet : 611 000\nen 2022", ha="right", va="top", fontsize=9.5, color=BLEU_NUIT, linespacing=1.1)
    a1.text(2025.2, 737 - 52, "737 000", ha="center", fontsize=9.5, color=fv.GREY)
    a1.text(2025.2, 563 - 60, "563 000", ha="center", fontsize=9.5, color=BLEU_NUIT)
    a1.axvline(1979, color=fv.RED, lw=1)
    a1.text(1979.6, 590, "1979 : le plan de chasse\ndevient obligatoire", fontsize=9.5, color=fv.RED, va="top")
    a1.set_xlim(1971, 2027); a1.set_ylim(0, 860)
    a1.set_title("Chevreuils : ce que le plan autorise, ce qui est tiré (milliers)", fontsize=11.5, color=fv.DARK, loc="left")
    a1.legend(loc="upper left", bbox_to_anchor=(0.03, 1.0), fontsize=9.5, frameon=False)
    xa, ya = serie("cerf", "attributions"); xr, yr = serie("cerf", "realisations")
    xa, ya, xr, yr = list(xa), [v / 1000 for v in ya], list(xr), [v / 1000 for v in yr]
    def trace(ax, xs, ys, couleur, lw, label):
        for i in range(len(xs) - 1):  # trait plein d'une saison à la suivante, pointillé sur les années non reportées
            ax.plot(xs[i:i + 2], ys[i:i + 2], color=couleur, lw=lw if xs[i + 1] - xs[i] == 1 else lw * 0.7,
                    ls="-" if xs[i + 1] - xs[i] == 1 else (0, (3, 3)))
        ax.plot(xs, ys, "o", color=couleur, ms=2.2 if len(xs) > 20 else 3.5, label=label)
    trace(a2, xa, ya, fv.GREY, 1.4, "cerfs que le plan de chasse autorise à tirer")
    trace(a2, xr, yr, BLEU_NUIT, 2, "cerfs réellement tirés")
    a2.axvline(1979, color=fv.RED, lw=1)
    a2.text(2025, 132.3 + 6, "132 000", ha="center", fontsize=9.5, color=fv.GREY)
    a2.text(2025, 97.8 - 14, "98 000", ha="center", fontsize=9.5, color=BLEU_NUIT)
    a2.text(1973, 5.4 + 7, "5 400", ha="center", fontsize=9.5, color=BLEU_NUIT)
    a2.set_xlim(1971, 2027); a2.set_ylim(0, 150)
    a2.set_title("Cerfs : ce que le plan autorise, ce qui est tiré (milliers)", fontsize=11.5, color=fv.DARK, loc="left")
    a2.legend(loc="upper left", bbox_to_anchor=(0.2, 1.0), fontsize=9.5, frameon=False)
    for a in (a1, a2):
        for sp in ("top", "right"):
            a.spines[sp].set_visible(False)
        a.tick_params(labelsize=9.5)
    fig.text(0.125, 0.035, "Tableaux de chasse nationaux hors parcs et enclos, réseau Ongulés sauvages OFB-FNC-FDC. "
             "Cerf : série OFB complète, 1973-2025 (data.gouv.fr). Chevreuil : Observatoire des forêts françaises (1973-2001), "
             "puis bilans annuels ONCFS et OFB (quinze saisons de 2005 à 2025) ; pointillés : années non relevées. Ce sont des animaux tués, pas des effectifs.", wrap=True, **fv.NOTE)
    fv.save(fig, "p26-plan-de-chasse", "graphique")


from matplotlib.patches import Ellipse, Wedge, Arc, FancyArrowPatch, Circle  # noqa: E402
from shapely.geometry import Polygon, box  # noqa: E402
from collections import defaultdict  # noqa: E402

MASSIF = {"AAL101": "Normandie", "AAL202": "Vosges", "AAL361": "Pyrénées", "AAL601": "Pyrénées", "AAL401": "Massif central",
          "AAL402": "Massif central", "AAL501": "Jura", "AAL502": "Alpes", "AAL503": "Alpes", "AAL504": "Alpes",
          "AAL505": "Alpes", "AAL506": "Alpes", "AAL800": "Corse"}


def _registre():
    with open(os.path.join(TOME, "donnees", "registre-peuplements-sapin.csv"), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def _fond_france(ax, depts=()):
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fv.france_axes(ax)
    for code, g in deps.items():
        if not code.startswith("97"):
            fv.draw_geom(ax, g, facecolor=BLEU_L if code in depts else fv.PAPER_D, edgecolor=fv.PAPER, linewidth=0.4)


def fig_trois_cercles():
    """Les trois cercles posés sur une sapinière vue du ciel, en noir et blanc (fond : Magnific bxeHezd5Y2, ~120 m de côté)."""
    from PIL import Image as _Im
    import numpy as np
    import matplotlib.patheffects as pe
    fond = _Im.open(os.path.join(TOME, "images", "fonds", "p30-sapiniere-vue-du-ciel_bxeHezd5Y2.jpg")).convert("L")
    a = np.asarray(fond).astype(float) / 255.0
    lo, hi = np.percentile(a, (1, 99.5))
    a = np.clip((a - lo) / (hi - lo), 0, 1) * 0.9 + 0.05  # étire le contraste
    YL = 39.0   # cadre large : la figure tient la largeur de la page, la hauteur est rognée en haut et en bas
    fig, ax = plt.subplots(figsize=(9.4, 9.4 * YL / 60))
    # 800 px pour 120 m ; l'arbre central est au pixel (395, 395)
    c = 395 * 120 / 800 - 60
    ax.imshow(a, cmap="gray", vmin=0, vmax=1, extent=(-60 - c, 60 - c, -60 + c, 60 + c), interpolation="lanczos")
    ax.set_xlim(-60, 60); ax.set_ylim(-YL, YL); ax.set_aspect(1); ax.axis("off")
    halo = [pe.withStroke(linewidth=3.2, foreground="black")]
    ax.add_patch(Circle((0, 0), 5, facecolor=(1, 1, 1, 0.18), edgecolor="white", lw=2.4, path_effects=halo))
    ax.add_patch(Circle((0, 0), 31, facecolor="none", edgecolor="white", lw=2.4, path_effects=halo))
    ax.add_patch(Circle((0, 0), 37, facecolor="none", edgecolor="white", lw=2, ls=(0, (3, 3))))   # sans échelle
    st = dict(ha="center", va="center", fontsize=12, color=fv.INK,
              bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="none", alpha=0.92))
    ax.text(0, -9.5, "la gravité : quelques mètres", **st)
    ax.text(0, 31, "le vent : la moitié des graines à moins de 31 m", **st)
    ax.text(0, -33.6, "le troisième cercle : vide — aucun oiseau ne porte ni n'enterre la graine", style="italic", **dict(st, fontsize=11.5, color=fv.GREY))
    import textwrap
    note = ("Rayons des deux premiers cercles à l'échelle de la photographie (environ 120 m de large) ; le troisième, "
            "sans échelle, pour mémoire (tome 1 : le geai). Distance de dispersion : Cremer et al., 2012. "
            "Fond : sapinière vue du ciel, image générée.")
    ax.text(0, -YL - 2.5, "\n".join(textwrap.wrap(note, 150)), ha="center", va="top", multialignment="center", clip_on=False, **fv.NOTE)
    fv.save(fig, "p30-trois-cercles", "carte")


def fig_echelle_des_vies():
    rows = [("Chêne pédonculé / sessile", 1, 20, 800, 1000), ("Sapin pectiné", 2, 30, 500, 600), ("Épicéa commun", 3, 30, 500, 600),
            ("Douglas", 4, 15, 1000, 1200), ("Pin sylvestre", 5, 15, 400, 600), ("Chêne pubescent", 6, 30, 500, None),
            ("Charme", 7, 20, 200, 300), ("Hêtre", 8, 40, 300, 500), ("Frêne", 9, 20, 250, 300),
            ("Châtaignier", 10, 20, 1000, 1500), ("Chêne vert", 11, 15, 500, 1000), ("Pin maritime", 12, 10, 300, None),
            ("Fusain", 13, 5, 100, None), ("Houx", 14, 10, 300, 500), ("Noisetier", 15, 5, 80, None),
            ("Cornouiller sanguin", 16, 5, 80, None), ("Buis", 17, 10, 600, None), ("Prunellier", 18, 5, 100, None),
            ("Genêt à balais", 19, 2, 15, 25), ("Aubépine monogyne", 20, 10, 500, 700), ("Troène", 21, 5, 100, None),
            ("Bourdaine", 22, 5, 60, None), ("Églantier", 23, 3, 100, None), ("Sureau noir", 24, 3, 80, 100), ("Lierre", 25, 10, 500, 1000)]
    coul = {1: fv.GREEN, 2: BLEU_NUIT}
    fig, ax = plt.subplots(figsize=(8.4, 8.6))
    ax.set_xscale("log"); ax.set_xlim(1, 2000)
    n = len(rows)
    for i, (nom, tome, f1, lc, mx) in enumerate(rows):
        y = n - i
        c = coul.get(tome, fv.GREY_L)
        ax.barh(y, lc - f1, left=f1, height=0.62, color=c, edgecolor="none")
        if mx:
            ax.plot([lc, mx], [y, y], color=coul.get(tome, fv.GREY), lw=1.1, ls=(0, (1.5, 2.5)))
        ax.plot([f1], [y], marker="|", ms=11, color=fv.DARK if tome in coul else fv.GREY, mew=1.4)
        ax.text(0.93, y, "%s  (t. %d)" % (nom, tome), ha="right", va="center", fontsize=9,
                color=fv.DARK if tome in coul else fv.GREY, fontweight="bold" if tome == 2 else "normal")
    ax.set_yticks([])
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000])
    ax.set_xticklabels(["1", "2", "5", "10", "20", "50", "100", "200", "500", "1 000"], fontsize=8.5)
    ax.set_xlabel("années (échelle logarithmique)", fontsize=9, color=fv.GREY)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="x", color=fv.GREY_L, lw=0.5); ax.set_axisbelow(True)
    ax.set_ylim(0.3, n + 1.6)
    ax.text(1.05, n + 1.1, "trait : première graine  ·  barre : vie courante  ·  pointillé : record connu ou revendiqué",
            fontsize=8.5, color=fv.GREY, style="italic")
    fig.text(0.125, 0.01, "Valeurs indicatives (annexe A du chemin de fer), à confirmer espèce par espèce. Le chêne (tome 1) en vert, "
             "le sapin (tome 2) en bleu nuit ; les autres se coloreront au fil des parutions.", **fv.NOTE)
    fv.save(fig, "p36-echelle-des-vies", "graphique")


def fig_europe_refuges():
    countries = fv.geoms(os.path.join(fv.GEO, "ne_50m_admin_0_countries.geojson"))
    fig, ax = plt.subplots(figsize=(8.4, 7.4))
    ax.set_xlim(-12, 36); ax.set_ylim(34, 60); ax.set_aspect(1 / math.cos(math.radians(48))); ax.axis("off")
    win = box(-12, 34, 36, 60)
    land = None
    for g in countries.values():
        try:
            c = g.intersection(win)
        except Exception:
            continue
        if not c.is_empty:
            land = c if land is None else land.union(c)
    fv.lignes_d_eau(ax, (-12, 36), (34, 60), n=4, pas=0.22)
    fv.rose_des_vents(ax, 33.0, 37.2, r=1.1)
    fv.draw_geom(ax, land, facecolor=fv.PAPER_D, edgecolor=fv.INK, linewidth=0.5)
    for (x, y, lab, dx, ha) in [(1.0, 42.7, "refuge pyrénéen", -1.6, "right"), (10.8, 44.2, "refuge de l'Apennin du Nord", 1.6, "left"),
                                (21.5, 41.6, "refuge balkanique", 1.6, "left")]:
        ax.plot([x], [y], marker="o", ms=22, color=BLEU_NUIT, alpha=0.85, mec="none")
        ax.text(x + dx, y, lab, fontsize=8.5, color=BLEU_NUIT, ha=ha, va="center",
                bbox=dict(boxstyle="round,pad=0.15", facecolor=fv.PAPER, edgecolor="none", alpha=0.8))

    def arrow(p0, p1, rad):
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=%.2f" % rad,
                                     arrowstyle="-|>,head_length=6,head_width=3", color=BLEU_NUIT, lw=1.6))
    arrow((10.5, 45.0), (8.2, 47.8), 0.15)     # Apennin -> Alpes, Forêt-Noire
    arrow((8.2, 47.9), (6.9, 48.4), 0.2)       # -> Vosges
    arrow((9.8, 45.2), (6.2, 46.7), -0.2)      # -> Jura
    arrow((21.5, 42.6), (22.5, 47.5), 0.1)     # Balkans -> Carpates
    ax.plot([-1.5, 1.5, 4.5, 5.8, 6.6, 7.2], [43.0, 43.2, 45.0, 46.3, 47.6, 48.6], color=fv.RED, lw=1.2, ls=(0, (3, 2)))
    ax.text(-0.5, 46.6, "limite ouest de l'aire,\ndes Pyrénées aux Vosges", fontsize=8.5, color=fv.RED, ha="center")
    ax.plot([JOUX[0]], [JOUX[1]], marker="*", ms=12, color=fv.RED, mec=fv.PAPER)
    ax.text(JOUX[0] + 0.5, JOUX[1] - 0.6, "la Joux", fontsize=9, color=fv.RED)
    ax.text(-11.5, 59.4, "Schéma d'après Liepelt et al. 2009, Terhürne-Berson et al. 2004, Muller et al. 2007 : refuges et routes simplifiés, "
            "sans échelle de temps.", **fv.NOTE)
    fv.save(fig, "p46-europe-refuges", "carte")


def fig_france_avenir():
    rows = _registre()
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    _fond_france(ax, {r["dept"] for r in rows})
    # la France occupe toute la largeur du cadre ; le titre, sur deux lignes, est posé tout au nord, sur la carte
    ax.set_xlim(-5.0, 9.7); ax.set_ylim(41.3, 51.75)
    for nom, x0, y0, x1, y1 in (("Vosges", 6.2, 47.6, 6.9, 48.3), ("Jura", 5.4, 46.2, 6.1, 46.8), ("Alpes", 5.6, 44.6, 6.5, 45.3),
                                 ("Massif central", 2.9, 44.6, 3.0, 45.4), ("Pyrénées", 1.0, 43.6, 1.2, 42.9)):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=6,head_width=3", color=fv.RED, lw=1.8))
    ax.text(-4.8, 42.55, "→  vers le haut des montagnes", fontsize=9, color=fv.RED, va="center")
    ax.add_patch(plt.Rectangle((-4.85, 41.9), 0.3, 0.3, facecolor=BLEU_L))
    ax.text(-4.45, 42.05, "départements des massifs du sapin\n(registre national)", fontsize=8.5, va="center")
    ax.text(2.35, 51.68, "Schéma : le sapin recule en plaine et à basse altitude et pourrait monter en montagne.\n"
            + fv.FOND,
            ha="center", va="top", multialignment="center", **fv.NOTE)
    fv.save(fig, "p47-france-avenir", "carte")


def fig_graphique_ign():
    fig, (ax, ins) = plt.subplots(1, 2, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.2, 1], wspace=0.45))
    vals = [7.4, 18.1]
    ax.bar([0, 1], vals, width=0.58, color=[fv.GREY_L, BLEU_NUIT], edgecolor="none")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.4, "%s millions de m³ par an" % str(v).replace(".", ","), ha="center", fontsize=9.5, color=fv.DARK)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["2005-2013", "2016-2024"], fontsize=10)
    ax.set_ylim(0, 21); ax.set_yticks([])
    ax.set_title("Volume d'arbres morts chaque année\nen forêt française", fontsize=12, color=fv.DARK, loc="left")
    pc = [43, 39]
    ins.bar([0, 1], pc, width=0.58, color=[fv.GREY_L, BLEU_NUIT])
    for i, v in enumerate(pc):
        ins.text(i, v + 1, "%d %%" % v, ha="center", fontsize=10, color=fv.DARK)
    ins.set_xticks([0, 1]); ins.set_xticklabels(["2015", "2026"], fontsize=10); ins.set_yticks([]); ins.set_ylim(0, 55)
    ins.set_title("Part de l'épicéa et du sapin\ndans le volume des conifères", fontsize=12, color=fv.DARK, loc="left")
    for a in (ax, ins):
        for sp in ("top", "right", "left"):
            a.spines[sp].set_visible(False)
    fig.text(0.125, -0.04, "IGN, Inventaire forestier national, résultats publiés en octobre 2026, d'après Vie-publique.fr.", **fv.NOTE)
    fv.save(fig, "p52-graphique-ign", "graphique")


def fig_sapinieres():
    rows = _registre()
    tot, pts = defaultdict(float), defaultdict(list)
    for r in rows:
        m = MASSIF[r["rp"]]
        tot[m] += float(r["surface_ha"]); pts[m].append((float(r["lon"]), float(r["lat"])))
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    _fond_france(ax)
    # la France occupe toute la largeur du cadre ; le titre, sur deux lignes, est posé tout au nord, sur la carte
    ax.set_xlim(-5.0, 9.7); ax.set_ylim(41.3, 51.75)
    for m, ha in tot.items():
        x = sum(p[0] for p in pts[m]) / len(pts[m]); y = sum(p[1] for p in pts[m]) / len(pts[m])
        ax.add_patch(Circle((x, y), 0.013 * math.sqrt(ha), facecolor=BLEU_NUIT, alpha=0.55, edgecolor=BLEU_NUIT))
        ax.text(x + 0.013 * math.sqrt(ha) + 0.2, y, "%s\n%s ha" % (m, format(int(round(ha)), ",").replace(",", " ")),
                ha="left", va="center", fontsize=8.5, color=fv.INK,
                bbox=dict(boxstyle="round,pad=0.15", facecolor=fv.PAPER, edgecolor="none", alpha=0.8))
    ax.plot([JOUX[0]], [JOUX[1]], marker="*", ms=11, color=fv.RED, mec=fv.PAPER)
    ax.text(2.35, 51.68, "Les sapinières françaises par massif : surface des peuplements de sapin pectiné choisis pour leurs graines\n"
            "(registre national des matériels de base, 19 janvier 2026). " + fv.FOND,
            ha="center", va="top", multialignment="center", **fv.NOTE)
    fv.save(fig, "p53-carte-sapinieres", "carte")


def _case(ax, x, y, s=0.32):
    ax.add_patch(plt.Rectangle((x, y - s / 2), s, s, facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=0.9))


def _ligne(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=fv.GREY, lw=0.7, ls=(0, (1, 2)))


def fig_fiche_mon_sapin():
    fig, ax = plt.subplots(figsize=(7.4, 10.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 147); ax.axis("off")
    ax.add_patch(plt.Rectangle((1, 1), 98, 145, facecolor="none", edgecolor=fv.INK, linewidth=1.2))
    ax.plot([1, 99], [136, 136], color=fv.INK, lw=0.8); ax.plot([1, 99], [135.2, 135.2], color=fv.INK, lw=0.4)
    ax.text(4, 141, "Mon sapin", fontsize=22, color=fv.INK, fontweight="bold", va="center")
    ax.text(96, 141, "fiche d'observation · Le Geai, tome 2 · page 54", fontsize=7, color=fv.GREY, va="center", ha="right", style="italic")
    st = {"y": 131}

    def titre(txt):
        ax.text(4, st["y"], txt, fontsize=10, color=BLEU_NUIT, fontweight="bold", va="center"); st["y"] -= 5

    def champ(label, x0=4, x1=96):
        ax.text(x0, st["y"], label, fontsize=7.4, color=fv.DARK, va="center")
        _ligne(ax, x0 + len(label) * 1.05 + 1.5, x1, st["y"] - 1.2); st["y"] -= 5

    def cases(items, cols=2, x0=4, w=46):
        for i, it in enumerate(items):
            cx = x0 + (i % cols) * w
            if i and i % cols == 0:
                st["y"] -= 4.6
            _case(ax, cx, st["y"], 2.6)
            ax.text(cx + 3.8, st["y"], it, fontsize=7.4, color=fv.DARK, va="center")
        st["y"] -= 5.5
    titre("Où et quand")
    champ("Lieu (commune, forêt, repère) :"); champ("Altitude, si vous la connaissez :", 4, 60)
    champ("Date :", 4, 48); ax.text(52, st["y"] + 5, "Météo :", fontsize=7.4, color=fv.DARK, va="center"); _ligne(ax, 60, 96, st["y"] + 3.8)
    titre("Est-ce bien un sapin ? — les trois gestes (pages 4-5)")
    cases(["aiguille plate, deux bandes blanches", "aiguille piquante, carrée",
           "cicatrice ronde et lisse", "petit piquet qui râpe",
           "cônes debout dans la cime", "cônes pendants, ou par terre"])
    cases(["à gauche : sapin pectiné", "à droite : épicéa", "je ne sais pas"], cols=3, w=31)
    titre("Comment vit-il ? (page 44)")
    cases(["seul (pâturage, parc)", "avec des hêtres", "en plantation"], cols=3, w=31)
    titre("Ses mesures")
    champ("Hauteur, méthode du bâton :", 4, 60); ax.text(61, st["y"] + 5, "m", fontsize=7.4, color=fv.DARK, va="center")
    champ("Tour du tronc à 1,30 m du sol :", 4, 60); ax.text(61, st["y"] + 5, "cm", fontsize=7.4, color=fv.DARK, va="center")
    ax.text(4, st["y"], "Pas d'âge au tour de taille : un sapin peut attendre un siècle à l'ombre (page 14).", fontsize=7.4,
            color=fv.GREY, va="center", style="italic"); st["y"] -= 6
    titre("Qui habite là ?")
    cases(["petits sapins à son pied", "gui dans la couronne", "cônes debout", "axes nus de cônes", "une loge de pic",
           "écailles de cônes par terre", "une mésange noire", "résine sur l'écorce", "autre chose (dessinez-le)"], cols=3, w=31)
    titre("La saison")
    cases(["bourgeons fermés", "pousses vert tendre", "cônes verts dans la cime", "cônes qui se défont", "neige sur les branches", ""], cols=3, w=31)
    hc = st["y"] - 6
    ax.add_patch(plt.Rectangle((4, 7), 92, hc, facecolor=fv.PAPER, edgecolor=fv.GREY, linewidth=0.8))
    ax.text(6, 7 + hc - 2.5, "Croquis : la silhouette, un rameau et ses deux bandes blanches — et ce que vous ne savez pas nommer.",
            fontsize=7, color=fv.GREY, style="italic", va="center")
    ax.text(50, 3.5, "Photocopiez-moi.", fontsize=10, color=BLEU_NUIT, ha="center", va="center", style="italic")
    fv.save(fig, "p54-fiche-mon-sapin", "tableau")


def fig_grille_enigme():
    fig, ax = plt.subplots(figsize=(12.4, 3.2))
    ax.set_xlim(0, 124); ax.set_ylim(0, 32); ax.axis("off")
    for i in range(12):
        cx = 7 + i * 10
        ax.add_patch(Ellipse((cx, 13), 7.2, 11, facecolor=BLEU_L if i == 0 else fv.PAPER, edgecolor=fv.DARK, linewidth=1.3,
                             hatch="////" if i == 0 else None))
        ax.plot([cx], [7.4], marker="v", ms=4, color=fv.DARK)
        ax.add_patch(Wedge((cx, 16.5), 4.2, 0, 180, facecolor=fv.OCHRE_L, edgecolor=fv.DARK, linewidth=1.2))
        for k in range(-3, 4):
            ax.add_patch(Arc((cx + k * 1.1, 17.2), 1.6, 1.4, theta1=0, theta2=180, color=fv.DARK, lw=0.6))
        ax.plot([cx, cx + 0.6], [20.7, 23.5], color=fv.DARK, lw=1.4)
        ax.text(cx, 2.2, str(i + 1), ha="center", va="center", fontsize=11, color=BLEU_NUIT if i == 1 else fv.GREEN, fontweight="bold")
        if i == 1:
            ax.text(cx, 12.6, "?", ha="center", va="center", fontsize=13, color=BLEU_NUIT, fontweight="bold")
    ax.text(62, 29.5, "une lettre par tome — le premier gland déjà rempli au tome 1, le deuxième attend la sienne",
            ha="center", fontsize=10, color=fv.GREY, style="italic")
    fv.save(fig, "p57-grille-douze-glands", "tableau")


def fig_collection_dos():
    tomes = ["Le Chêne", "Le Sapin pectiné", "L'Épicéa", "Le Douglas", "Le Pin sylvestre", "Le Chêne pubescent", "Le Charme",
             "Le Hêtre", "Le Frêne", "Le Châtaignier", "Le Chêne vert", "Le Pin maritime",
             "Le Fusain", "Le Houx", "Le Cornouiller sanguin", "Le Noisetier", "Le Buis", "Le Prunellier", "L'Aubépine",
             "Le Genêt à balais", "Le Troène", "La Bourdaine", "L'Églantier", "Le Sureau", "La Ronce & le Lierre"]
    fig, ax = plt.subplots(figsize=(12.6, 4.6))
    ax.set_xlim(0, 25 * 1.3 + 0.6); ax.set_ylim(0, 10.6); ax.axis("off")
    ax.plot([0, 25 * 1.3 + 0.6], [0.5, 0.5], color=fv.OCHRE, lw=3)
    teintes = ["#e3d3ab", "#dccb9f", "#e8dab6", "#d8c59a"]
    for i, t in enumerate(tomes):
        x = 0.3 + i * 1.3
        y0 = 0.5 + (0.45 if i == 1 else 0)
        col = {0: fv.GREEN, 1: BLEU_NUIT}.get(i, fv.OCHRE_L if i == 24 else teintes[i % 4])
        txt = fv.PAPER if i in (0, 1) else fv.DARK
        ax.add_patch(plt.Rectangle((x, y0), 1.1, 8.6, facecolor=col, edgecolor=fv.GREY, linewidth=0.7))
        ax.text(x + 0.55, y0 + 8.1, "HS" if i == 24 else str(i + 1), ha="center", va="center", fontsize=9, color=txt, fontweight="bold")
        ax.text(x + 0.55, y0 + 4.3, t, ha="center", va="center", fontsize=8.6, color=txt, rotation=90)
    ax.text(0.3, 10.1, "série 1 — les arbres", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 12 * 1.3, 9.9, "série 2 — les arbustes", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 24 * 1.3, 9.9, "hors-série", fontsize=9, color=fv.OCHRE, va="bottom")
    ax.text(0.3, 0.1, "Le tome 1 en vert bouteille, le tome 2 en bleu nuit ; les couleurs des tomes 3 à 25 seront fixées à leur parution.", **fv.NOTE)
    fv.save(fig, "p64-les-25-dos", "graphique")


if __name__ == "__main__":
    seul = set(sys.argv[1:])
    for f in (fig_carte_peuplements, fig_trois_cercles, fig_echelle_des_vies, fig_europe_refuges, fig_france_avenir,
              fig_graphique_ign, fig_sapinieres, fig_fiche_mon_sapin, fig_grille_enigme, fig_collection_dos, fig_plan_de_chasse):
        if seul and f.__name__ not in seul:
            continue
        rc = fv.TRAIT_MAIN if f in (fig_echelle_des_vies, fig_graphique_ign, fig_collection_dos, fig_plan_de_chasse) else \
            (fv.PLUME_RC if f in (fig_fiche_mon_sapin, fig_grille_enigme) else {})
        with plt.rc_context(rc):
            f()
