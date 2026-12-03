"""Tome 3, p. 21 : cône coupé. Échange les deux bouts (pédoncule en bas, pointe en haut)
sans toucher au sens des écailles : chaque ligne est resserrée ou élargie autour de l'axe."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter1d, map_coordinates

src, dst = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert("RGB")).astype(float)
H, W, _ = im.shape
m = im.min(axis=2) < 225
Y0, Y1 = 62, 776                      # corps du cône (sans le pédoncule)
g = np.zeros(H); d = np.zeros(H)
AX = 230.0
for y in range(H):
    xs = np.where(m[y])[0]
    if len(xs):
        g[y], d[y] = AX - xs.min(), xs.max() - AX
g = uniform_filter1d(g, 15); d = uniform_filter1d(d, 15)
out = np.full_like(im, 255.0)
yy, xx = np.mgrid[0:H, 0:W].astype(float)
sx = xx.copy()
for y in range(Y0, Y1):
    yf = Y0 + Y1 - 1 - y              # ligne dont on prend la largeur
    kg = min(max(g[yf], 2) / max(g[y], 2), 1.55); kd = min(max(d[yf], 2) / max(d[y], 2), 1.55)
    x = np.arange(W, dtype=float)
    sx[y] = np.where(x < AX, AX - (AX - x) / kg, AX + (x - AX) / kd)
body = np.stack([map_coordinates(im[..., c], [yy, sx], order=1, mode="constant", cval=255) for c in range(3)], -1)
ped = im[0:Y0 + 6][::-1]              # pédoncule, retourné
ped = np.where(ped.min(axis=2, keepdims=True) > 232, 255.0, ped); hp = ped.shape[0]
canvas = np.full((H + 10, W, 3), 255.0)
corps = body[Y0:Y1]
canvas[10:10 + corps.shape[0]] = corps
y_p = 10 + corps.shape[0] - 20
zone = canvas[y_p:y_p + hp]
hp = zone.shape[0]
canvas[y_p:y_p + hp] = np.minimum(zone, ped[:hp])
Image.fromarray(canvas.clip(0, 255).astype("uint8")).save(dst, quality=94)
