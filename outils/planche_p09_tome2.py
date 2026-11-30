"""Tome 2, page 9 : le même rameau à quatre stades, longueurs corrigées.

La planche d'origine (Magnific gOatN4RSXO) dessinait les quatre rameaux de même longueur :
la pousse de l'année n'allongeait pas le rameau. On la recompose, sans rien redessiner :
- stade 3 : la jeune pousse (le « pinceau ») étirée en longueur ;
- stade 4 : un tronçon de peigne ajouté au bout, la pousse de l'année entièrement allongée.
Les tronçons sont découpés en suivant la pente des aiguilles, puis raboutés : la coupe
passe entre les aiguilles.
"""
import os
import numpy as np
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(REPO, "tomes", "02-le-sapin", "images")
SRC = os.path.join(IMG, "p09-rameau-quatre-stades_gOatN4RSXO.jpg")
OUT = os.path.join(IMG, "p09-rameau-quatre-stades-allonges.png")
AXE = 272          # ordonnée de l'axe horizontal du rameau
BANDE = 88         # demi-hauteur de la bande de la pousse latérale
PENTE = 0.18       # inclinaison des aiguilles (décalage en x par pixel d'écart à l'axe)


def masque_gauche(h, w, xc):
    """Vrai à gauche d'une coupe qui suit la pente des aiguilles, passant par xc sur l'axe."""
    yy, xx = np.mgrid[0:h, 0:w]
    return xx < xc - PENTE * np.abs(yy - AXE)


def allonger(p, xc, d):
    """Insère d pixels de peigne au bout du rameau : la pointe (à gauche de xc) est repoussée de d."""
    a = np.asarray(p.convert("L")).astype(np.uint8)
    rgb = np.asarray(p)
    h, w = a.shape
    out = np.full((h, w + d, 3), 255, np.uint8)
    # la base et le peigne d'origine, à leur place (décalés de d)
    out[:, d:] = rgb
    # la pointe et un tronçon de peigne, recopiés d pixels plus à gauche, superposés à l'encre
    yy = np.mgrid[0:h, 0:w][0]
    gauche = masque_gauche(h, w, xc + d) & (np.abs(yy - AXE) < BANDE)  # la seule pousse latérale, pas la branche
    couche = np.full_like(out, 255)
    couche[:, :w][gauche] = rgb[gauche]
    zone = np.zeros((h, w + d), bool); zone[:, :w] = gauche
    # sous la couche recopiée, on efface la pointe d'origine (elle a été repoussée)
    efface = np.zeros((h, w + d), bool); efface[:, d:] = masque_gauche(h, w, xc) & (np.abs(yy - AXE) < BANDE)
    out[efface & ~zone] = 255
    out[zone] = couche[zone]  # coupe franche le long de la pente des aiguilles : elle passe entre elles
    return Image.fromarray(out)


def etirer_pointe(p, xc, f):
    """Étire en longueur la jeune pousse (à gauche de xc) d'un facteur f."""
    w, h = p.size
    pointe = p.crop((0, 0, xc, h)).resize((int(xc * f), h), Image.LANCZOS)
    out = Image.new("RGB", (w - xc + pointe.width, h), "white")
    out.paste(p.crop((xc, 0, w, h)), (pointe.width, 0))
    a = np.minimum(np.asarray(out), np.pad(np.asarray(pointe), ((0, 0), (0, out.width - pointe.width), (0, 0)),
                                             constant_values=255))
    return Image.fromarray(a)


def main():
    global AXE, BANDE
    src = Image.open(SRC).convert("RGB")
    K = src.width / 1024.0  # constantes réglées sur la version 1024 px ; la source est maintenant en 2048 px
    q = lambda v: int(round(v * K))
    AXE, BANDE = q(AXE), q(BANDE)
    a = np.asarray(src).copy(); a[a.min(2) > 238] = 255   # papier ramené au blanc : pas de raccord visible
    src = Image.fromarray(a)
    H = src.height
    bornes = [(q(4), q(245)), (q(249), q(495)), (q(495), q(752)), (q(752), q(1016))]
    p = [src.crop((a, 0, b, H)) for a, b in bornes]
    p[2] = etirer_pointe(p[2], q(82), 1.9)          # la pousse sort, molle, en pinceau
    p[3] = allonger(p[3], q(55), q(120))              # la pousse de l'année, entièrement allongée
    slot = max(x.width for x in p) + q(14)
    out = Image.new("RGB", (slot * 4, H), "white")
    for i, x in enumerate(p):                     # alignés sur la branche (à droite) : les pointes se comparent
        out.paste(x, (slot * (i + 1) - x.width - q(7), 0))
    a = np.asarray(out.convert("L")) < 235          # rogner le blanc autour
    ys, xs = np.where(a)
    out = out.crop((max(xs.min() - q(20), 0), max(ys.min() - q(20), 0), min(xs.max() + q(20), out.width), min(ys.max() + q(20), out.height)))
    out.save(OUT, optimize=True)
    print(OUT, out.size, [x.width for x in p])


if __name__ == "__main__":
    main()
