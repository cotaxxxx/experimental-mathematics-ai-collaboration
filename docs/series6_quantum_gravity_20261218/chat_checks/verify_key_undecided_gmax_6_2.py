# Audit's own exact check (written after both runs and after opening the key) of the key-undecided
# KEY_GMAX cells of the check model (perturbative, N_V=12). A fixed point in the box needs
# G* = 12 pi/(46-n) <= 64, i.e. n <= t = 46 - 3pi/16, and Lambda* in [-64, 15/32]; with m = n-31 > 0 this is
# -(5/8)m <= B <= (256/3)m, B = s-4d+26. Using n <= T_HI (a superset) makes "empty" a proof of no fixed point.
# Usage: python3 -I verify_key_undecided_gmax_6_2.py KEY.csv PRIMARY.csv CHECK.csv
import csv, sys
from collections import Counter
from fractions import Fraction as F
def clip(poly, a, b, c):
    out = []
    for k in range(len(poly)):
        P, Q = poly[k], poly[(k + 1) % len(poly)]
        fp, fq = a*P[0] + b*P[1] + c, a*Q[0] + b*Q[1] + c
        if fp >= 0: out.append(P)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq); out.append((P[0] + t*(Q[0]-P[0]), P[1] + t*(Q[1]-P[1])))
    return out
T_HI = 46 - 3 * F(314159, 100000) / 16
L = lambda p: {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(p))}
K, P, C = L(sys.argv[1]), L(sys.argv[2]), L(sys.argv[3])
out = Counter()
for (i, j), r in K.items():
    if r['reason'] != 'KEY_GMAX': continue
    p = [(F(i), F(j, 2)), (F(i+1), F(j, 2)), (F(i+1), F(j+1, 2)), (F(i), F(j+1, 2))]
    p = clip(p, -1, -2, 48 + T_HI)
    p = clip(p, 1, 2, -79)
    p = clip(p, 1 + F(5, 8), -4 + F(5, 4), 26 - F(5, 8) * 79)
    p = clip(p, F(256, 3) - 1, F(512, 3) + 4, -F(256, 3) * 79 - 26)
    out[(len(p) > 0, P[(i, j)]['status'], P[(i, j)]['n'], C[(i, j)]['status'], C[(i, j)]['n'])] += 1
print(dict(out))
