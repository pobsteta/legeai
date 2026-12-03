# -*- coding: utf-8 -*-
"""Figures de données du tome 3 (L'Épicéa), au gabarit des tomes 1 et 2.

Aucune donnée nouvelle : chaque figure ne porte que ce que le texte du tome dit déjà, avec sa source.
Les cartes par départements sont des schémas (massifs entiers), à remplacer par les données de l'inventaire.
Fond : GEO_DIR (défaut /tmp/geo) : departements.geojson (france-geojson), ne_50m_admin_0_countries.geojson (Natural Earth).
"""
import math
import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures_vectorielles as fv  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, Wedge, Arc, FancyArrowPatch, Circle, FancyBboxPatch  # noqa: E402
from shapely.geometry import box  # noqa: E402

TOME = os.path.join(fv.REPO, "tomes", "03-l-epicea")
fv.OUT = os.path.join(TOME, "images")
fv.DPI = 330
ROUX, ROUX_L = "#8A4A22", "#e2cdb9"      # couleur provisoire du tome 3
BLEU_NUIT = "#1F3352"
RISOUX = (6.14, 46.54)   # Bois-d'Amont (39), position approchée de la forêt du Risoux

JURA_ALPES = {"01", "39", "25", "74", "73", "38", "05", "04", "06"}   # massifs où le texte le dit « chez lui »
VOSGES = {"88", "68", "67"}
VOSGES_C = "#c9976f"


def fig_carte_trois_teintes():
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    fv.france_axes(ax)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        col = ROUX if code in JURA_ALPES else (VOSGES_C if code in VOSGES else fv.PAPER_D)
        fv.draw_geom(ax, g, facecolor=col, edgecolor=fv.PAPER, linewidth=0.4)
    ax.plot([RISOUX[0]], [RISOUX[1]], marker="*", ms=17, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=5)
    ax.text(RISOUX[0] + 0.35, RISOUX[1] + 0.25, "le Risoux", fontsize=10, color=fv.RED, zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", facecolor=fv.PAPER, edgecolor="none", alpha=0.85))
    y = 44.0
    for col, lab in ((ROUX, "Jura et Alpes : il est chez lui"), (VOSGES_C, "Vosges : chez lui, sur de petites surfaces"),
                     (fv.PAPER_D, "ailleurs : là où il pousse, on l'a planté")):
        ax.add_patch(plt.Rectangle((-4.9, y), 0.5, 0.32, facecolor=col, edgecolor=fv.GREY, linewidth=0.5))
        ax.text(-4.25, y + 0.16, lab, fontsize=8.5, color=fv.DARK, va="center")
        y -= 0.55
    note = ("Schéma par départements entiers, d'après le texte des pages 6-7 : il grossit les massifs et ne dit rien de l'altitude. "
            "À remplacer par la carte de l'inventaire forestier. " + fv.FOND)
    ax.text(-5.0, 41.25, "\n".join(textwrap.wrap(note, 118)), va="top", **fv.NOTE)
    fv.save(fig, "p06-07-carte-trois-teintes", "carte")


def fig_quatre_cercles():
    """Les quatre cercles en surimpression d'une pessière vue du ciel (demande de l'auteur, 3 décembre 2026)."""
    import matplotlib.image as mpimg
    fond = mpimg.imread(os.path.join(fv.OUT, "p30-fond-pessiere-vue-du-ciel_p86uMSuehw.jpg"))
    fig, ax = plt.subplots(figsize=(8.6, 6.45))
    ax.set_xlim(-70, 70); ax.set_ylim(-52.5, 52.5); ax.set_aspect(1); ax.axis("off")
    ax.imshow(fond, extent=(-70, 70, -52.5, 52.5), zorder=0)
    ax.add_patch(plt.Rectangle((-70, -52.5), 140, 105, facecolor="white", alpha=0.22, edgecolor="none", zorder=1))
    for r, ls, lw in ((46, (0, (1, 2.2)), 3.0), (33, (0, (4, 3)), 2.4), (20, "-", 2.6), (7, "-", 2.8)):
        ax.add_patch(Circle((0, 0), r, facecolor="none", edgecolor="white", lw=lw + 2.2, zorder=2))
        ax.add_patch(Circle((0, 0), r, facecolor="none", edgecolor=fv.RED if r == 46 else fv.INK, lw=lw, ls=ls, zorder=3))
    ax.plot([0], [0], marker="*", ms=20, color=fv.RED, mec="white", mew=1.2, zorder=4)
    st = dict(ha="center", va="center", fontsize=10, color=fv.INK, zorder=5,
              bbox=dict(boxstyle="round,pad=0.35", facecolor=fv.PAPER, edgecolor=fv.INK, linewidth=0.6, alpha=0.96))
    ax.text(0, -7, "1 · tomber : près de la mère", **st)
    ax.text(0, 20, "2 · le vent : quelques dizaines de mètres", **st)
    ax.text(0, -33, "3 · les bêtes : presque vide", **dict(st, style="italic"))
    ax.text(0, 46, "4 · le planteur : hors de ses montagnes", **dict(st, color=fv.RED, fontweight="bold"))
    for p0, p1 in (((46, 0), (67, 15)), ((-46, 0), (-67, -15))):
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=-0.2", arrowstyle="-|>,head_length=8,head_width=4", color="white", lw=4.6, zorder=3))
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=-0.2", arrowstyle="-|>,head_length=7,head_width=3.4", color=fv.RED, lw=2.2, zorder=4))
    fv.save(fig, "p30-quatre-cercles", "carte")


GRAND_EST = {"08", "10", "51", "52", "54", "55", "57", "67", "68", "88"}
BFC = {"21", "25", "39", "58", "70", "71", "89", "90"}
MASSIF_JURA = {"25", "39"}


def fig_carte_mortalite():
    """Page 47 : où les scolytes ont frappé, d'après les seuls chiffres du texte (régions entières : schéma)."""
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    fv.france_axes(ax)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        touche = code in GRAND_EST or code in BFC
        fv.draw_geom(ax, g, facecolor=ROUX_L if touche else fv.PAPER_D, edgecolor=fv.PAPER, linewidth=0.4)
    for code in MASSIF_JURA:
        fv.draw_geom(ax, deps[code], facecolor=ROUX, edgecolor=fv.PAPER, linewidth=0.6)
    ax.plot([RISOUX[0]], [RISOUX[1]], marker="*", ms=16, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=5)
    lab = dict(fontsize=8.8, color=fv.DARK, va="center", bbox=dict(boxstyle="round,pad=0.3", facecolor=fv.PAPER, edgecolor=fv.GREY, linewidth=0.5, alpha=0.95))
    ax.annotate("Grand Est et Bourgogne-Franche-Comté,\n2018-2021 : 19 millions de m³ d'épicéas tués,\nprès d'un tiers des pessières sous 800 m",
                xy=(4.9, 48.4), xytext=(-4.6, 50.6), arrowprops=dict(arrowstyle="-", color=fv.GREY, lw=0.7), **lab)
    ax.annotate("Massif du Jura, depuis 2023 :\ntoutes les altitudes, y compris\nau-dessus de 1 000 m",
                xy=(6.1, 46.75), xytext=(-2.2, 44.4), arrowprops=dict(arrowstyle="-", color=fv.GREY, lw=0.7), **lab)
    ax.text(RISOUX[0] + 0.3, RISOUX[1] - 0.45, "le Risoux, atteint depuis 2022", fontsize=8.2, color=fv.RED, va="center",
            bbox=dict(boxstyle="round,pad=0.15", facecolor=fv.PAPER, edgecolor="none", alpha=0.9))
    note = ("Schéma par régions et départements entiers, d'après les chiffres de la page 47 (Département de la santé des forêts) : "
            "il ne montre ni les taches de mortalité ni l'altitude. À remplacer par les cartes du DSF. " + fv.FOND)
    ax.text(-5.0, 41.25, "\n".join(textwrap.wrap(note, 118)), va="top", **fv.NOTE)
    fv.save(fig, "p47-carte-crise-scolytes", "carte")


def fig_echelle_des_vies():
    rows = [("Chêne pédonculé / sessile", 1, 20, 800, 1000), ("Sapin pectiné", 2, 30, 500, 600), ("Épicéa commun", 3, 30, 300, None),
            ("Douglas", 4, 15, 1000, 1200), ("Pin sylvestre", 5, 15, 400, 600), ("Chêne pubescent", 6, 30, 500, None),
            ("Charme", 7, 20, 200, 300), ("Hêtre", 8, 40, 300, 500), ("Frêne", 9, 20, 250, 300),
            ("Châtaignier", 10, 20, 1000, 1500), ("Chêne vert", 11, 15, 500, 1000), ("Pin maritime", 12, 10, 300, None),
            ("Fusain", 13, 5, 100, None), ("Houx", 14, 10, 300, 500), ("Noisetier", 15, 5, 80, None),
            ("Cornouiller sanguin", 16, 5, 80, None), ("Buis", 17, 10, 600, None), ("Prunellier", 18, 5, 100, None),
            ("Genêt à balais", 19, 2, 15, 25), ("Aubépine monogyne", 20, 10, 500, 700), ("Troène", 21, 5, 100, None),
            ("Bourdaine", 22, 5, 60, None), ("Églantier", 23, 3, 100, None), ("Sureau noir", 24, 3, 80, 100), ("Lierre", 25, 10, 500, 1000)]
    coul = {1: fv.GREEN, 2: BLEU_NUIT, 3: ROUX}
    fig, ax = plt.subplots(figsize=(8.4, 8.6))
    ax.set_xscale("log"); ax.set_xlim(1, 2000)
    n = len(rows)
    for i, (nom, tome, f1, lc, mx) in enumerate(rows):
        y = n - i
        ax.barh(y, lc - f1, left=f1, height=0.62, color=coul.get(tome, fv.GREY_L), edgecolor="none")
        if mx:
            ax.plot([lc, mx], [y, y], color=coul.get(tome, fv.GREY), lw=1.1, ls=(0, (1.5, 2.5)))
        ax.plot([f1], [y], marker="|", ms=11, color=fv.DARK if tome in coul else fv.GREY, mew=1.4)
        ax.text(0.93, y, "%s  (t. %d)" % (nom, tome), ha="right", va="center", fontsize=9,
                color=fv.DARK if tome in coul else fv.GREY, fontweight="bold" if tome == 3 else "normal")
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
    fig.text(0.125, 0.01, "Valeurs indicatives (annexe A du chemin de fer). Épicéa : jusqu'à 300 ans en montagne (Flore forestière) ; "
             "l'âge de la première graine reste à sourcer. Le chêne en vert, le sapin en bleu nuit, l'épicéa en roux.", **fv.NOTE)
    fv.save(fig, "p36-echelle-des-vies", "graphique")


def fig_europe_refuges():
    countries = fv.geoms(os.path.join(fv.GEO, "ne_50m_admin_0_countries.geojson"))
    fig, ax = plt.subplots(figsize=(8.6, 7.6))
    X0, X1, Y0, Y1 = -12, 46, 36, 70
    ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_aspect(1 / math.cos(math.radians(53))); ax.axis("off")
    win = box(X0, Y0, X1, Y1)
    land = None
    for g in countries.values():
        try:
            c = g.buffer(0).intersection(win)
        except Exception:
            continue
        if not c.is_empty:
            land = c if land is None else land.union(c)
    fv.lignes_d_eau(ax, (X0, X1), (Y0, Y1), n=4, pas=0.22)
    fv.draw_geom(ax, land, facecolor=fv.PAPER_D, edgecolor=fv.INK, linewidth=0.5)
    lab = dict(fontsize=8.5, color=ROUX, va="center", bbox=dict(boxstyle="round,pad=0.15", facecolor=fv.PAPER, edgecolor="none", alpha=0.85))
    for (x, y, t, dx, ha) in [(38.0, 56.5, "refuge de Russie", 0, "center"), (11.0, 44.3, "Apennin", -1.4, "right"),
                              (14.2, 46.0, "Préalpes du Sud-Est", 1.6, "left"), (24.5, 47.0, "Carpates", 1.6, "left")]:
        ax.plot([x], [y], marker="o", ms=20, color=ROUX, alpha=0.85, mec="none")
        ax.text(x + dx, y + (2.0 if dx == 0 else 0), t, ha=ha, **lab)

    def arrow(p0, p1, rad):
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=%.2f" % rad,
                                     arrowstyle="-|>,head_length=6,head_width=3", color=ROUX, lw=1.7))
    arrow((36.0, 58.0), (22.0, 63.5), 0.25)    # Russie -> Scandinavie, par l'est
    arrow((22.0, 63.5), (14.5, 59.0), 0.25)
    arrow((13.5, 46.6), (9.0, 46.9), 0.1)      # Alpes d'est en ouest
    arrow((9.0, 46.9), (6.6, 46.6), 0.1)
    ax.text(27.5, 65.2, "la route du nord", fontsize=8.5, color=ROUX, style="italic", ha="center")
    ax.text(-1.0, 63.5, "sud de la Scandinavie :\nil y a 14 700 ans", fontsize=8.5, color=fv.DARK, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.2", facecolor=fv.PAPER, edgecolor="none", alpha=0.85))
    ax.text(9.4, 49.0, "est de la Suisse :\nil y a 7 500 à 6 500 ans", fontsize=8.5, color=fv.DARK, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.2", facecolor=fv.PAPER, edgecolor="none", alpha=0.85))
    ax.plot([RISOUX[0]], [RISOUX[1]], marker="*", ms=14, color=fv.RED, mec=fv.PAPER, zorder=6)
    ax.text(RISOUX[0] - 0.8, RISOUX[1] - 0.9, "le Risoux", fontsize=9, color=fv.RED, ha="right")
    ax.text(X0 + 0.5, Y0 - 0.6, "Schéma d'après les sources de la page 46 : refuges et routes simplifiés, positions approchées. "
            "Date d'arrivée dans le Jura français : à relever.", va="top", clip_on=False, **fv.NOTE)
    fv.save(fig, "p46-europe-refuges", "carte")


def fig_cinq_blocs():
    blocs = [("2013", "Démontré", "Son génome est lu", "20 milliards de lettres,\nenviron 28 000 gènes"),
             ("2022", "Démontré", "La vase des lacs\nraconte son retour", "en Scandinavie\nil y a 14 700 ans"),
             ("vers 2020", "En essai", "Les scolytes\nsuivis depuis l'espace", "les épicéas qui changent\nde couleur, vus par satellite"),
             ("en cours", "En essai", "Récolter de nouveau\nla résine", "le gemmage testé\ndans le Grand Est"),
             ("en cours", "À l'étude", "Les épidémies\nd'autrefois", "archives et vase\ndu lac de Remoray")]
    stat = {"Démontré": fv.GREEN, "En essai": ROUX, "À l'étude": fv.GREY}
    fig, ax = plt.subplots(figsize=(12.4, 3.9))
    ax.set_xlim(0, 125); ax.set_ylim(0, 39); ax.axis("off")
    for i, (an, s, titre, det) in enumerate(blocs):
        x = 1 + i * 24.8
        ax.add_patch(FancyBboxPatch((x, 2), 22.6, 35, boxstyle="round,pad=0.3,rounding_size=1.2", facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=1.0))
        ax.text(x + 11.3, 31, an, ha="center", va="center", fontsize=19 if len(an) < 6 else 14, color=fv.INK, fontweight="bold")
        ax.add_patch(FancyBboxPatch((x + 5.3, 23.6), 12, 3.4, boxstyle="round,pad=0.2,rounding_size=1.5", facecolor=stat[s], edgecolor="none"))
        ax.text(x + 11.3, 25.3, s, ha="center", va="center", fontsize=8.5, color=fv.PAPER, fontweight="bold")
        ax.text(x + 11.3, 17, titre, ha="center", va="center", fontsize=10, color=fv.DARK, fontweight="bold", linespacing=1.15)
        ax.text(x + 11.3, 7.5, det, ha="center", va="center", fontsize=8.2, color=fv.GREY, style="italic", linespacing=1.2)
    fv.save(fig, "p51-cinq-blocs", "tableau")


def fig_graphique_ign():
    fig, (ax, ins) = plt.subplots(1, 2, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.2, 1], wspace=0.45))
    vals = [22, 15]
    ax.bar([0, 1], vals, width=0.58, color=[ROUX, BLEU_NUIT], edgecolor="none")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.5, "%d millions de m³" % v, ha="center", fontsize=9.5, color=fv.DARK)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["épicéa", "sapin"], fontsize=10)
    ax.set_ylim(0, 26); ax.set_yticks([])
    ax.set_title("Bois perdu depuis 2018\n(37 millions de m³, sur 110 000 hectares)", fontsize=12, color=fv.DARK, loc="left")
    pc = [43, 39]
    ins.bar([0, 1], pc, width=0.58, color=[fv.GREY_L, ROUX])
    for i, v in enumerate(pc):
        ins.text(i, v + 1, "%d %%" % v, ha="center", fontsize=10, color=fv.DARK)
    ins.set_xticks([0, 1]); ins.set_xticklabels(["2015", "2026"], fontsize=10); ins.set_yticks([]); ins.set_ylim(0, 55)
    ins.set_title("Part de l'épicéa et du sapin\ndans le volume des conifères", fontsize=12, color=fv.DARK, loc="left")
    for a in (ax, ins):
        for sp in ("top", "right", "left"):
            a.spines[sp].set_visible(False)
    fig.text(0.125, -0.04, "Sources : notes de la page 52 (IGN, Inventaire forestier national, résultats 2026 ; bilan de la crise depuis 2018).", **fv.NOTE)
    fv.save(fig, "p52-graphique-ign", "graphique")


def _case(ax, x, y, s=0.32):
    ax.add_patch(plt.Rectangle((x, y - s / 2), s, s, facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=0.9))


def _ligne(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=fv.GREY, lw=0.7, ls=(0, (1, 2)))


def fig_fiche_mon_epicea():
    fig, ax = plt.subplots(figsize=(7.4, 10.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 147); ax.axis("off")
    ax.add_patch(plt.Rectangle((1, 1), 98, 145, facecolor="none", edgecolor=fv.INK, linewidth=1.2))
    ax.plot([1, 99], [136, 136], color=fv.INK, lw=0.8); ax.plot([1, 99], [135.2, 135.2], color=fv.INK, lw=0.4)
    ax.text(4, 141, "Mon épicéa", fontsize=22, color=fv.INK, fontweight="bold", va="center")
    ax.text(96, 141, "fiche d'observation · Le Geai, tome 3 · page 54", fontsize=7, color=fv.GREY, va="center", ha="right", style="italic")
    st = {"y": 131}

    def titre(txt):
        ax.text(4, st["y"], txt, fontsize=10, color=ROUX, fontweight="bold", va="center"); st["y"] -= 5

    def champ(label, x0=4, x1=96):
        ax.text(x0, st["y"], label, fontsize=7.4, color=fv.DARK, va="center")
        _ligne(ax, x0 + len(label) * 1.05 + 1.5, x1, st["y"] - 1.2); st["y"] -= 5

    def cases(items, cols=2, x0=4, w=46):
        for i, it in enumerate(items):
            cx = x0 + (i % cols) * w
            if i and i % cols == 0:
                st["y"] -= 4.6
            if it:
                _case(ax, cx, st["y"], 2.6)
                ax.text(cx + 3.8, st["y"], it, fontsize=7.4, color=fv.DARK, va="center")
        st["y"] -= 5.5
    titre("Où et quand")
    champ("Lieu :"); champ("Date :", 4, 48)
    ax.text(52, st["y"] + 5, "Altitude (carte ou téléphone) :", fontsize=7.4, color=fv.DARK, va="center"); _ligne(ax, 84, 93, st["y"] + 3.8)
    ax.text(94, st["y"] + 5, "m", fontsize=7.4, color=fv.DARK, va="center")
    titre("Où pousse-t-il ? (page 44)")
    cases(["seul", "en forêt mêlée", "en plantation"], cols=3, w=31)
    titre("Est-ce bien un épicéa ? — les trois gestes (pages 4-5)")
    cases(["l'aiguille : elle pique", "l'aiguille : elle roule entre les doigts",
           "le rameau nu : il râpe", "",
           "le cône : il pend", "le cône : j'en ai trouvé par terre"])
    titre("L'écorce")
    cases(["rousse", "en petites écailles"])
    titre("Ses mesures")
    champ("Hauteur, méthode du bâton :", 4, 60); ax.text(61, st["y"] + 5, "m", fontsize=7.4, color=fv.DARK, va="center")
    champ("Tour du tronc à 1,30 m du sol :", 4, 60); ax.text(61, st["y"] + 5, "cm", fontsize=7.4, color=fv.DARK, va="center")
    titre("Cônes mangés au pied (page 19)")
    cases(["écureuil", "mulot", "pic", "bec-croisé"], cols=4, w=23)
    titre("L'enquête (page 16)")
    ax.text(4, st["y"], "Au pied du tronc :", fontsize=7.4, color=fv.DARK, va="center"); st["y"] -= 4.6
    cases(["sciure rousse", "écorce tombée", "rien"], cols=3, w=31)
    ax.text(4, st["y"], "La cime :", fontsize=7.4, color=fv.DARK, va="center"); st["y"] -= 4.6
    cases(["verte", "jaune", "rousse", "grise"], cols=4, w=23)
    champ("Qui ai-je vu ?")
    hc = st["y"] - 6
    ax.add_patch(plt.Rectangle((4, 7), 92, hc, facecolor=fv.PAPER, edgecolor=fv.GREY, linewidth=0.8))
    ax.text(6, 7 + hc - 2.5, "Croquis : la silhouette, un rameau, un cône — et ce que vous ne savez pas nommer.",
            fontsize=7, color=fv.GREY, style="italic", va="center")
    ax.text(50, 3.5, "Photocopiez-moi.", fontsize=10, color=ROUX, ha="center", va="center", style="italic")
    fv.save(fig, "p54-fiche-mon-epicea", "tableau")


def fig_grille_enigme():
    fig, ax = plt.subplots(figsize=(12.4, 3.2))
    ax.set_xlim(0, 124); ax.set_ylim(0, 32); ax.axis("off")
    for i in range(12):
        cx = 7 + i * 10
        plein = i < 2
        ax.add_patch(Ellipse((cx, 13), 7.2, 11, facecolor=ROUX_L if plein else fv.PAPER, edgecolor=fv.DARK, linewidth=1.3,
                             hatch="////" if plein else None))
        ax.plot([cx], [7.4], marker="v", ms=4, color=fv.DARK)
        ax.add_patch(Wedge((cx, 16.5), 4.2, 0, 180, facecolor=fv.OCHRE_L, edgecolor=fv.DARK, linewidth=1.2))
        for k in range(-3, 4):
            ax.add_patch(Arc((cx + k * 1.1, 17.2), 1.6, 1.4, theta1=0, theta2=180, color=fv.DARK, lw=0.6))
        ax.plot([cx, cx + 0.6], [20.7, 23.5], color=fv.DARK, lw=1.4)
        ax.text(cx, 2.2, str(i + 1), ha="center", va="center", fontsize=11, color=ROUX if i == 2 else fv.GREEN, fontweight="bold")
        if i == 2:
            ax.text(cx, 12.6, "?", ha="center", va="center", fontsize=13, color=ROUX, fontweight="bold")
    ax.text(62, 29.5, "une lettre par tome — les deux premiers glands sont remplis, le troisième attend la sienne",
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
        y0 = 0.5 + (0.45 if i == 2 else 0)
        col = {0: fv.GREEN, 1: BLEU_NUIT, 2: ROUX}.get(i, fv.OCHRE_L if i == 24 else teintes[i % 4])
        txt = fv.PAPER if i in (0, 1, 2) else fv.DARK
        ax.add_patch(plt.Rectangle((x, y0), 1.1, 8.6, facecolor=col, edgecolor=fv.GREY, linewidth=0.7))
        ax.text(x + 0.55, y0 + 8.1, "HS" if i == 24 else str(i + 1), ha="center", va="center", fontsize=9, color=txt, fontweight="bold")
        ax.text(x + 0.55, y0 + 4.3, t, ha="center", va="center", fontsize=8.6, color=txt, rotation=90)
    ax.text(0.3, 10.1, "série 1 — les arbres", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 12 * 1.3, 9.9, "série 2 — les arbustes", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 24 * 1.3, 9.9, "hors-série", fontsize=9, color=fv.OCHRE, va="bottom")
    ax.text(0.3, 0.1, "Le tome 1 en vert bouteille, le tome 2 en bleu nuit, le tome 3 en roux (couleur provisoire) ; "
            "les couleurs des tomes 4 à 25 seront fixées à leur parution.", **fv.NOTE)
    fv.save(fig, "p64-les-25-dos", "graphique")


if __name__ == "__main__":
    seul = set(sys.argv[1:])
    for f in (fig_carte_trois_teintes, fig_carte_mortalite, fig_quatre_cercles, fig_echelle_des_vies, fig_europe_refuges, fig_cinq_blocs,
              fig_graphique_ign, fig_fiche_mon_epicea, fig_grille_enigme, fig_collection_dos):
        if seul and f.__name__ not in seul:
            continue
        rc = fv.TRAIT_MAIN if f in (fig_echelle_des_vies, fig_graphique_ign, fig_collection_dos) else \
            (fv.PLUME_RC if f in (fig_fiche_mon_epicea, fig_grille_enigme) else {})
        with plt.rc_context(rc):
            f()
