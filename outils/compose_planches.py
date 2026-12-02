# -*- coding: utf-8 -*-
"""Assemble les planches comparatives chêne pédonculé / chêne sessile à partir des dessins de elements/.

Usage (depuis la racine du dépôt) : python3 outils/compose_planches.py
Pour remplacer un dessin : déposer le nouveau fichier dans tomes/01-le-chene/planches/elements/ sous le même nom
(600 × 800 px ou plus, fond blanc ; le script normalise le point blanc et redimensionne). Le fichier enregistré dans
elements/ est le dessin normalisé, jamais zoomé ni recadré : le zoom et l'ancrage ne s'appliquent qu'à la case.

Échelle. Les dessins « au centimètre » (feuille, gland, bourgeon, écorce) reçoivent une pièce de 1 € (23,25 mm)
dessinée à l'échelle du sujet de la case ; les silhouettes gardent l'homme debout. L'échelle de chaque dessin
(ECHELLE, en pixels par centimètre dans le dessin de 600 × 800 avant zoom) est fixée d'après les dimensions typiques
des fiches CNPF/ONF (pétiole, gland, bourgeon, largeur des plaques d'écorce) — ce n'est pas une mesure sur photo :
pour l'édition définitive, la pièce sera dans le cadre des photographies de l'auteur et l'échelle en sera déduite.

Loupe. Les cases des bourgeons montrent le rameau (grossi trois fois) et, dans un cercle relié au bouquet terminal,
le bourgeon terminal grossi une dizaine de fois (LOUPE).
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import math, os

SRC = "tomes/01-le-chene/planches/elements/"  # dessins déjà préparés (600 × 800, fond blanc)
OUT = "tomes/01-le-chene/planches/"
F = "/usr/share/fonts/truetype/"
f_title = ImageFont.truetype(F + "google-fonts/Lora-Variable.ttf", 54)
f_sub = ImageFont.truetype(F + "google-fonts/Lora-Italic-Variable.ttf", 30)
f_col = ImageFont.truetype(F + "crosextra/Carlito-Bold.ttf", 36)
f_lat = ImageFont.truetype(F + "google-fonts/Lora-Italic-Variable.ttf", 28)
f_row = ImageFont.truetype(F + "crosextra/Carlito-Bold.ttf", 30)
f_cap = ImageFont.truetype(F + "crosextra/Caladea-Regular.ttf", 26)
f_foot = ImageFont.truetype(F + "crosextra/Caladea-Italic.ttf", 22)
f_note = ImageFont.truetype(F + "crosextra/Caladea-Italic.ttf", 24)
INK = (43, 36, 24)
GREY = (110, 104, 92)
PIECE_MM = 23.25  # diamètre de la pièce de 1 euro

ELEMENTS = {  # clé : (fichier, recadrage bas en fraction, nom de fichier de sortie)
    "feuille_ped": ("pedoncule_feuille.png", 0.0, "pedoncule_feuille.png"),
    "feuille_ses": ("sessile_feuille.png", 0.0, "sessile_feuille.png"),
    "gland_ped": ("pedoncule_glands.png", 0.0, "pedoncule_glands.png"),
    "gland_ses": ("sessile_glands.png", 0.0, "sessile_glands.png"),
    "bourgeon_ped": ("pedoncule_bourgeons.png", 0.0, "pedoncule_bourgeons.png"),
    "bourgeon_ses": ("sessile_bourgeons.png", 0.0, "sessile_bourgeons.png"),
    "ecorce_ped": ("pedoncule_ecorce.png", 0.0, "pedoncule_ecorce.png"),
    "ecorce_ses": ("sessile_ecorce.png", 0.0, "sessile_ecorce.png"),
    "port_ped": ("pedoncule_port.png", 0.0, "pedoncule_port.png"),
    "port_ses": ("sessile_port.png", 0.0, "sessile_port.png"),
    "fleur_ped": ("pedoncule_fleurs.png", 0.0, "pedoncule_fleurs.png"),
    "fleur_ses": ("sessile_fleurs.png", 0.0, "sessile_fleurs.png"),
}

# Zoom appliqué au dessin dans la case (jamais au fichier) : met les deux colonnes d'une ligne au même grossissement
# (bourgeon terminal : 6,5 mm pédonculé, 8,5 mm sessile) et laisse la place de la loupe.
ZOOM = {"bourgeon_ped": 0.60, "bourgeon_ses": 0.63, "gland_ses": 0.87, "fleur_ped": 0.78, "fleur_ses": 0.78}
# Ancrage du dessin zoomé dans la case : "centre" (défaut) ou "bas-gauche".
ANCRE = {"bourgeon_ped": "bas-gauche", "bourgeon_ses": "bas-gauche", "fleur_ped": "bas-gauche", "fleur_ses": "bas-gauche"}
# Bord à rogner (px) dans la case : enlève les traces de bord de feuille du générateur (le fichier n'est pas modifié).
ROGNE = {"port_ses": 28, "port_ped": 12}

# Échelle de chaque dessin en pixels par centimètre (avant zoom) et mode de pose de la pièce :
# "libre" = posée sur le papier, dans un coin libre ; "sur" = posée sur l'écorce, en bas à droite.
ECHELLE = {
    "feuille_ped": (66, "libre"),   # feuille de 10 cm environ, pétiole compris
    "feuille_ses": (66, "libre"),   # feuille de 11 cm environ, long pétiole compris
    "gland_ped": (48, "libre"),     # gland de 2,5 cm (120 px), pédoncule de 8 à 9 cm
    "gland_ses": (55, "libre"),     # gland de 2 cm (110 px) ; ramené à 48 par le zoom 0,87
    "bourgeon_ped": (185, "libre"), # bourgeon terminal de 6,5 mm (120 px) ; 111 px/cm après zoom 0,60
    "bourgeon_ses": (176, "libre"), # bourgeon terminal de 8,5 mm (150 px) ; 111 px/cm après zoom 0,63
    "ecorce_ped": (30, "sur"),      # plaques de 4 cm de large environ, cadre de 20 cm
    "ecorce_ses": (30, "sur"),      # lanières de 1,5 cm de large environ
    "fleur_ped": (62, "libre"),     # pousse de mai de 12 cm, chatons de 4 à 6 cm ; 48 px/cm après zoom 0,78
    "fleur_ses": (62, "libre"),
}

# Loupe : (fichier du gros plan, centre du bouquet terminal sur le dessin du rameau en coordonnées source 600 × 800,
#          rayon du cercle de visée autour du bouquet, centre et rayon du cercle de la loupe dans la case).
# Dernier champ facultatif : cadre à garder dans le gros plan, en fractions (gauche, haut, droite, bas) de son contenu.
LOUPE = {
    "bourgeon_ped": ("pedoncule_bourgeon_loupe.png", (429, 170), 76, (452, 158), 132, (0, 0, 1, 0.78)),
    "bourgeon_ses": ("sessile_bourgeon_loupe.png", (422, 193), 70, (452, 158), 132, (0, 0, 1, 0.78)),
    "fleur_ped": ("pedoncule_fleur_loupe.png", (356, 62), 44, (452, 158), 132, (-0.45, -0.02, 0.75, 0.24)),
    "fleur_ses": ("sessile_fleur_loupe.png", (300, 215), 56, (452, 158), 132, (0.3, 0.3, 0.75, 0.75)),
}


def normaliser(im):
    """Point blanc adaptatif (première passe) puis grain du papier effacé ; idempotent."""
    hist = im.histogram(); total = sum(hist); acc = 0; med = 255
    for v, n in enumerate(hist):
        acc += n
        if acc >= total * 0.5:
            med = v; break
    if med < 250:  # première passe seulement : le papier (médiane) devient blanc
        white = max(200, med - 4)
        im = im.point([min(255, int(v * 255 / white)) for v in range(256)])
    return im.point([255 if v >= 240 else v for v in range(256)])


def prep(key, w=600, h=800):
    """Charge, normalise et enregistre le dessin ; renvoie la case (zoom et ancrage appliqués) et sa transformation."""
    fn, crop_bottom, out = ELEMENTS[key]
    im = Image.open(SRC + fn).convert("L")
    if crop_bottom:
        im = im.crop((0, 0, im.width, int(im.height * (1 - crop_bottom))))
    im = normaliser(im)
    im = ImageOps.pad(im, (w, h), color=255, method=Image.LANCZOS)
    os.makedirs(OUT + "elements", exist_ok=True)
    im.save(OUT + "elements/" + out)
    r = ROGNE.get(key, 0)  # appliqué à la case seulement, jamais au fichier (sinon le rognage s'accumulerait)
    if r:
        im = ImageOps.pad(im.crop((r, r, w - r, h - r)), (w, h), color=255, method=Image.LANCZOS)
    z = ZOOM.get(key, 1.0)
    dx = dy = 0.0
    if z != 1.0 or ANCRE.get(key):
        bbox = ImageOps.invert(im).getbbox()
        content = im.crop(bbox)
        content = content.resize((max(1, int(content.width * z)), max(1, int(content.height * z))), Image.LANCZOS)
        if ANCRE.get(key) == "bas-gauche":
            px, py = 36, h - content.height - 36
        else:
            px, py = (w - content.width) // 2, (h - content.height) // 2
        canvas = Image.new("L", (w, h), 255)
        canvas.paste(content, (px, py))
        im = canvas
        dx, dy = px - bbox[0] * z, py - bbox[1] * z  # x_case = x_source * z + dx
    return im.convert("RGB"), (z, dx, dy)


def piece(R):
    """Dessin d'une pièce de 1 € de rayon R pixels, au trait, sur fond transparent (RGBA)."""
    S = 4  # suréchantillonnage pour des traits propres
    r = R * S
    size = int(2 * r + 8 * S)
    c = size / 2
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = max(1, int(round(r / 34)))
    d.ellipse([c - r + 0.05 * r, c - r + 0.08 * r, c + r + 0.05 * r, c + r + 0.08 * r], fill=(120, 112, 100, 255))
    d.ellipse([c - r, c - r, c + r, c + r], fill=(255, 255, 255, 255), outline=INK + (255,), width=lw)
    r_in = 0.76 * r
    hatch = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hatch)
    step = max(2 * S, int(r / 11))
    for k in range(-size, 2 * size, step):
        hd.line([k, 0, k + size, size], fill=(95, 88, 76, 255), width=max(1, lw // 2))
    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([c - r + lw, c - r + lw, c + r - lw, c + r - lw], fill=255)
    md.ellipse([c - r_in, c - r_in, c + r_in, c + r_in], fill=0)
    im.paste(hatch, (0, 0), mask)
    d.ellipse([c - r_in, c - r_in, c + r_in, c + r_in], outline=INK + (255,), width=lw)
    if R >= 45:
        for i in range(12):
            a0 = -math.pi / 2 + i * math.pi / 6
            cx, cy = c + 0.88 * r * math.cos(a0), c + 0.88 * r * math.sin(a0)
            pts = []
            for j in range(10):
                rr = 0.075 * r if j % 2 == 0 else 0.032 * r
                a = a0 + j * math.pi / 5
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
            d.polygon(pts, fill=(255, 255, 255, 255), outline=INK + (255,))
    f1 = ImageFont.truetype(F + "crosextra/Caladea-Bold.ttf", int(1.15 * r))
    d.text((c - 0.14 * r, c + 0.02 * r), "1", font=f1, fill=INK + (255,), anchor="mm")
    fe = ImageFont.truetype(F + "crosextra/Carlito-Bold.ttf", int(0.24 * r))
    tw = int(fe.getlength("EURO")) + 4 * S
    th = int(0.3 * r) + 4 * S
    t = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((tw / 2, th / 2), "EURO", font=fe, fill=INK + (255,), anchor="mm")
    t = t.rotate(90, expand=True)
    im.paste(t, (int(c + 0.36 * r - t.width / 2), int(c - t.height / 2)), t)
    return im.resize((size // S, size // S), Image.LANCZOS)


def zone_libre(cell, cx, cy, rr):
    g = cell.convert("L").load()
    w, h = cell.size
    for yy in range(max(0, cy - rr), min(h, cy + rr), 3):
        for xx in range(max(0, cx - rr), min(w, cx + rr), 3):
            if (xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr and g[xx, yy] < 200:
                return False
    return True


def poser_piece(cell, key, transfo):
    """Pose la pièce à l'échelle de la case : dans un coin libre du papier, ou sur l'écorce."""
    if key not in ECHELLE:
        return False
    ppcm, mode = ECHELLE[key]
    z = transfo[0]
    R = int(round(PIECE_MM / 10 * ppcm * z / 2))
    w, h = cell.size
    marge = 14
    if mode == "sur":
        cx, cy = w - R - 60, h - R - 110
    else:
        cands = []
        for cy in range(h - R - marge, R + marge, -8):
            for cx in range(w - R - marge, R + marge, -8):
                cands.append((((w - R - marge) - cx) ** 2 + ((h - R - marge) - cy) ** 2, cx, cy))
        cands.sort()
        cx, cy = None, None
        for _, x, y in cands:
            if zone_libre(cell, x, y, R + 10):
                cx, cy = x, y; break
        if cx is None:
            cx, cy = w - R - marge, h - R - marge
    p = piece(R)
    cell.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)
    return True


def poser_loupe(cell, key, transfo):
    """Cercle de visée sur le bouquet terminal du rameau, deux traits, et la loupe avec le gros plan."""
    if key not in LOUPE:
        return
    fn, (sx, sy), r_vise, (lx, ly), r_loupe, cadre = LOUPE[key]
    z, dx, dy = transfo
    vx, vy = sx * z + dx, sy * z + dy  # bouquet terminal dans la case
    d = ImageDraw.Draw(cell)
    # gros plan, normalisé, ajusté dans le cercle
    gp = normaliser(Image.open(SRC + fn).convert("L"))
    bbox = ImageOps.invert(gp).getbbox()
    gp = gp.crop(bbox)
    l, t, r_, b = cadre  # fractions du contenu ; des valeurs hors [0, 1] ajoutent du blanc autour
    box = (int(gp.width * l), int(gp.height * t), int(gp.width * r_), int(gp.height * b))
    canvas = Image.new("L", (box[2] - box[0], box[3] - box[1]), 255)
    canvas.paste(gp, (-box[0], -box[1]))
    gp = canvas
    side = int(2 * r_loupe * 0.88)
    gp = ImageOps.contain(gp, (side, side), method=Image.LANCZOS)
    disque = Image.new("L", (2 * r_loupe, 2 * r_loupe), 255)
    disque.paste(gp, ((2 * r_loupe - gp.width) // 2, (2 * r_loupe - gp.height) // 2))
    mask = Image.new("L", (2 * r_loupe, 2 * r_loupe), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 2 * r_loupe - 1, 2 * r_loupe - 1], fill=255)
    cell.paste(disque.convert("RGB"), (int(lx - r_loupe), int(ly - r_loupe)), mask)
    # traits de liaison : tangentes approchées entre le cercle de visée et la loupe
    ang = math.atan2(ly - vy, lx - vx)
    for s in (-1, 1):
        a1 = ang + s * math.pi / 2
        x1, y1 = vx + r_vise * math.cos(a1), vy + r_vise * math.sin(a1)
        x2, y2 = lx + r_loupe * math.cos(a1), ly + r_loupe * math.sin(a1)
        d.line([x1, y1, x2, y2], fill=GREY, width=1)
    d.ellipse([vx - r_vise, vy - r_vise, vx + r_vise, vy + r_vise], outline=INK, width=2)
    d.ellipse([lx - r_loupe, ly - r_loupe, lx + r_loupe, ly + r_loupe], outline=INK, width=3)
    d.ellipse([lx - r_loupe + 6, ly - r_loupe + 6, lx + r_loupe - 6, ly + r_loupe - 6], outline=GREY, width=1)


def wrap(draw, text, font, width):
    words = text.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    return lines


def pied(avec_piece, avec_loupe):
    foot = ("Dessins générés par IA (Magnific) à partir des seuls critères écrits des fiches CNPF, de la formation ONF 2008 "
            "(F. Lebourgeois) et de la planche du CDAF-Chimay, puis contrôlés contre ces documents et la Flore forestière française ; "
            "aucune photographie ni planche d'autrui n'a été fournie au générateur. ")
    if avec_piece:
        foot += "La pièce de 1 € (23 mm) est dessinée à l'échelle du sujet de chaque case"
        foot += " ; les loupes montrent le détail grossi dix à quinze fois (bourgeon terminal, fleur femelle). " if avec_loupe else ". "
    return foot + "Maquette d'étude pour Le Geai, tome 1, pages 4-5 — 8 et 9 novembre 2026."


S = 1.35          # échelle de rendu : 1 400 unités de large -> 1 890 px, soit 325 ppp sur 148 mm
LARGEUR_MM = 147.8  # largeur utile de la page 7 × 10 po : la planche l'occupe en entier


def _f(path, size):
    return ImageFont.truetype(F + path, int(round(size * S)))


def _contenu(cell):
    """Boîte du dessin dans la case virtuelle 600 × 800 (pièce et loupe comprises), avec une petite marge."""
    b = ImageOps.invert(cell.convert("L").point(lambda v: 255 if v >= 245 else v)).getbbox() or (0, 0) + cell.size
    m = 14
    return (max(0, b[0] - m), max(0, b[1] - m), min(cell.width, b[2] + m), min(cell.height, b[3] + m))


def planche(num, titre, rows, out_name, hauteur_mm=221):
    """Planche à la largeur de la page (LARGEUR_MM) et à la hauteur donnée : la hauteur des cases s'en déduit.
    Chaque case est d'abord composée comme avant (600 × 800, zoom, loupe, pièce), puis son dessin, débarrassé du
    blanc qui l'entoure, est agrandi dans la case réelle — à la même échelle pour les deux colonnes d'une ligne."""
    W = 1400; H = int(round(W * hauteur_mm / LARGEUR_MM)); M = 50; G = 60; CW = (W - 2 * M - G) // 2
    ROW_LBL = 56
    u = lambda v: int(round(v * S))
    ft, fs, fc, fl = _f("google-fonts/Lora-Variable.ttf", 54), _f("google-fonts/Lora-Italic-Variable.ttf", 30), _f("crosextra/Carlito-Bold.ttf", 36), _f("google-fonts/Lora-Italic-Variable.ttf", 28)
    fr, fcap = _f("crosextra/Carlito-Bold.ttf", 30), _f("crosextra/Caladea-Regular.ttf", 27)
    im = Image.new("RGB", (u(W), u(H)), "white")
    d = ImageDraw.Draw(im)
    caps = [[wrap(d, cap, fcap, u(CW - 8)) for _, cap in (l, r)] for _, l, r in rows]
    cap_h = [max(len(c) for c in pair) * 33 + 26 for pair in caps]
    HEAD = M + 14 + 64 + 46 + 84 + 16
    IH = (H - HEAD - M - 6 - len(rows) * ROW_LBL - sum(cap_h)) // len(rows)
    d.rectangle([u(M - 24), u(M - 24), u(W - M + 24), u(H - M + 24)], outline=INK, width=u(3))
    d.rectangle([u(M - 16), u(M - 16), u(W - M + 16), u(H - M + 16)], outline=INK, width=max(1, u(1)))
    y = M + 14
    d.text((u(W / 2), u(y)), "LE CHÊNE — PLANCHE COMPARATIVE %s" % num, font=ft, fill=INK, anchor="mt")
    y += 64
    d.text((u(W / 2), u(y)), titre, font=fs, fill=GREY, anchor="mt")
    y += 46
    for name, lat, x in (("CHÊNE PÉDONCULÉ", "Quercus robur L.", M), ("CHÊNE SESSILE", "Quercus petraea (Matt.) Liebl.", M + CW + G)):
        d.text((u(x + CW / 2), u(y)), name, font=fc, fill=INK, anchor="mt")
        d.text((u(x + CW / 2), u(y + 42)), lat, font=fl, fill=GREY, anchor="mt")
    y += 84
    d.line([u(M), u(y), u(W - M), u(y)], fill=INK, width=u(2))
    y += 16
    for (label, left, right), pair, ch in zip(rows, caps, cap_h):
        d.text((u(W / 2), u(y + 4)), label.upper(), font=fr, fill=INK, anchor="mt")
        tw = d.textlength(label.upper(), font=fr) / S
        d.line([u(M), u(y + 22), u(W / 2 - tw / 2 - 20), u(y + 22)], fill=GREY, width=max(1, u(1)))
        d.line([u(W / 2 + tw / 2 + 20), u(y + 22), u(W - M), u(y + 22)], fill=GREY, width=max(1, u(1)))
        y += ROW_LBL
        cells = []
        for key, _ in (left, right):
            cell, transfo = prep(key, 600, 800)
            poser_loupe(cell, key, transfo)
            poser_piece(cell, key, transfo)
            if ECHELLE.get(key, (0, ""))[1] == "sur":   # écorce : la texture remplit la case, rognée par le haut
                hh = int(round(600 * IH / CW))
                cells.append((cell, (0, 800 - hh, 600, 800)))
            else:
                cells.append((cell, _contenu(cell)))
        k = min(min(CW / (b[2] - b[0]), IH / (b[3] - b[1])) for _, b in cells)   # même échelle sur la ligne
        for (cell, b), lines, x in zip(cells, pair, (M, M + CW + G)):
            part = cell.crop(b)
            part = part.resize((max(1, u(part.width * k)), max(1, u(part.height * k))), Image.LANCZOS)
            im.paste(part, (u(x) + (u(CW) - part.width) // 2, u(y) + (u(IH) - part.height) // 2))
            d.rectangle([u(x), u(y), u(x + CW), u(y + IH)], outline=(200, 196, 186), width=max(1, u(1)))
            for i, ln in enumerate(lines):
                d.text((u(x + CW / 2), u(y + IH + 14 + i * 33)), ln, font=fcap, fill=INK, anchor="mt")
        y += IH + ch
    im.save(OUT + out_name + ".png", dpi=(325, 325))
    im.save(OUT + out_name + ".pdf", resolution=325.0)
    print(out_name, im.size, "case", CW, "x", IH)


if __name__ == "__main__":
    planche("I", "Feuille et gland — les deux critères les plus sûrs",
            [("La feuille",
              ("feuille_ped", "Pétiole très court (4 à 8 mm) · deux oreillettes arrondies et inégales à la base · lobes inégaux et irréguliers · plus grande largeur au tiers supérieur · nervures intercalaires nombreuses · limbe mat"),
              ("feuille_ses", "Pétiole long (13 à 17 mm) · base en coin, sans oreillettes · lobes courts et réguliers · plus grande largeur à mi-hauteur · pas ou peu de nervures intercalaires · limbe luisant, poils étoilés dessous")),
             ("Le gland",
              ("gland_ped", "Glands allongés, cylindriques, par un à trois, nettement séparés, au bout d'un long pédoncule grêle de 3 à 8 cm"),
              ("gland_ses", "Glands trapus, ovoïdes, plus larges à la base, serrés en bouquet, assis directement sur le rameau"))],
            "planche-I-feuille-gland")

    planche("II", "Bourgeon et écorce — quand il n'y a ni feuilles ni glands",
            [("Le bourgeon",
              ("bourgeon_ped", "Bourgeons ovoïdes globuleux, courts et arrondis, groupés en bouquet au bout du rameau anguleux et noueux (bourgeon terminal dans la loupe)"),
              ("bourgeon_ses", "Bourgeons ovoïdes pointus, allongés et effilés, groupés eux aussi en bouquet au bout du rameau (même échelle, même loupe)")),
             ("L'écorce",
              ("ecorce_ped", "Grossière, rugueuse : rhytidome épais, crevasses profondes longitudinales et transversales, découpé en plaquettes trapézoïdales anguleuses rangées en colonnes"),
              ("ecorce_ses", "Plus lisse, moins rugueuse : rhytidome mince et gris clair, fines lanières longitudinales coupées en petites plaquettes carrées, fissures peu profondes"))],
            "planche-II-bourgeon-ecorce")

    planche("III", "Le port et la fleur — l'arbre entier en hiver, la pousse fleurie en mai",
            [("Le port",
              ("port_ped", "Tronc court et massif, divisé bas en grosses branches maîtresses tortueuses partant en coude · ramification désordonnée · houppier large et irrégulier, plus large que haut (arbre de haie ou de pré)"),
              ("port_ses", "Fût droit, long et cylindrique, sans branche basse · branches fines et régulières dressées en éventail · houppier régulier, plus haut que large (arbre de futaie)")),
             ("La fleur",
              ("fleur_ped", "Floraison en avril-mai, avec les feuilles · fleurs mâles en longs chatons grêles et pendants à la base de la pousse · fleurs femelles minuscules, par 1 à 5, au bout d'un long pédoncule dressé, le futur pédoncule des glands (loupe)"),
              ("fleur_ses", "Floraison une à deux semaines plus tard · mêmes chatons mâles pendants à la base de la pousse · fleurs femelles minuscules, par 2 à 5, sessiles à l'aisselle des feuilles supérieures de la pousse (loupe)"))],
            "planche-III-port-fleur", hauteur_mm=201)   # la légende de la page tient dessous
