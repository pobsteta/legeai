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
BLEU_NUIT, BLEU_L = "#1F3352", "#c9cfd6"
JOUX = (6.0152, 46.859612)  # Sapin Président de la Joux, Supt (39), géocodeur IGN, 29 novembre 2026


def fig_carte_peuplements():
    with open(os.path.join(TOME, "donnees", "registre-peuplements-sapin.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter=";"))
    depts = {r["dept"] for r in rows}
    deps = fv.geoms(os.path.join(fv.GEO, "departements.geojson"), "code")
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    fv.france_axes(ax)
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
    ax.plot([-5.0], [42.17], marker="o", ms=4, color=BLEU_NUIT, alpha=0.75)
    ax.text(-4.75, 42.17, "un peuplement choisi pour ses graines (taille : surface)", fontsize=8.5, va="center")
    ax.add_patch(plt.Rectangle((-5.15, 41.55), 0.3, 0.3, facecolor=BLEU_L))
    ax.text(-4.75, 41.7, "département qui en compte au moins un", fontsize=8.5, va="center")
    ax.text(-5.3, 51.25, "Les %d peuplements de sapin pectiné du registre national des matériels de base (arrêté du 24 octobre 2003, "
            "annexe 2, version du 19 janvier 2026). " % len(rows) + fv.FOND, **fv.NOTE)
    fv.save(fig, "p06-07-carte-peuplements-sapin", "carte")


if __name__ == "__main__":
    fig_carte_peuplements()
