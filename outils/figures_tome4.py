# -*- coding: utf-8 -*-
"""Figures de données du tome 4 (Le Douglas), au gabarit des tomes 1 à 3 (adaptées de figures_tome3.py).

Aucune donnée nouvelle : chaque figure ne porte que ce que le texte du tome dit déjà, avec sa source.
Fond : GEO_DIR (défaut /tmp/geo) : departements.geojson (france-geojson).
"""
import math
import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures_vectorielles as fv  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, Wedge, Arc, FancyArrowPatch, Circle, FancyBboxPatch  # noqa: E402

TOME = os.path.join(fv.REPO, "tomes", "04-le-douglas")
fv.OUT = os.path.join(TOME, "images")
fv.DPI = 330
ROUX, ROUX_L = "#8A4A22", "#e2cdb9"
ORANGE, ORANGE_L = "#B85A12", "#f0d6bd"   # couleur provisoire du tome 4
BLEU_NUIT = "#1F3352"
RIBEAUVILLE = (7.3190, 48.1950)   # commune de Ribeauvillé (68), position de la commune, pas de l'arbre
RENAISON = (3.9240, 46.0500)      # commune de Renaison (42)


def fig_quatre_cercles():
    fig, ax = plt.subplots(figsize=(8.6, 6.45))
    ax.set_xlim(-70, 70); ax.set_ylim(-52.5, 52.5); ax.set_aspect(1); ax.axis("off")
    # fond : une futaie de douglas vue du ciel (image générée SyEmcSwUb8), éclaircie pour que le schéma reste lisible
    import numpy as np
    from PIL import Image
    import matplotlib.patheffects as pe
    fond = np.asarray(Image.open(os.path.join(fv.OUT, "p30-futaie-vue-du-ciel_SyEmcSwUb8.jpg")).convert("RGB")).astype(float)
    papier = np.array([244, 236, 216], dtype=float)
    ax.imshow((0.62 * fond + 0.38 * papier).astype("uint8"), extent=(-70, 70, -52.5, 52.5), zorder=0)
    halo = [pe.Stroke(linewidth=5.5, foreground=fv.PAPER), pe.Normal()]
    for r, ls, lw in ((46, (0, (1, 2.2)), 3.0), (33, (0, (4, 3)), 2.0), (20, "-", 2.2), (7, "-", 2.4)):
        ax.add_patch(Circle((0, 0), r, facecolor="none", edgecolor=fv.PAPER, lw=lw + 3.2, zorder=2.5))
        ax.add_patch(Circle((0, 0), r, facecolor="none", edgecolor=fv.RED if r == 46 else fv.INK, lw=lw, ls=ls, zorder=3))
    ax.plot([0], [0], marker="*", ms=20, color=ORANGE, mec=fv.INK, mew=0.8, zorder=4)
    st = dict(ha="center", va="center", fontsize=10, color=fv.INK, zorder=5,
              bbox=dict(boxstyle="round,pad=0.35", facecolor=fv.PAPER, edgecolor=fv.INK, linewidth=0.6, alpha=0.96))
    ax.text(0, -7, "1 · tomber : sous l'arbre", **st)
    ax.text(0, 20, "2 · le vent : moins de cent mètres", **st)
    ax.text(0, -33, "3 · les bêtes : vide, ou presque", **dict(st, style="italic"))
    ax.text(0, 46, "4 · le bateau : 1827, d'un continent à l'autre", **dict(st, color=fv.RED, fontweight="bold"))
    for p0, p1 in (((46, 0), (68, 12)),):
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=-0.2", arrowstyle="-|>,head_length=7,head_width=3.4", color=fv.RED, lw=2.2, zorder=4))
    ax.text(-68, -50.5, "Schéma sans échelle. La route du navire n'est pas tracée : elle reste à sourcer.", va="bottom",
            bbox=dict(boxstyle="round,pad=0.3", facecolor=fv.PAPER, edgecolor="none", alpha=0.92), **fv.NOTE)
    fv.save(fig, "p30-quatre-cercles", "carte")


def fig_cinq_blocs():
    blocs = [("2015", "Démontré", "Trois lignées,\nlues dans l'ADN", "côte, Rocheuses,\nMexique"),
             ("2015", "Démontré", "Un passager\nidentifié", "la cécidomyie\ndes aiguilles"),
             ("2017", "Démontré", "Son génome\nest lu", "seize milliards\nde lettres"),
             ("2021", "En essai", "Des vergers pour\nle climat de 2050", "premières graines\nvers 2035"),
             ("2023", "À l'étude", "Le « réseau »\ndes champignons", "remis en question,\ndiscussion ouverte")]
    stat = {"Démontré": fv.GREEN, "En essai": ORANGE, "À l'étude": fv.GREY}
    fig, ax = plt.subplots(figsize=(12.4, 3.9))
    ax.set_xlim(0, 125); ax.set_ylim(0, 39); ax.axis("off")
    for i, (an, s, titre, det) in enumerate(blocs):
        x = 1 + i * 24.8
        ax.add_patch(FancyBboxPatch((x, 2), 22.6, 35, boxstyle="round,pad=0.3,rounding_size=1.2", facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=1.0))
        ax.text(x + 11.3, 31, an, ha="center", va="center", fontsize=19, color=fv.INK, fontweight="bold")
        ax.add_patch(FancyBboxPatch((x + 5.3, 23.6), 12, 3.4, boxstyle="round,pad=0.2,rounding_size=1.5", facecolor=stat[s], edgecolor="none"))
        ax.text(x + 11.3, 25.3, s, ha="center", va="center", fontsize=8.5, color=fv.PAPER, fontweight="bold")
        ax.text(x + 11.3, 17, titre, ha="center", va="center", fontsize=10, color=fv.DARK, fontweight="bold", linespacing=1.15)
        ax.text(x + 11.3, 7.5, det, ha="center", va="center", fontsize=8.2, color=fv.GREY, style="italic", linespacing=1.2)
    fv.save(fig, "p51-cinq-blocs", "tableau")


def fig_graphique_ign():
    fig, axs = plt.subplots(1, 3, figsize=(11.2, 4.8), gridspec_kw=dict(width_ratios=[1, 1, 1], wspace=0.5))
    for ax, vals, unite, titre in ((axs[0], [404, 443], "%d 000 ha", "Surface où il domine"),
                                   (axs[1], [123, 135], "%d millions de m³", "Bois sur pied")):
        ax.bar([0, 1], vals, width=0.58, color=[ORANGE_L, ORANGE], edgecolor="none")
        for i, v in enumerate(vals):
            ax.text(i, v * 1.02, unite % v, ha="center", fontsize=9, color=fv.DARK)
        ax.set_xticks([0, 1]); ax.set_xticklabels(["2013-2017", "2019-2023"], fontsize=9.5)
        ax.set_ylim(0, max(vals) * 1.18); ax.set_yticks([]); ax.set_title(titre, fontsize=12, color=fv.DARK, loc="left")
    ax = axs[2]
    for i in (0, 1):
        ax.add_patch(plt.Rectangle((i - 0.29, 0), 0.58, 1, facecolor="none", edgecolor=fv.GREY, linewidth=0.9, ls=(0, (3, 3))))
        ax.text(i, 0.5, "?", ha="center", va="center", fontsize=22, color=fv.GREY)
    ax.set_xlim(-0.6, 1.6); ax.set_ylim(0, 1.18)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["mortalité", "arbres altérés"], fontsize=9.5); ax.set_yticks([])
    ax.set_title("À relever (inventaire 2026)", fontsize=12, color=fv.GREY, loc="left")
    for a in axs:
        for sp in ("top", "right", "left"):
            a.spines[sp].set_visible(False)
    fig.text(0.125, -0.04, "Sources : notes de la page 52 (ministère de l'Agriculture, fiches de 2019 et de 2025, d'après l'IGN). Les deux colonnes de droite attendent leurs chiffres.", **fv.NOTE)
    fv.save(fig, "p52-graphique-ign", "graphique")


def fig_carte_douglas_a_voir():
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    fv.france_axes(ax)
    for code, g in deps.items():
        if code.startswith("97"):
            continue
        fv.draw_geom(ax, g, facecolor=ORANGE_L if code in ("68", "42") else fv.PAPER_D, edgecolor=fv.PAPER, linewidth=0.4)
    lab = dict(fontsize=9, va="center", bbox=dict(boxstyle="round,pad=0.2", facecolor=fv.PAPER, edgecolor="none", alpha=0.9))
    ax.plot([RIBEAUVILLE[0]], [RIBEAUVILLE[1]], marker="*", ms=18, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=5)
    ax.text(RIBEAUVILLE[0] - 0.3, RIBEAUVILLE[1] + 0.45, "Ribeauvillé : 60,50 m en 2013\n(le douglas de ce livre)", color=fv.RED, ha="right", **lab)
    ax.plot([RENAISON[0]], [RENAISON[1]], marker="o", ms=9, color=ORANGE, mec=fv.INK, mew=0.8, zorder=5)
    ax.text(RENAISON[0] - 0.3, RENAISON[1] - 0.05, "Renaison : 66,60 m\n(plantés en 1892)", color=fv.DARK, ha="right", **lab)
    note = ("Positions des communes, non des arbres. Le premier douglas de France (Bretagne, 1842) et les plantations de 1872 (Beaujolais) "
            "ne sont pas placés : leur lieu reste à retrouver. " + fv.FOND)
    ax.text(-5.0, 41.25, "\n".join(textwrap.wrap(note, 118)), va="top", **fv.NOTE)
    fv.save(fig, "p58-carte-douglas-a-voir", "carte")


def fig_echelle_des_vies():
    rows = [("Chêne pédonculé / sessile", 1, 20, 800, 1000), ("Sapin pectiné", 2, 30, 500, 600), ("Épicéa commun", 3, 30, 300, None),
            ("Douglas", 4, 13, 500, 1400), ("Pin sylvestre", 5, 15, 400, 600), ("Chêne pubescent", 6, 30, 500, None),
            ("Charme", 7, 20, 200, 300), ("Hêtre", 8, 40, 300, 500), ("Frêne", 9, 20, 250, 300),
            ("Châtaignier", 10, 20, 1000, 1500), ("Chêne vert", 11, 15, 500, 1000), ("Pin maritime", 12, 10, 300, None),
            ("Fusain", 13, 5, 100, None), ("Houx", 14, 10, 300, 500), ("Noisetier", 15, 5, 80, None),
            ("Cornouiller sanguin", 16, 5, 80, None), ("Buis", 17, 10, 600, None), ("Prunellier", 18, 5, 100, None),
            ("Genêt à balais", 19, 2, 15, 25), ("Aubépine monogyne", 20, 10, 500, 700), ("Troène", 21, 5, 100, None),
            ("Bourdaine", 22, 5, 60, None), ("Églantier", 23, 3, 100, None), ("Sureau noir", 24, 3, 80, 100), ("Lierre", 25, 10, 500, 1000)]
    coul = {1: fv.GREEN, 2: BLEU_NUIT, 3: ROUX, 4: ORANGE}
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
                color=fv.DARK if tome in coul else fv.GREY, fontweight="bold" if tome == 4 else "normal")
    yd = n - 3
    ax.plot([184], [yd], marker="v", ms=9, color=fv.RED, mec=fv.PAPER, zorder=6)
    ax.text(184, yd + 0.62, "ici : le premier, planté en 1842", fontsize=7.6, color=fv.RED, ha="center", va="bottom")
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
    fig.text(0.125, 0.01, "Valeurs indicatives. Douglas : là-bas, plus de cinq cents ans, parfois plus de mille, record d'un peu plus de 1 400 ans ; "
             "ici, le premier a été planté en 1842 (sources de la page 36). Chêne en vert, sapin en bleu nuit, épicéa en roux, douglas en orange.", **fv.NOTE)
    fv.save(fig, "p36-echelle-des-vies", "graphique")



def _case(ax, x, y, s=0.32):
    ax.add_patch(plt.Rectangle((x, y - s / 2), s, s, facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=0.9))


def _ligne(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=fv.GREY, lw=0.7, ls=(0, (1, 2)))


def fig_fiche_mon_douglas():
    fig, ax = plt.subplots(figsize=(7.4, 10.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 147); ax.axis("off")
    ax.add_patch(plt.Rectangle((1, 1), 98, 145, facecolor="none", edgecolor=fv.INK, linewidth=1.2))
    ax.plot([1, 99], [136, 136], color=fv.INK, lw=0.8); ax.plot([1, 99], [135.2, 135.2], color=fv.INK, lw=0.4)
    ax.text(4, 141, "Mon douglas", fontsize=22, color=fv.INK, fontweight="bold", va="center")
    ax.text(96, 141, "fiche d'observation · Le Geai, tome 4 · page 54", fontsize=7, color=fv.GREY, va="center", ha="right", style="italic")
    st = {"y": 131}

    def titre(txt):
        ax.text(4, st["y"], txt, fontsize=10, color=ORANGE, fontweight="bold", va="center"); st["y"] -= 5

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
    titre("Est-ce bien un douglas ? — les trois gestes (pages 4-5)")
    cases(["le bourgeon : pointu, sec", "l'aiguille : molle, elle sent l'agrume",
           "le cône : il pend", "le cône : il tire la langue"])
    titre("L'écorce")
    cases(["lisse, à cloques de résine", "épaisse, en liège, crevassée"])
    titre("Ses mesures")
    champ("Hauteur, méthode du bâton :", 4, 60); ax.text(61, st["y"] + 5, "m", fontsize=7.4, color=fv.DARK, va="center")
    champ("Tour du tronc à 1,30 m du sol :", 4, 60); ax.text(61, st["y"] + 5, "cm", fontsize=7.4, color=fv.DARK, va="center")
    titre("Âge, compté sur une souche voisine (page 25)")
    champ("Nombre de cernes :", 4, 60)
    titre("Le dossier du Jacques")
    ax.text(4, st["y"], "Aiguilles à galles au bout des rameaux bas (page 11) :", fontsize=7.4, color=fv.DARK, va="center"); st["y"] -= 4.6
    cases(["oui", "non"], cols=3, w=31)
    ax.text(4, st["y"], "Semis au pied, champignons en automne (photo, pas de cueillette) :", fontsize=7.4, color=fv.DARK, va="center"); st["y"] -= 4.6
    cases(["semis", "pas de semis", "champignons", "aucun"], cols=4, w=23)
    champ("Qui ai-je vu ?")
    hc = st["y"] - 6
    ax.add_patch(plt.Rectangle((4, 7), 92, hc, facecolor=fv.PAPER, edgecolor=fv.GREY, linewidth=0.8))
    ax.text(6, 7 + hc - 2.5, "Croquis : la silhouette, un bourgeon, un cône — et une bractée collée ici.",
            fontsize=7, color=fv.GREY, style="italic", va="center")
    ax.text(50, 3.5, "Photocopiez-moi.", fontsize=10, color=ORANGE, ha="center", va="center", style="italic")
    fv.save(fig, "p54-fiche-mon-douglas", "tableau")



def fig_grille_enigme():
    fig, ax = plt.subplots(figsize=(12.4, 3.2))
    ax.set_xlim(0, 124); ax.set_ylim(0, 32); ax.axis("off")
    for i in range(12):
        cx = 7 + i * 10
        plein = i < 3
        ax.add_patch(Ellipse((cx, 13), 7.2, 11, facecolor=ROUX_L if plein else fv.PAPER, edgecolor=fv.DARK, linewidth=1.3,
                             hatch="////" if plein else None))
        ax.plot([cx], [7.4], marker="v", ms=4, color=fv.DARK)
        ax.add_patch(Wedge((cx, 16.5), 4.2, 0, 180, facecolor=fv.OCHRE_L, edgecolor=fv.DARK, linewidth=1.2))
        for k in range(-3, 4):
            ax.add_patch(Arc((cx + k * 1.1, 17.2), 1.6, 1.4, theta1=0, theta2=180, color=fv.DARK, lw=0.6))
        ax.plot([cx, cx + 0.6], [20.7, 23.5], color=fv.DARK, lw=1.4)
        ax.text(cx, 2.2, str(i + 1), ha="center", va="center", fontsize=11, color=ORANGE if i == 3 else fv.GREEN, fontweight="bold")
        if i == 3:
            ax.text(cx, 12.6, "?", ha="center", va="center", fontsize=13, color=ORANGE, fontweight="bold")
    ax.text(62, 29.5, "une lettre par tome — les trois premiers glands sont remplis, le quatrième attend la sienne",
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
        y0 = 0.5 + (0.45 if i == 3 else 0)
        col = {0: fv.GREEN, 1: BLEU_NUIT, 2: ROUX, 3: ORANGE}.get(i, fv.OCHRE_L if i == 24 else teintes[i % 4])
        txt = fv.PAPER if i in (0, 1, 2, 3) else fv.DARK
        ax.add_patch(plt.Rectangle((x, y0), 1.1, 8.6, facecolor=col, edgecolor=fv.GREY, linewidth=0.7))
        ax.text(x + 0.55, y0 + 8.1, "HS" if i == 24 else str(i + 1), ha="center", va="center", fontsize=9, color=txt, fontweight="bold")
        ax.text(x + 0.55, y0 + 4.3, t, ha="center", va="center", fontsize=8.6, color=txt, rotation=90)
    ax.text(0.3, 10.1, "série 1 — les arbres", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 12 * 1.3, 9.9, "série 2 — les arbustes", fontsize=9, color=fv.GREY, va="bottom")
    ax.text(0.3 + 24 * 1.3, 9.9, "hors-série", fontsize=9, color=fv.OCHRE, va="bottom")
    ax.text(0.3, 0.1, "Le tome 1 en vert bouteille, le tome 2 en bleu nuit, le tome 3 en roux, le tome 4 en orange (couleur provisoire) ; "
            "les couleurs des tomes 5 à 25 seront fixées à leur parution.", **fv.NOTE)
    fv.save(fig, "p64-les-25-dos", "graphique")




def fig_carte_cinq_regions():
    """Pages 6-7 : les régions nommées par la fiche du ministère (source [3]) ; des noms, aucune surface."""
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    fv.france_axes(ax)
    for code, g in deps.items():
        if not code.startswith("97"):
            fv.draw_geom(ax, g, facecolor=fv.PAPER_D, edgecolor=fv.PAPER, linewidth=0.4)
    lab = dict(fontsize=10, color=fv.DARK, va="center", ha="center", fontweight="bold",
               bbox=dict(boxstyle="round,pad=0.25", facecolor=ORANGE_L, edgecolor=ORANGE, linewidth=0.8, alpha=0.95))
    for x, y, t in ((-2.9, 48.15, "Bretagne"), (0.1, 49.0, "Normandie"), (4.0, 47.15, "Morvan"), (2.8, 45.4, "Massif central"), (6.3, 48.75, "Vosges")):
        ax.text(x, y, t, **lab)
    ax.plot([RIBEAUVILLE[0]], [RIBEAUVILLE[1]], marker="*", ms=17, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=5)
    ax.text(RIBEAUVILLE[0] - 0.1, RIBEAUVILLE[1] - 0.5, "Ribeauvillé", fontsize=9, color=fv.RED, ha="center")
    note = ("Des noms, pas des surfaces : ce sont les régions que cite la fiche du ministère de l'Agriculture (pages 6-7). "
            "À remplacer par la carte de l'inventaire forestier. " + fv.FOND)
    ax.text(-5.0, 41.25, "\n".join(textwrap.wrap(note, 118)), va="top", **fv.NOTE)
    fv.save(fig, "p06-07-carte-cinq-regions", "carte")


def fig_amerique_retour():
    """Page 46 : schéma du retour après les glaces, d'après le seul texte de la page (source [10], lue en résumé)."""
    from shapely.geometry import box
    countries = fv.geoms(os.path.join(fv.GEO, "ne_50m_admin_0_countries.geojson"))
    X0, X1, Y0, Y1 = -140, -108, 38, 60
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_aspect(1 / math.cos(math.radians(49))); ax.axis("off")
    win = box(X0, Y0, X1, Y1); land = None
    for g in countries.values():
        try:
            c = g.buffer(0).intersection(win)
        except Exception:
            continue
        if not c.is_empty:
            land = c if land is None else land.union(c)
    fv.lignes_d_eau(ax, (X0, X1), (Y0, Y1), n=4, pas=0.22)
    fv.draw_geom(ax, land, facecolor=fv.PAPER_D, edgecolor=fv.INK, linewidth=0.5)
    fv.draw_geom(ax, land.intersection(box(X0, 48.6, X1, Y1)), facecolor="#dfe6ea", edgecolor=fv.GREY, linewidth=0.4)
    lab = dict(va="center", ha="center", bbox=dict(boxstyle="round,pad=0.2", facecolor=fv.PAPER, edgecolor="none", alpha=0.9))
    ax.text(-122, 56.0, "les glaces", color=fv.GREY, fontsize=13, style="italic", **lab)
    ax.plot([-122.6], [44.3], marker="o", ms=22, color=ORANGE, alpha=0.85, mec="none")
    ax.text(-116.6, 44.3, "le refuge,\nau sud des glaces", color=ORANGE, fontsize=9, **lab)
    ax.add_patch(FancyArrowPatch((-122.8, 45.6), (-125.3, 52.6), connectionstyle="arc3,rad=-0.15",
                                 arrowstyle="-|>,head_length=7,head_width=3.4", color=ORANGE, lw=2.2, zorder=5))
    ax.text(-132.5, 50.4, "le retour, à la fonte :\nvers la Colombie-Britannique", color=fv.DARK, fontsize=9, **lab)
    ax.text(-118.8, 47.4, "État de Washington", color=fv.DARK, fontsize=9, **lab)
    ax.text(-120.5, 42.4, "Oregon", color=fv.DARK, fontsize=9, **lab)
    ax.text(X0 + 0.5, Y0 - 0.5, "Schéma d'après le texte de la page 46 : la limite des glaces et le refuge sont placés à la main, positions approchées.\n"
            "À redessiner d'après l'article d'origine.", va="top", clip_on=False, **fv.NOTE)
    fv.save(fig, "p46-amerique-retour", "carte")


def fig_part_france():
    fig, ax = plt.subplots(figsize=(10.5, 2.9))
    ax.barh([0], [420], color=ORANGE, edgecolor="none", height=0.55)
    ax.barh([0], [410], left=[420], color=ORANGE_L, edgecolor="none", height=0.55)
    ax.text(210, 0, "France : 420 000 ha", ha="center", va="center", fontsize=12, color=fv.PAPER, fontweight="bold")
    ax.text(625, 0, "reste de l'Europe : 410 000 ha", ha="center", va="center", fontsize=12, color=fv.DARK)
    ax.set_xlim(0, 830); ax.set_ylim(-0.6, 0.75); ax.axis("off")
    ax.text(0, 0.52, "Les douglas d'Europe en 2021 : 830 000 hectares", fontsize=13, color=fv.DARK)
    fig.text(0.125, 0.02, "Source : note de la page 47 (INRAE, 2022).", **fv.NOTE)
    fv.save(fig, "p47-part-de-la-france", "graphique")


def fig_carte_ign_volume():
    """Page 47 : le volume de douglas sur pied par région (IGN, tableaux standards, campagnes 2013-2017,
    « volume par essence », 13 régions administratives ; valeurs ± demi-intervalle à 95 %).
    n.s. = résultat non significatif ; PACA et Corse : pas de ligne « douglas » dans le tableau.
    La somme des régions chiffrées fait 119 Mm³ ; le total national de la même période est 123 Mm³ (page 47)."""
    import matplotlib.colors as mc
    regs = fv.geoms(os.path.join(fv.GEO, "regions.geojson"), "code")
    V = {"27": (21, 6), "28": (6, 3), "44": (10, 4), "52": (3, 2), "53": (4, 2), "75": (22, 6), "76": (15, 6), "84": (38, 9)}
    NS = {"11", "24", "32"}
    POS = {"27": (4.7, 47.2), "28": (0.1, 49.05), "44": (5.6, 48.75), "52": (-0.8, 47.45), "53": (-2.9, 48.15), "75": (0.2, 45.2),
           "76": (2.1, 43.75), "84": (4.6, 45.45), "11": (2.5, 48.72), "24": (1.7, 47.5), "32": (2.8, 49.95), "93": (6.2, 43.95), "94": (9.1, 42.15)}
    cmap = mc.LinearSegmentedColormap.from_list("o", ["#f6e3cf", ORANGE, "#6f3508"])
    fig, ax = plt.subplots(figsize=(7.6, 7.6))
    fv.france_axes(ax)
    for code, g in regs.items():
        if code not in POS:
            continue
        if code in V:
            fc = cmap(0.08 + 0.92 * V[code][0] / 38.0)
            fv.draw_geom(ax, g, facecolor=fc, edgecolor=fv.PAPER, linewidth=1.0)
        else:
            fv.draw_geom(ax, g, facecolor=fv.PAPER_D, edgecolor=fv.PAPER, linewidth=1.0)
        x, y = POS[code]
        if code in V:
            v, e = V[code]
            ax.text(x, y, "%d" % v, ha="center", va="center", fontsize=17, fontweight="bold",
                    color=fv.PAPER if v >= 15 else fv.DARK, zorder=6)
            ax.text(x, y - 0.42, "± %d" % e, ha="center", va="center", fontsize=8.5,
                    color=fv.PAPER if v >= 15 else fv.DARK, zorder=6)
        else:
            ax.text(x, y, "n.s." if code in NS else "—", ha="center", va="center", fontsize=9, color=fv.DARK, style="italic", zorder=6)
    ax.plot([RIBEAUVILLE[0]], [RIBEAUVILLE[1]], marker="*", ms=15, color=fv.RED, mec=fv.PAPER, mew=0.8, zorder=7)
    ax.text(-5.0, 51.0, "Le douglas sur pied, par région", fontsize=14, color=fv.DARK, fontweight="bold", va="top")
    ax.text(-5.0, 50.5, "en millions de mètres cubes", fontsize=11, color=fv.DARK, va="top")
    note = ("Source : IGN, inventaire forestier, tableaux standards, campagnes 2013 à 2017, volume par essence. "
            "« ± » : la valeur vraie est dans cet intervalle 95 fois sur 100. n.s. : résultat non significatif. "
            "— : pas de ligne « douglas » dans le tableau. Étoile : Ribeauvillé. " + fv.FOND)
    ax.text(-5.0, 41.25, "\n".join(textwrap.wrap(note, 118)), va="top", **fv.NOTE)
    fv.save(fig, "p47-carte-ign-volume", "carte")


def fig_quatre_etiquettes():
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.set_xlim(0, 105); ax.set_ylim(0, 44); ax.axis("off")
    cartes = [("sapin de Douglas", "ce n'est pas un sapin"), ("pin d'Oregon", "ce n'est pas un pin"),
              ("Pseudotsuga", "« fausse pruche » :\nce n'est pas une pruche"), ("un douglas", "un nom d'homme,\navec une minuscule")]
    for i, (nom, dit) in enumerate(cartes):
        x = 2 + (i % 2) * 52; y = 24 - (i // 2) * 21
        ax.add_patch(FancyBboxPatch((x, y), 48, 17, boxstyle="round,pad=0.3,rounding_size=1.5", facecolor=fv.PAPER, edgecolor=fv.DARK, linewidth=1.0))
        ax.add_patch(Circle((x + 3.5, y + 8.5), 1.1, facecolor="none", edgecolor=fv.DARK, linewidth=0.9))
        ax.text(x + 26, y + 11.5, nom, ha="center", va="center", fontsize=15, color=ORANGE if i == 3 else fv.INK, fontweight="bold", style="italic" if i == 2 else "normal")
        ax.text(x + 26, y + 5, dit, ha="center", va="center", fontsize=9.5, color=fv.GREY, style="italic", linespacing=1.15)
    fv.save(fig, "p50-quatre-etiquettes", "tableau")


def fig_morvan_trois_dates():
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    vals = [5, 40, 75]
    ax.bar([0, 1, 2], vals, width=0.58, color=[ORANGE_L, "#dc9a5e", ORANGE], edgecolor="none")
    for i, v in enumerate(vals):
        ax.text(i, v + 2, "%d %%" % v, ha="center", fontsize=12, color=fv.DARK)
    ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["1905", "1988", "aujourd'hui"], fontsize=11)
    ax.set_ylim(0, 100); ax.set_yticks([])
    ax.set_title("La part des résineux dans la forêt du Morvan", fontsize=13, color=fv.DARK, loc="left")
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    fig.text(0.125, -0.03, "Source : note de la page 53 (INRAE, 2022). Résineux : surtout du douglas.", **fv.NOTE)
    fv.save(fig, "p53-morvan-trois-dates", "graphique")


if __name__ == "__main__":
    seul = set(sys.argv[1:])
    for f in (fig_quatre_cercles, fig_echelle_des_vies, fig_cinq_blocs, fig_graphique_ign, fig_fiche_mon_douglas,
              fig_grille_enigme, fig_carte_douglas_a_voir, fig_collection_dos,
              fig_carte_cinq_regions, fig_amerique_retour, fig_part_france, fig_carte_ign_volume, fig_quatre_etiquettes, fig_morvan_trois_dates):
        if seul and f.__name__ not in seul:
            continue
        rc = fv.TRAIT_MAIN if f in (fig_echelle_des_vies, fig_graphique_ign, fig_collection_dos, fig_part_france, fig_morvan_trois_dates) else \
            (fv.PLUME_RC if f in (fig_fiche_mon_douglas, fig_grille_enigme) else {})
        with plt.rc_context(rc):
            f()
