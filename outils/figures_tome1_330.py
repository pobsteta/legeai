import sys, runpy
sys.path.insert(0, "outils")
import figures_vectorielles as fv
fv.DPI = 330
import matplotlib.pyplot as plt
def faire(f, rc=None):
    with plt.rc_context(rc or {}):
        f()
faire(fv.fig_carte_deux_chenes); faire(fv.fig_echelle_des_vies, fv.TRAIT_MAIN); faire(fv.fig_europe)
faire(fv.fig_france_trois_chenes); faire(fv.fig_toponymes); faire(fv.fig_chromosomes, fv.TRAIT_MAIN)
faire(fv.fig_graphique_ign, fv.TRAIT_MAIN); faire(fv.fig_petits_bois); faire(fv.fig_fiche_mon_chene, fv.PLUME_RC)
faire(fv.fig_grille_enigme, fv.PLUME_RC); faire(fv.fig_chenes_a_visiter); faire(fv.fig_collection_dos, fv.TRAIT_MAIN)
