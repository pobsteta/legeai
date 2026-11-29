#!/bin/sh
# Intérieur KDP du tome 2 (7 × 10 pouces, doubles pages), couleur bleu nuit.
cd "$(dirname "$0")/../../.." && LEGEAI_FOND_REGARD="#E9EDF3" python3 outils/build_kdp.py --tome-dir tomes/02-le-sapin \
  --livraisons livraison-1-p01-07,livraison-1-p08-12,livraison-1-p13-17,livraison-1-p18-22,livraison-1-p23-27,livraison-2-p28-39,livraison-2b-p40-45,livraison-3-p46-53,livraison-4-p54-64 \
  --tome "Tome 2" --titre "Le Sapin pectiné" --couleur "#1F3352" --format 7x10 --double
