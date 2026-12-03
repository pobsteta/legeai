#!/bin/sh
# Intérieur KDP du tome 3 (7 × 10 pouces, doubles pages), couleur « roux de cône » #8A4A22, validée par l'auteur le 3 décembre 2026.
cd "$(dirname "$0")/../../.." && LEGEAI_SANS_BLANCHES=1 LEGEAI_FOND_REGARD="#F3ECE4" python3 outils/build_kdp.py --tome-dir tomes/03-l-epicea \
  --livraisons livraison-1-p01-07,livraison-1-p08-12,livraison-1-p13-17,livraison-1-p18-22,livraison-1-p23-27,livraison-2-p28-39,livraison-2b-p40-45,livraison-3-p46-53,livraison-4-p54-64 \
  --tome "Tome 3" --titre "L'Épicéa" --couleur "#8A4A22" --format 7x10 --double
