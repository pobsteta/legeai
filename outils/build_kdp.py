#!/usr/bin/env python3
"""Assemble l'intérieur du tome 1 au format KDP (7 × 10 pouces) et mesure le calibrage.

Construit les quatre livraisons avec build_pdf.py --kdp, à la suite (folios continus),
les concatène, puis écrit un rapport : pages physiques occupées par chaque page du
livre, comparées au budget du chemin de fer (1 page, 2 pour les doubles pages).
"""
import argparse, json, subprocess, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter

RACINE = Path(__file__).resolve().parent.parent
BUDGET_TOTAL = 64
ap = argparse.ArgumentParser()
ap.add_argument("--tome-dir", dest="tome_dir", default="tomes/01-le-chene", help="dossier du tome, relatif à la racine")
ap.add_argument("--livraisons", default="livraison-1-p01-27,livraison-2-p28-45,livraison-3-p46-53,livraison-4-p54-64",
                help="fichiers du dossier texte, dans l'ordre, sans extension, séparés par des virgules")
ap.add_argument("--tome", default="Tome 1"); ap.add_argument("--titre", default="Le Chêne")
ap.add_argument("--couleur", default=None, help="couleur du tome (hexadécimal), sinon le vert du tome 1")
ap.add_argument("--format", default="7x10", choices=["7x10", "8x10", "8.25x11", "8.5x11"])
ap.add_argument("--double", action="store_true", help="une double page par page du chemin de fer (budget 144)")
A = ap.parse_args(); FMT = A.format
import os, re
TOME = RACINE / A.tome_dir
LIVRAISONS = A.livraisons.split(",")
if A.couleur:
    os.environ["LEGEAI_COULEUR"] = A.couleur
SUFFIXE = FMT + ("-double" if A.double else "")
if A.double:
    BUDGET_TOTAL = 144

sortie = TOME / "pdf"; sortie.mkdir(exist_ok=True)
tmp = Path("/tmp/kdp"); tmp.mkdir(exist_ok=True)
def construire(renvois=None):
    """Les quatre livraisons en un seul document (les liens des notes doivent rester dans le même PDF)."""
    parties = []
    for i, nom in enumerate(LIVRAISONS):
        md = (TOME / "texte" / f"{nom}.md").read_text(encoding="utf-8")
        if i:  # en-tête des livraisons suivantes (titre, paragraphes de présentation) : retiré
            md = md[md.index("\n## "):]
        # sections de travail (sources nouvelles, vérifications) : traitées comme des annexes, hors du livre
        md = re.sub(r"^## (Sources nouvelles|À vérifier)", r"## Annexe — \1", md, flags=re.M)
        parties.append(md)
    src = tmp / f"tome-{SUFFIXE}.md"
    src.write_text("\n\n".join(parties), encoding="utf-8")
    out = tmp / f"tome-{SUFFIXE}.pdf"
    page = 1  # en mode double, la page 1 (blanche ou épigraphe) est produite par build_pdf
    nf = tmp / "notes-vides.json"; nf.write_text("[]", encoding="utf-8")
    cmd = [sys.executable, str(RACINE / "outils/build_pdf.py"), str(src), str(out), "--illustre", "--kdp",
           "--format", FMT, "--sans-couverture", "--tome", A.tome, "--titre", A.titre,
           "--images", str(TOME / "maquette/images.json"), "--poses", str(TOME / "maquette/poses.json"), "--premiere-page", str(page), "--notes-fin", str(nf)]
    cmd += ["--double"] if A.double else []
    cmd += ["--renvois", str(renvois)] if renvois else []
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    cal = json.loads(out.with_suffix(".calibrage.json").read_text(encoding="utf-8"))
    return cal["debuts"], [out], page + cal["pages_physiques"]


def unites(debuts, fin):
    return [[c, d, (debuts[i + 1][1] if i + 1 < len(debuts) else fin + 1) - d] for i, (c, d) in enumerate(debuts)]


# 1re passe : où tombe chaque page ; passes suivantes : renvois remplacés par les folios, jusqu'à stabilité
debuts, fichiers, page = construire()
rv = tmp / f"renvois-{SUFFIXE}.json"
for _ in range(3):
    rv.write_text(json.dumps({"unites": unites(debuts, page - 1)}, ensure_ascii=False), encoding="utf-8")
    d2, fichiers, page = construire(rv)
    stable = d2 == debuts
    debuts = d2
    if stable:
        break
print("renvois stables" if stable else "renvois NON stabilisés")
total = page - 1

w = PdfWriter()
for f in fichiers:
    w.append(str(f))  # garde les destinations nommées : liens des appels de note vers les notes de fin
NUM = re.search(r"\d+", A.tome).group(0).zfill(2)  # "Tome 2" -> "02"
pdf = sortie / f"Tome-{NUM}_interieur-kdp-{SUFFIXE}.pdf"
with open(pdf, "wb") as fh:
    w.write(fh)

lignes, depassements = [], []
for i, (cle, debut) in enumerate(debuts):
    fin = debuts[i + 1][1] if i + 1 < len(debuts) else total + 1
    occupe = fin - debut
    if cle == "Notes":
        lignes.append(f"| Notes (fin de volume) | {debut} | {occupe} | — | hors chemin de fer |")
        continue
    a, _, b = cle.partition("-")
    budget = (int(b) - int(a) + 1 if b else 1) * (2 if A.double else 1)
    ecart = occupe - budget
    parite = ""
    if budget == 2 and debut % 2:
        parite = " — commence sur une page de droite"
    lignes.append(f"| {cle} | {debut} | {occupe} | {budget} | {'+' if ecart > 0 else ''}{ecart}{parite} |")
    if ecart > 0:
        depassements.append((ecart, cle))

depassements.sort(reverse=True)
pages_notes = next((total + 1 - d for c, d in debuts if c == "Notes"), 0)
rapport = [
    f"# {A.tome} — Calibrage de l'intérieur KDP, format {FMT.replace('x', ' × ')} pouces",
    "",
    "Marges miroir, corps 11 pt, notes de source renvoyées en fin de volume. "
    f"Généré par `outils/build_kdp.py --format {FMT}{' --double' if A.double else ''}`."
    + (" Chaque page du chemin de fer devient une double page, ouverte sur une page paire (à gauche) ; "
       "la page 1 est réservée au titre." if A.double else ""),
    "",
    f"**Pages physiques : {total}**, dont {total - pages_notes} pour les 64 pages du livre "
    f"et {pages_notes} pour les notes en fin de volume (budget du chemin de fer : {BUDGET_TOTAL}).",
    "",
    "Pages du livre qui débordent le plus : "
    + ", ".join(f"p. {c} (+{e})" for e, c in depassements[:10]) + ".",
    "",
    "Repère (7 × 10) : une page en corps 11 tient environ 450 mots sans image, "
    "environ 230 avec une image de 10 cm, la bulle et la légende.",
    "",
    "| Page du livre | Commence à | Pages occupées | Budget | Écart |",
    "|---|---|---|---|---|",
    *lignes,
    "",
]
(TOME / f"pdf/calibrage-kdp-{SUFFIXE}.md").write_text("\n".join(rapport), encoding="utf-8")
print(pdf, total)
