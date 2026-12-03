# -*- coding: utf-8 -*-
"""Tome 3, p. 50 — feuille de positions « à la manière de Cassini » : le Haut-Jura de la pesse.

Positions : géocodeur de la Géoplateforme (IGN), relevées le 3 décembre 2026 (donnees/ign-geocodage-haut-jura.json).
Ni frontière ni contour de forêt : aucune géométrie n'a pu être téléchargée. Sortie : SVG, puis PNG par rsvg-convert.
"""
import json, math
from pathlib import Path
R = Path(__file__).resolve().parent.parent
T = R / "tomes/03-l-epicea"
D = json.loads((T / "donnees/ign-geocodage-haut-jura.json").read_text(encoding="utf-8"))
W_, E_, S_, N_ = 5.78, 6.30, 46.26, 46.60
LAT0 = (S_ + N_) / 2
KX = 111.32 * math.cos(math.radians(LAT0)); KY = 110.57
MM = 4.0; M = 16
Wm = (E_ - W_) * KX * MM; Hm = (N_ - S_) * KY * MM
W = Wm + 2 * M; H = Hm + 2 * M + 12
def P(lon, lat): return M + (lon - W_) * KX * MM, M + (N_ - lat) * KY * MM
SEP = "#5a3d24"; PAP = "#f3e9d2"; ROUGE = "#8A2A1E"
F = 'font-family="Lora, Caladea, serif"'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.1f}mm" height="{H:.1f}mm" viewBox="0 0 {W:.1f} {H:.1f}">',
     f'<rect width="100%" height="100%" fill="{PAP}"/>',
     '<defs><radialGradient id="t" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#f3e9d2" stop-opacity="0"/><stop offset="100%" stop-color="#c9b48a" stop-opacity=".55"/></radialGradient></defs>',
     '<rect width="100%" height="100%" fill="url(#t)"/>',
     f'<g fill="none" stroke="{SEP}"><rect x="{M-5}" y="{M-5}" width="{Wm+10:.1f}" height="{Hm+10:.1f}" stroke-width="1.1"/><rect x="{M-2.6}" y="{M-2.6}" width="{Wm+5.2:.1f}" height="{Hm+5.2:.1f}" stroke-width=".35"/><rect x="{M}" y="{M}" width="{Wm:.1f}" height="{Hm:.1f}" stroke-width=".35"/></g>']
g = []; k = 0
while k * MM * 5 <= Wm:
    x = M + k * MM * 5; g.append(f'<path d="M{x:.2f} {M-2.6}V{M} M{x:.2f} {M+Hm:.2f}v2.6"/>'); k += 1
k = 0
while k * MM * 5 <= Hm:
    y = M + k * MM * 5; g.append(f'<path d="M{M-2.6} {y:.2f}H{M} M{M+Wm:.2f} {y:.2f}h2.6"/>'); k += 1
o.append(f'<g stroke="{SEP}" stroke-width=".3">' + "".join(g) + '</g>')
# la Suisse (tout ce qui, dans le cadre, n'est dans aucune commune française) et la frontière
from shapely.geometry import shape, Point
from shapely import affinity
EMP = json.loads((T / "donnees/haut-jura-france-suisse.json").read_text(encoding="utf-8"))
FR = shape(EMP["france"]); CH = shape(EMP["suisse"])
def chemin(g):
    d = []
    for poly in (g.geoms if g.geom_type == "MultiPolygon" else [g]):
        for ring in [poly.exterior] + list(poly.interiors):
            pts = [P(x, y) for x, y in ring.coords]
            d.append("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z")
    return " ".join(d)
o.append(f'<path d="{chemin(CH)}" fill="#e6d7b4" fill-opacity=".75" stroke="none"/>')
fr_line = FR.boundary.difference(shape({"type": "Polygon", "coordinates": [[[W_, S_], [E_, S_], [E_, N_], [W_, N_], [W_, S_]]]}).boundary.buffer(0.0008))
segs = list(fr_line.geoms) if hasattr(fr_line, "geoms") else [fr_line]
for sg in segs:
    pts = [P(x, y) for x, y in sg.coords]
    if len(pts) > 1:
        o.append(f'<path d="M' + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + f'" fill="none" stroke="{SEP}" stroke-width=".7" stroke-dasharray="2.4 1 .5 1"/>')
# la forêt du Risoux : emprise approchée (ellipse orientée sud-ouest – nord-est autour du point de l'IGN), côté français seulement
c0 = Point(D["foret"]["lon"], D["foret"]["lat"])
ell = affinity.rotate(affinity.scale(c0.buffer(1, 48), 5.5 / KX, 1.7 / KY), 38, origin=c0)
ell = affinity.translate(ell, 0.02, 0.018).intersection(FR)
o.append(f'<defs><pattern id="h" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><path d="M0 0V1.6" stroke="{ROUGE}" stroke-width=".28"/></pattern></defs>')
o.append(f'<path d="{chemin(ell)}" fill="url(#h)" fill-opacity=".55" stroke="{ROUGE}" stroke-width=".35" stroke-dasharray="1.2 .9"/>')
def arbre(x, y, c, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{c}" stroke-width=".4" fill="{c}" fill-opacity=".25">'
            '<path d="M0 -9 L2.2 -5.4 H1 L3 -2.4 H1.3 L3.6 .8 H-3.6 L-1.3 -2.4 H-3 L-1 -5.4 H-2.2 Z"/><path d="M0 .8 V3" fill="none"/></g>')
# la forêt du Risoux : un bouquet d'épicéas autour du point IGN, et son nom
fx, fy = P(D["foret"]["lon"], D["foret"]["lat"])
for dx, dy, s in ((0, 0, 1.0), (-6, 5, .8), (6, -5, .8), (12, -10, .7)):
    o.append(arbre(fx + dx, fy + dy, ROUGE, s))
o.append(f'<text x="{fx-9:.1f}" y="{fy+17:.1f}" {F} font-size="3.8" font-style="italic" letter-spacing="1.2" fill="{ROUGE}" text-anchor="middle">FORÊT DU RISOUX</text>')
GAUCHE = {"Morez", "Bellefontaine", "Les Rousses"}
for v in D["lieux"]:
    x, y = P(v["lon"], v["lat"])
    fort = v["nom"] in ("La Pesse", "Bois-d'Amont")
    r = 1.5 if fort else 1.0; c = ROUGE if fort else SEP
    o.append(f'<g stroke="{c}" stroke-width=".35" fill="{PAP}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/><path d="M{x:.1f} {y-r:.1f}v-3.2 M{x-1.1:.1f} {y-r-2.2:.1f}h2.2" fill="none"/></g>')
    ga = v["nom"] in GAUCHE
    dyl = 7.5 if v["nom"] == "Bois-d'Amont" else 1.3
    o.append(f'<text x="{x+(-2.8 if ga else 2.8):.1f}" y="{y+dyl:.1f}" {F} font-size="{4.6 if fort else 3.6}" text-anchor="{"end" if ga else "start"}" {"font-weight=\'600\' letter-spacing=\'.5\'" if fort else "font-style=\'italic\'"} fill="{c}">{v["nom"].upper() if fort else v["nom"]}</text>')
x, y = P(5.8545, 46.2959)
o.append(f'<text x="{x+2.8:.1f}" y="{y+6.2:.1f}" {F} font-size="3.1" font-style="italic" fill="{SEP}">« la pesse » : l\'épicéa</text>')
o.append(f'<text x="{M+Wm-8:.1f}" y="{M+Hm*0.62:.1f}" {F} font-size="5" font-style="italic" letter-spacing="2.2" fill="{SEP}" opacity=".55" text-anchor="end">SUISSE</text>')
o.append(f'<text x="{M+Wm-8:.1f}" y="{M+20:.1f}" {F} font-size="3.2" font-style="italic" fill="{SEP}" opacity=".7" text-anchor="end">vallée de Joux</text>')
o.append(f'<text x="{M+8:.1f}" y="{M+Hm*0.42:.1f}" {F} font-size="5" font-style="italic" letter-spacing="2.2" fill="{SEP}" opacity=".5">HAUT-JURA</text>')
# échelle de 10 km et rose simple
ex, ey = M + Wm * 0.42, M + Hm - 7
o.append(f'<g stroke="{SEP}" stroke-width=".4" fill="none"><path d="M{ex} {ey}h{10*MM} M{ex} {ey-1.5}v3 M{ex+5*MM} {ey-1}v2 M{ex+10*MM} {ey-1.5}v3"/></g>')
o.append(f'<text x="{ex}" y="{ey-3}" {F} font-size="3" fill="{SEP}">0</text><text x="{ex+10*MM}" y="{ey-3}" {F} font-size="3" fill="{SEP}" text-anchor="middle">10 km</text>')
nx, ny = M + Wm - 9, M + Hm - 9
o.append(f'<g stroke="{SEP}" stroke-width=".4" fill="{SEP}"><path d="M{nx} {ny+5}V{ny-5}" fill="none"/><path d="M{nx} {ny-7}l-1.6 3.4h3.2z"/></g><text x="{nx}" y="{ny-8.5}" {F} font-size="3.2" fill="{SEP}" text-anchor="middle">N</text>')
# cartouche
cx, cy = M + Wm / 2, M + Hm + 9
o.append(f'<text x="{cx:.1f}" y="{cy:.1f}" {F} font-size="3.1" font-style="italic" fill="{SEP}" text-anchor="middle">Frontière : limites des communes françaises (IGN). Forêt : emprise approchée autour du point de l\'IGN.</text>')
o.append('</svg>')
out = T / "cartes/carte-cassini-haut-jura.svg"
out.write_text("\n".join(o), encoding="utf-8"); print(out, round(W), round(H))
