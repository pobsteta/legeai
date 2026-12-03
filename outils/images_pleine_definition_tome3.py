# -*- coding: utf-8 -*-
"""Remplace les aperçus des images du tome 3 par les originaux en pleine définition (dossier HD donné en argument)."""
import os, re, sys, json
import numpy as np, cv2
from PIL import Image
HD = sys.argv[1]; I = sys.argv[2]; LOW = sys.argv[3]      # originaux ; images du dépôt ; copie des aperçus d'avant
MAXW = 1800
hd = {re.search(r'_([A-Za-z0-9]{10})\.jpg$', f).group(1): os.path.join(HD, f) for f in os.listdir(HD)}
def rd(p): return cv2.cvtColor(np.asarray(Image.open(p).convert('RGB')), cv2.COLOR_RGB2BGR)
def wr(p, a, q=90):
    h, w = a.shape[:2]
    if w > MAXW: a = cv2.resize(a, (MAXW, round(h * MAXW / w)), interpolation=cv2.INTER_AREA)
    Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)).save(p, quality=q); return a.shape[1], a.shape[0]
def diff(a, b):
    return float(np.abs(cv2.GaussianBlur(a, (0, 0), 2).astype(int) - cv2.GaussianBlur(b, (0, 0), 2).astype(int)).mean())
sift = cv2.SIFT_create(4000)
def affine(P, L, box=None):
    x0, y0, x1, y1 = box or (0, 0, L.shape[1], L.shape[0]); Lr = L[y0:y1, x0:x1]
    k1, d1 = sift.detectAndCompute(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY), None)
    k2, d2 = sift.detectAndCompute(cv2.cvtColor(Lr, cv2.COLOR_BGR2GRAY), None)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2); g = [a for a, b in m if a.distance < 0.7 * b.distance]
    src = np.float32([k1[a.queryIdx].pt for a in g]); dst = np.float32([k2[a.trainIdx].pt for a in g]) + [x0, y0]
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.0)
    return M, int(inl.sum()), len(g)
def remonte(nom_L, parts, sortie=None, garde_blanc=False):
    """parts : [(aperçu d'origine, identifiant, boîte dans L ou None)]"""
    L = rd(os.path.join(LOW, nom_L)); res = []
    for P_nom, ident, box in parts:
        P = rd(os.path.join(LOW, P_nom)) if isinstance(P_nom, str) else P_nom
        H = rd(hd[ident]); M, ni, ng = affine(P, L, box)
        s = float(np.hypot(M[0, 0], M[1, 0])); r = H.shape[1] / P.shape[1]
        res.append((P, H, M, s, r, box)); print('   ', ident, 'échelle %.3f' % s, 'rotation %.3f' % M[0, 1], 'points', ni, '/', ng)
    K = min(max(r / s for _, _, _, s, r, _ in res), 4.0)
    W, Hh = round(L.shape[1] * K), round(L.shape[0] * K)
    out = cv2.resize(L, (W, Hh), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    for P, H, M, s, r, box in res:
        wl = cv2.warpAffine(P, M, (L.shape[1], L.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 255, 0))
        dd = np.abs(cv2.GaussianBlur(wl, (0, 0), 2).astype(int) - cv2.GaussianBlur(L, (0, 0), 2).astype(int)).max(axis=2)
        mask = (dd < 28).astype(np.uint8)
        if box:
            bm = np.zeros_like(mask); bm[box[1]:box[3], box[0]:box[2]] = 1; mask &= bm
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        A = M.copy(); A[:, :2] = K * M[:, :2] / r; A[:, 2] = K * M[:, 2]
        wh = cv2.warpAffine(H, A, (W, Hh), flags=cv2.INTER_AREA if K * s / r < 0.9 else cv2.INTER_CUBIC, borderValue=(255, 255, 255)).astype(np.float32)
        mk = cv2.GaussianBlur(cv2.resize(mask.astype(np.float32), (W, Hh), interpolation=cv2.INTER_LINEAR), (0, 0), 1.5)[..., None]
        out = out * (1 - mk) + wh * mk; print('    couverture %.0f %%' % (100 * mask.mean()))
    if garde_blanc:
        wb = (cv2.GaussianBlur(L, (0, 0), 3).min(axis=2) > 247).astype(np.uint8); wb = cv2.erode(wb, np.ones((9, 9), np.uint8))
        wk = cv2.GaussianBlur(cv2.resize(wb.astype(np.float32), (W, Hh)), (0, 0), 2)[..., None]; out = out * (1 - wk) + 255 * wk
    o = out.clip(0, 255).astype(np.uint8); sz = wr(os.path.join(I, sortie or nom_L), o)
    chk = diff(cv2.resize(o, (L.shape[1], L.shape[0]), interpolation=cv2.INTER_AREA), L)
    print(nom_L, '->', sz, 'écart %.1f' % chk); return chk
if __name__ == '__main__':
    faits = []
    # 1. fichiers simples : l'original, tel quel, si l'aperçu lui correspond
    for f in sorted(os.listdir(LOW)):
        m = re.fullmatch(r'(p[\d-]+-.*)_([A-Za-z0-9]{10})\.jpg', f)
        if not m or m.group(2) not in hd: continue
        L = rd(os.path.join(LOW, f)); H = rd(hd[m.group(2)])
        if abs(L.shape[1] / L.shape[0] - H.shape[1] / H.shape[0]) < 0.01:
            e = diff(cv2.resize(H, (L.shape[1], L.shape[0]), interpolation=cv2.INTER_AREA), L)
            if e < 6:
                print(f, '->', wr(os.path.join(I, f), H), 'écart %.1f' % e); faits.append(f); continue
        print(f, ': à remonter'); remonte(f, [(L, m.group(2), None)]) if False else None
        faits.append('!' + f)
    print([f for f in faits if f.startswith('!')])
