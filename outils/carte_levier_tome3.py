# -*- coding: utf-8 -*-
"""Tome 3, p. 58 — feuille de positions « à la manière de Cassini » : les arbres remarquables de Levier.

Données : tomes/03-l-epicea/donnees/ign-geocodage.json (géocodeur de la Géoplateforme, IGN).
Les contours de forêt ne sont pas figurés : ils n'ont pas pu être téléchargés (data.geopf.fr hors de portée
de la session du 3 décembre 2026). Sortie : SVG, puis PNG et PDF par rsvg-convert.
"""
import json, math
from pathlib import Path
R = Path(__file__).resolve().parent.parent
T = R / "tomes/03-l-epicea"
D = json.loads((T / "donnees/ign-geocodage.json").read_text(encoding="utf-8"))
W_, E_, S_, N_ = 5.975, 6.205, 46.872, 46.992
LAT0 = (S_ + N_) / 2
KX = 111.32 * math.cos(math.radians(LAT0)); KY = 110.57      # km par degré
MM = 8.6                                                      # 1 km = 8,6 mm
M = 16                                                        # marge
Wm = (E_ - W_) * KX * MM; Hm = (N_ - S_) * KY * MM
W = Wm + 2 * M; H = Hm + 2 * M + 10
def P(lon, lat): return M + (lon - W_) * KX * MM, M + (N_ - lat) * KY * MM
SEP = "#5a3d24"; PAP = "#f3e9d2"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.1f}mm" height="{H:.1f}mm" viewBox="0 0 {W:.1f} {H:.1f}">',
     f'<rect width="100%" height="100%" fill="{PAP}"/>',
     '<defs><radialGradient id="t" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#f3e9d2" stop-opacity="0"/><stop offset="100%" stop-color="#c9b48a" stop-opacity=".55"/></radialGradient></defs>',
     '<rect width="100%" height="100%" fill="url(#t)"/>',
     f'<g fill="none" stroke="{SEP}"><rect x="{M-5}" y="{M-5}" width="{Wm+10:.1f}" height="{Hm+10:.1f}" stroke-width="1.1"/><rect x="{M-2.6}" y="{M-2.6}" width="{Wm+5.2:.1f}" height="{Hm+5.2:.1f}" stroke-width=".35"/><rect x="{M}" y="{M}" width="{Wm:.1f}" height="{Hm:.1f}" stroke-width=".35"/></g>']
# bordure graduée : un trait par kilomètre
g = []
k = 0
while k * MM <= Wm:
    x = M + k * MM
    g.append(f'<path d="M{x:.2f} {M-2.6}V{M} M{x:.2f} {M+Hm:.2f}v2.6"/>'); k += 1
k = 0
while k * MM <= Hm:
    y = M + k * MM
    g.append(f'<path d="M{M-2.6} {y:.2f}H{M} M{M+Wm:.2f} {y:.2f}h2.6"/>'); k += 1
o.append(f'<g stroke="{SEP}" stroke-width=".3">' + "".join(g) + '</g>')
F = 'font-family="Lora, Caladea, serif"'
# forêts : le nom seul, à la position donnée par l'IGN
for f in D["forets"][:1]:
    x, y = P(f["lon"], f["lat"])
    o.append(f'<text x="{x:.1f}" y="{y+9:.1f}" {F} font-size="4.2" font-style="italic" letter-spacing="1.4" fill="{SEP}" opacity=".55" text-anchor="middle">FORÊT DE LEVIER</text>')
# villages : un cercle, un clocher, le nom
for v in D["lieux"]:
    x, y = P(v["lon"], v["lat"])
    big = v["nom"] == "Levier"
    r = 1.5 if big else 1.0
    o.append(f'<g stroke="{SEP}" stroke-width=".35" fill="{PAP}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/><path d="M{x:.1f} {y-r:.1f}v-3.2 M{x-1.1:.1f} {y-r-2.2:.1f}h2.2" fill="none"/></g>')
    gauche = v["nom"] in ("Chapelle-d'Huin", "Gevresin", "Villeneuve-d'Amont", "Villers-sous-Chalamont")
    o.append(f'<text x="{x+(-2.6 if gauche else 2.6):.1f}" y="{y+1.2:.1f}" {F} font-size="{4.6 if big else 3.5}" text-anchor="{"end" if gauche else "start"}" {"font-weight=\'600\' letter-spacing=\'.6\'" if big else "font-style=\'italic\'"} fill="{SEP}">{v["nom"].upper() if big else v["nom"]}</text>')
# arbres : un conifère, rouge sombre pour l'épicéa, sépia pour le sapin
def arbre(x, y, c, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{c}" stroke-width=".4" fill="{c}" fill-opacity=".25">'
            '<path d="M0 -9 L2.2 -5.4 H1 L3 -2.4 H1.3 L3.6 .8 H-3.6 L-1.3 -2.4 H-3 L-1 -5.4 H-2.2 Z"/><path d="M0 .8 V3" fill="none"/></g>')
LBL = {"Épicéas du Roi de Rome": (5, -4, "start"), "Sapin Président": (4.5, 2.5, "start"), "Sapin Président de Levier": (0, -14.5, "middle")}
for a in D["arbres"]:
    x, y = P(a["lon"], a["lat"])
    ep = a["essence"] == "épicéa"; c = "#8A2A1E" if ep else SEP
    o.append(arbre(x, y, c, 1.25 if ep else 1.0))
    dx, dy, an = LBL[a["nom"]]
    o.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" {F} font-size="{4.1 if ep else 3.5}" font-weight="600" fill="{c}" text-anchor="{an}">{a["nom"]}</text>')
    o.append(f'<text x="{x+dx:.1f}" y="{y+dy+3.6:.1f}" {F} font-size="2.8" font-style="italic" fill="{c}" text-anchor="{an}">{"plantés en 1811 · " if ep else ""}{a["commune"]}</text>')
# rose des vents
cx, cy = M + Wm - 15, M + 17
o.append(f'<g transform="translate({cx:.1f} {cy:.1f})" stroke="{SEP}" stroke-width=".3" fill="{SEP}"><circle r="7.5" fill="none"/><circle r="5.2" fill="none" stroke-width=".2"/>'
         '<path d="M0 -11 L1.5 0 L0 11 L-1.5 0 Z" fill-opacity=".85"/><path d="M-11 0 L0 -1.5 L11 0 L0 1.5 Z" fill="none"/>'
         f'<text y="-12.5" {F} font-size="4" text-anchor="middle" stroke="none">N</text></g>')
# cartouche
CX, CY = M + Wm - 78, M + Hm - 26
o.append(f'<g><rect x="{CX}" y="{CY}" width="74" height="22" fill="{PAP}" stroke="{SEP}" stroke-width=".5"/><rect x="{CX+1.2}" y="{CY+1.2}" width="71.6" height="19.6" fill="none" stroke="{SEP}" stroke-width=".2"/>'
         f'<text x="{CX+37}" y="{CY+8}" {F} font-size="4.6" font-weight="600" letter-spacing=".8" fill="{SEP}" text-anchor="middle">LES ARBRES DE LEVIER</text>'
         f'<text x="{CX+37}" y="{CY+13}" {F} font-size="3.1" font-style="italic" fill="{SEP}" text-anchor="middle">épicéas du Roi de Rome &amp; sapins présidents</text>'
         f'<text x="{CX+37}" y="{CY+17.6}" {F} font-size="2.5" fill="{SEP}" text-anchor="middle">Doubs — premier plateau du Jura</text></g>')
# échelle
ex, ey = M + 6, M + Hm - 7
o.append(f'<g stroke="{SEP}" stroke-width=".35" fill="{SEP}">' + "".join(f'<rect x="{ex+i*MM:.2f}" y="{ey}" width="{MM}" height="1.3" fill-opacity="{0.9 if i%2==0 else 0}"/>' for i in range(5))
         + f'<text x="{ex}" y="{ey-1.5}" {F} font-size="2.6" stroke="none">0</text><text x="{ex+5*MM:.1f}" y="{ey-1.5}" {F} font-size="2.6" stroke="none" text-anchor="middle">5 km</text></g>')
o.append(f'<text x="{W/2:.1f}" y="{H-6:.1f}" {F} font-size="2.6" font-style="italic" fill="{SEP}" text-anchor="middle">Positions : géocodeur de la Géoplateforme (IGN), relevées le 3 décembre 2026. Contours de la forêt non figurés. Un trait de bordure = 1 km.</text>')
o.append('</svg>')
out = T / "cartes/carte-cassini-arbres-de-levier.svg"
out.write_text("\n".join(o), encoding="utf-8"); print(out)
