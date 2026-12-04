#!/bin/sh
# Intérieur KDP du tome 4 (7 × 10 pouces, doubles pages), couleur provisoire « orange de zeste » #B85A12 (à valider par l'auteur).
cd "$(dirname "$0")/../../.." && LEGEAI_SANS_BLANCHES=1 LEGEAI_BULLES_DROITE_SEULES=1 LEGEAI_FOND_REGARD="#F6ECE1" python3 outils/build_kdp.py --tome-dir tomes/04-le-douglas \
  --livraisons livraison-1-p01-07,livraison-1-p08-12,livraison-1-p13-17,livraison-1-p18-22,livraison-1-p23-27,livraison-2-p28-39,livraison-2b-p40-45,livraison-3-p46-53,livraison-4-p54-64 \
  --tome "Tome 4" --titre "Le Douglas" --couleur "#B85A12" --format 7x10 --double
