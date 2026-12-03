"""Tome 3 — remonte en pleine définition les images recadrées et les montages.
Usage : python3 images_pleine_definition_tome3_montages.py <originaux> <images du dépôt> <copie des aperçus>"""
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images_pleine_definition_tome3.py')).read().split("if __name__")[0])
def P(ident):
    H = rd(hd[ident]); return cv2.resize(H, (1024, round(H.shape[0] * 1024 / H.shape[1])), interpolation=cv2.INTER_AREA)
remonte('p55-cone-dans-l-eau_JNHiq9bOq4.jpg', [(P('JNHiq9bOq4'), 'JNHiq9bOq4', None)])
remonte('p26-cone-sec-mouille_ks8ggAV16B-recadre.jpg', [(P('ks8ggAV16B'), 'ks8ggAV16B', None)])
remonte('p21-litiere-sous-la-neige_lJfyhADgv9-recadre.jpg', [(P('lJfyhADgv9'), 'lJfyhADgv9', None)])
remonte('p39-mort-debout-vingt-ans_SyE4Ek4Ub8-vertical.jpg', [(P('SyE4Ek4Ub8'), 'SyE4Ek4Ub8', (0, 0, 687, 558)), (P('SyE4Ek4Ub8'), 'SyE4Ek4Ub8', (0, 558, 687, 1116))], garde_blanc=True)
remonte('p16-galle-et-epicea-attaque_montage.jpg', [(P('huYFFygvqL'), 'huYFFygvqL', None), (P('LwvZdAzswO'), 'LwvZdAzswO', None)])
remonte('p49-sanglier-et-fromages_montage.jpg', [(P('gOCzYx6SXO'), 'gOCzYx6SXO', (0, 0, 600, 452)), (P('ks8NsWt16B'), 'ks8NsWt16B', (0, 486, 600, 780))])
remonte('p49-fromages-sangles_ks8NsWt16B-recadre.jpg', [(P('ks8NsWt16B'), 'ks8NsWt16B', None)])
# p28 : écaille et graine à gauche, cône coupé à droite (resserré à 85 %)
from PIL import Image
import numpy as np
b = Image.open(hd['0eyX7LNTfW']).convert('RGB'); k = b.height / 683
c = Image.open(hd['BhZKM8EoQR']).convert('L'); a = np.asarray(c).astype(float); a = np.clip((a - 20) * 255 / (232 - 20), 0, 255); c = Image.fromarray(a.astype('uint8'))
m = np.asarray(c) < 200; ys = np.where(m.any(1))[0]; xs = np.where(m.any(0))[0]
c = c.crop((xs.min() - 18, ys.min() - 12, xs.max() + 18, ys.max() + 12))
c.convert('RGB').save(I + '/p28-cone-coupe-graines-contre-l-axe_BhZKM8EoQR.jpg', quality=90)
h = round(665 * k); w = round(c.width * h / c.height * 0.85); c2 = c.resize((w, h), Image.LANCZOS)
out = Image.new('RGB', (round(725 * k) + w + round(20 * k), b.height), 'white'); out.paste(b.crop((0, 0, round(725 * k), b.height)), (0, 0)); out.paste(c2.convert('RGB'), (round(735 * k), round(9 * k)))
out = out.resize((MAXW, round(out.height * MAXW / out.width)), Image.LANCZOS); out.save(I + '/p28-ecaille-graine-cone-coupe_montage.jpg', quality=90); print('p28', out.size)
