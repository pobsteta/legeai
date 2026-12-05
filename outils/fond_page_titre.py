"""Page de titre : l'image (graine ou fruit, gravure au trait) est posée sur un fond « peau de chèvre »,
le même dans tous les tomes (règle du chemin de fer type, 5 décembre 2026).

Le papier d'origine de chaque image (blanc, crème…) est d'abord ramené au blanc, puis le trait est
multiplié sur la texture « graphique » de figures_vectorielles (peau qui fonce vers les bords, bord irrégulier).
Usage : python3 outils/fond_page_titre.py            (les tomes listés dans TOMES)
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import figures_vectorielles as fv  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOMES = ["01-le-chene", "02-le-sapin", "03-l-epicea", "04-le-douglas"]
LARGEUR = 1500  # px : toutes les pages de titre à la même taille


def peau(src, dst):
    im = Image.open(src).convert("L")
    h = int(round(LARGEUR * im.height / im.width))
    im = im.resize((LARGEUR, h), Image.LANCZOS)
    g = np.asarray(im).astype(float)
    # niveau du papier : maximum local, très adouci
    papier = np.asarray(im.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(60))).astype(float)
    trait = np.clip(g / np.maximum(papier, 1), 0, 1)
    trait = np.where(trait > 0.94, 1.0, trait / 0.94)          # le papier devient blanc franc
    S = LARGEUR / 900.0
    tex = np.asarray(fv._texture("graphique", LARGEUR, h, graine=11, S=S)).astype(float)
    out = Image.fromarray((tex * trait[..., None]).astype("uint8"), "RGB")
    # bord irrégulier d'une peau, sur page blanche (comme les graphiques)
    p = lambda v: int(round(v * S))
    yy, xx = np.mgrid[0:h, 0:LARGEUR]
    r = fv._bruit(h, LARGEUR, p(90), 3) * 26 * S + fv._bruit(h, LARGEUR, p(18), 4) * 8 * S
    dist = np.minimum.reduce([xx, LARGEUR - 1 - xx, yy, h - 1 - yy]).astype(float)
    masque = Image.fromarray(((dist > p(10) + r) * 255).astype("uint8"), "L")
    out = Image.composite(out, Image.new("RGB", out.size, "white"), masque)
    out.save(dst, quality=92)


def main():
    for t in TOMES:
        f = os.path.join(REPO, "tomes", t, "maquette", "images.json")
        d = json.load(open(f, encoding="utf-8"))
        e = d["1"]
        src = e.get("source") or e["fichiers"][0]
        dst = os.path.splitext(src)[0] + "-peau.jpg"
        peau(os.path.join(REPO, src), os.path.join(REPO, dst))
        e["source"] = src
        e["fichiers"] = [dst]
        e["hauteur_mm"] = 110
        e["note"] = "fond peau de chèvre posé par outils/fond_page_titre.py (règle du chemin de fer type)"
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(dst)


if __name__ == "__main__":
    main()
