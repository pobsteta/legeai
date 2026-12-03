# -*- coding: utf-8 -*-
"""Tome 3, p. 58 — les épicéas du Roi de Rome sur fond de carte de Cassini.

Fond : export QGIS de l'auteur (3 décembre 2026), carte de Cassini servie par la Géoplateforme (BnF / IGN),
avec l'étoile et l'étiquette posées par l'auteur. Habillage « à la manière de Cassini » de la collection.
La position donnée par le géocodeur de l'IGN est reportée par un calage approché sur l'église de Levier
(environ 168 px par km sur l'image) : c'est un repère de travail, pas un relevé.
"""
import base64, io
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent
T = R / "tomes/03-l-epicea"
src = Image.open(T / "documents/cassini-levier-qgis-auteur-2026-12-03.jpg")
IW, IH = src.size                                   # 3506 x 2479
buf = io.BytesIO(); src.save(buf, "JPEG", quality=88); b64 = base64.b64encode(buf.getvalue()).decode()
M = 150; BAS = 210
W, H = IW + 2 * M, IH + 2 * M + BAS
SEP = "#5a3d24"; PAP = "#f3e9d2"; ROUGE = "#8A2A1E"
F = 'font-family="Lora, Caladea, serif"'
PXKM = 168.0                                        # calage approché
# calage : église de Levier (2310, 595) = 6.121437 E, 46.95576 N ; 12 780 px par degré de longitude, 18 720 par degré de latitude
def px(lon, lat): return M + 2310 + (lon - 6.121437) * 12780, M + 595 - (lat - 46.95576) * 18720
o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect width="100%" height="100%" fill="{PAP}"/>',
     f'<image x="{M}" y="{M}" width="{IW}" height="{IH}" xlink:href="data:image/jpeg;base64,{b64}"/>',
     f'<g fill="none" stroke="{SEP}"><rect x="{M-58}" y="{M-58}" width="{IW+116}" height="{IH+116}" stroke-width="13"/>'
     f'<rect x="{M-30}" y="{M-30}" width="{IW+60}" height="{IH+60}" stroke-width="4"/><rect x="{M}" y="{M}" width="{IW}" height="{IH}" stroke-width="4"/></g>']
g = []; k = 0
while k * PXKM <= IW:
    x = M + k * PXKM; g.append(f'<path d="M{x:.0f} {M-30}V{M} M{x:.0f} {M+IH}v30"/>'); k += 1
k = 0
while k * PXKM <= IH:
    y = M + k * PXKM; g.append(f'<path d="M{M-30} {y:.0f}H{M} M{M+IW} {y:.0f}h30"/>'); k += 1
o.append(f'<g stroke="{SEP}" stroke-width="3.5">' + "".join(g) + '</g>')
# repère de travail : position du géocodeur de l'IGN
x, y = px(6.06248, 46.961126)
o.append(f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="95" fill="none" stroke="{ROUGE}" stroke-width="7" stroke-dasharray="22 14"/>'
         f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{ROUGE}"/>'
         f'<rect x="{x-520:.0f}" y="{y-205:.0f}" width="1040" height="92" rx="8" fill="{PAP}" fill-opacity=".88" stroke="{ROUGE}" stroke-width="3"/>'
         f'<text x="{x:.0f}" y="{y-143:.0f}" {F} font-size="50" font-style="italic" fill="{ROUGE}" text-anchor="middle">position donnée par l\'IGN (calage approché)</text></g>')
# rose des vents
cx, cy = M + IW - 300, M + 330
o.append(f'<g transform="translate({cx} {cy})" stroke="{SEP}" stroke-width="5" fill="{SEP}"><circle r="150" fill="{PAP}" fill-opacity=".8"/><circle r="104" fill="none" stroke-width="3"/>'
         '<path d="M0 -220 L30 0 L0 220 L-30 0 Z" fill-opacity=".9"/><path d="M-220 0 L0 -30 L220 0 L0 30 Z" fill="none"/>'
         f'<text y="-240" {F} font-size="80" text-anchor="middle" stroke="none">N</text></g>')
# cartouche
CW, CH = 1330, 400; CX, CY = M + IW - CW - 70, M + IH - CH - 70
o.append(f'<g><rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" fill="{PAP}" stroke="{SEP}" stroke-width="9"/><rect x="{CX+20}" y="{CY+20}" width="{CW-40}" height="{CH-40}" fill="none" stroke="{SEP}" stroke-width="3"/>'
         f'<text x="{CX+CW/2}" y="{CY+135}" {F} font-size="86" font-weight="600" letter-spacing="10" fill="{SEP}" text-anchor="middle">LA FORÊT DE LEVIER</text>'
         f'<text x="{CX+CW/2}" y="{CY+225}" {F} font-size="58" font-style="italic" fill="{SEP}" text-anchor="middle">où sont les épicéas du Roi de Rome</text>'
         f'<text x="{CX+CW/2}" y="{CY+310}" {F} font-size="46" fill="{SEP}" text-anchor="middle">sur la carte de Cassini, XVIIIe siècle</text></g>')
# échelle et sources, sous la carte
ex, ey = M, M + IH + 120
o.append(f'<g stroke="{SEP}" stroke-width="5" fill="{SEP}">' + "".join(f'<rect x="{ex+i*PXKM:.0f}" y="{ey}" width="{PXKM:.0f}" height="24" fill-opacity="{0.9 if i%2==0 else 0}"/>' for i in range(5))
         + f'<text x="{ex}" y="{ey-18}" {F} font-size="46" stroke="none">0</text><text x="{ex+5*PXKM:.0f}" y="{ey-18}" {F} font-size="46" stroke="none" text-anchor="middle">environ 5 km</text></g>')
o.append(f'<text x="{M+IW}" y="{ey+10}" {F} font-size="44" font-style="italic" fill="{SEP}" text-anchor="end">Fond : carte de Cassini (BnF / IGN, Géoplateforme), assemblée dans QGIS par l\'auteur, qui a posé l\'étoile.</text>')
o.append(f'<text x="{M+IW}" y="{ey+70}" {F} font-size="44" font-style="italic" fill="{SEP}" text-anchor="end">Cercle tireté : position du géocodeur de l\'IGN, reportée à vue. Épreuve de travail du 3 décembre 2026.</text>')
o.append('</svg>')
out = T / "cartes/carte-fond-cassini-foret-de-levier.svg"
out.write_text("\n".join(o), encoding="utf-8"); print(out)
