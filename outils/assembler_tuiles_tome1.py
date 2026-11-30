import glob, os, sys, json
import numpy as np
from PIL import Image
D = glob.glob('/tmp/claude-tool-results/*/')[0]
I = '/home/claude/legeai/tomes/01-le-chene/images/'
def grid(W, H, cols, rows):
    xs = [(i * (W // cols), W // cols if i < cols - 1 else W - (cols - 1) * (W // cols)) for i in range(cols)]
    ys = []; y = 0
    for r in rows: ys.append((y, r)); y += r
    assert y == H, (W, H, rows)
    return [(x, y, w, h) for (y, h) in ys for (x, w) in xs]
L32 = lambda: (1760, 1181, grid(1760, 1181, 2, [591, 590]))
L169 = lambda: (1760, 990, grid(1760, 990, 2, [495, 495]))
L43 = lambda: (1760, 1314, grid(1760, 1314, 2, [657, 657]))
P = lambda: (1792, 2400, grid(1792, 2400, 2, [800, 800, 800]))
SPEC = {
 'p09-rameau-quatre-stades_LwdhdMFswO.jpg': L169(), 'p10-chaton-fleurs-femelles_jUemeePLD0.jpg': L32(),
 'p12-pousse-saint-jean_8a424ZkIrU.jpg': L32(), 'p14-cinq-galles_P3fbf7X42C.jpg': L32(), 'p16-balanin_1lM8DLbr4r.jpg': L32(),
 'p17-rameau-fin-aout_mE6ziQThJQ.jpg': L32(), 'p19-six-glands-six-signatures_79mQhG1JAL.jpg': L169(),
 'p20-jacques-planteur_1lM8Digr4r.jpg': L43(), 'p22-friche-novembre_TdlyUrAVNR.jpg': L32(), 'p23-parc-vers-1900_p8wp5mKehw.jpg': L32(),
 'p26-abroutissement_gOoftQtSXO.jpg': L32(), 'p28-gland-en-coupe_vQ3Y2B6a47.jpg': L32(), 'p29-nature-morte-glands_s7Xvtwml8e.jpg': L32(),
 'p30-village-vue-aerienne_UPIEaNjwny.jpg': L43(), 'p31-gland-plantule_yiaqQnJPW9.jpg': L169(), 'p33-quatre-ages_jUem8GELD0.jpg': L169(),
 'p39-mort-debout-couche_bxcdeK15Y2.jpg': L169(), 'p42-43-cinq-a-connaitre_3zHxrVyREY.jpg': L169(),
 'p44-trois-chenes-trois-vies_fHZ079WCDY.jpg': (1760, 982, grid(1760, 982, 2, [491, 491])),
 'p49-grimoire-ecorce-galles_tCNGnybmZJ.jpg': L32(), 'p50-frise-chene-et-pouvoir_9ZEK5KCNYZ.jpg': L169(),
 'p53-haie-en-octobre_P3fbqx242C.jpg': L169(), 'p56-quatre-gestes_9ZE1tRYNYZ.jpg': L169(), 'p62-jacques-au-bureau_KLT8GUEkqp.jpg': L32(),
 'p32-six-dangers_O6vHu08ynm.jpg': (1760, 1760, grid(1760, 1760, 2, [587, 587, 586])),
 'p45-komorebi_cpLJ7EC0eP.jpg': (960, 1286, grid(960, 1286, 1, [643, 643])),
 'p23-chene-janvier_Cq20z2lEEy.jpg': (960, 1286, grid(960, 1286, 1, [643, 643])),
}
for f in ['p01-gland-germe_TdlylfPVNR', 'p03-jacques-porteur_fHZcZSSCDY', 'p08-chene-fin-avril_fHZcZ44CDY', 'p11-chenille-mesange_u5GVGWBQLD',
          'p13-canopee-vue-d-en-bas_fHZcZBBCDY', 'p15-cerne-agrandi_mE6z6tAhJQ', 'p18-chene-octobre-glandee_0esOlItTfW',
          'p21-gland-sous-la-litiere_iGFrbhR3uK', 'p24-ecorce-habitee_lJBaItBgv9', 'p25-rondelle-tariere_8a426AKIrU',
          'p27-friche-fin-mars_8a4GANaIrU', 'p34-chene-ete-adulte_6AQ15hhiJO', 'p35-sous-terre_MBS4OsnDCm',
          'p37-vieux-chene-senescent_s7Xvto4l8e', 'p38-hotes-du-vieux-bois_1lM8te4r4r', 'p40-41-immeuble_XmO3iv5Bfo',
          'p63-branche-de-sapin_If9zwbYtvE']:
    SPEC[f + '.jpg'] = P()
OLD = '/tmp/hd/old/'
os.makedirs(OLD, exist_ok=True)
import shutil
for f in SPEC:
    if not os.path.exists(OLD + f): shutil.copy(I + f, OLD + f)   # garde la version 1024 px comme référence
# candidats par taille
cands = {}
for f, (W, H, tiles) in SPEC.items():
    ref = np.asarray(Image.open(OLD + f).convert('L'), dtype='float32'); ph, pw = ref.shape
    for t in tiles:
        x, y, w, h = t
        r = ref[int(round(y * ph / H)):int(round((y + h) * ph / H)), int(round(x * pw / W)):int(round((x + w) * pw / W))]
        cands.setdefault((w, h), []).append((f, t, r))
blobs = sorted(glob.glob(D + 'mcp-Magnific-blob-*'))
pairs = []
for b in blobs:
    im = Image.open(b)
    for (f, t, r) in cands.get(im.size, []):
        small = np.asarray(im.convert('L').resize((r.shape[1], r.shape[0]), Image.LANCZOS), dtype='float32')
        pairs.append((float(np.abs(small - r).mean()), b, f, t))
pairs.sort()
usedb, usedt, got = set(), set(), {}
for s, b, f, t in pairs:
    if b in usedb or (f, t) in usedt: continue
    if s > 25: continue
    usedb.add(b); usedt.add((f, t)); got.setdefault(f, {})[t] = (b, s)
done = []
for f, (W, H, tiles) in SPEC.items():
    g = got.get(f, {})
    if len(g) < len(tiles):
        if g: print('INCOMPLET', f, len(g), '/', len(tiles))
        continue
    out = Image.new('RGB', (W, H), 'white')
    for t in tiles: out.paste(Image.open(g[t][0]).convert('RGB'), (t[0], t[1]))
    out.save(I + f, quality=95, dpi=(300, 300), subsampling=0)
    ref = np.asarray(Image.open(OLD + f).convert('L'), dtype='float32')
    chk = np.asarray(out.convert('L').resize((ref.shape[1], ref.shape[0]), Image.LANCZOS), dtype='float32')
    done.append(f); print('OK %-50s %dx%d ecart %.1f max tuile %.1f' % (f[:50], W, H, np.abs(chk - ref).mean(), max(v[1] for v in g.values())))
print(len(done), '/', len(SPEC), 'images assemblées ;', len(blobs), 'tuiles lues,', len(blobs) - len(usedb), 'non attribuées')
