# Audit's own exact check of the 147 KEY_N31 cells of the check model (perturbative, N_V=12).
# A fixed point in the box exists for (s,d) with m = s+2d-79 != 0 iff
#   m>0: -(5/8)m <= B <= (256/3)m ; m<0: (256/3)m <= B <= -(5/8)m ; B = s-4d+26.
# (G* = -12pi/(n-46) lies in [2.2, 2.9] for n in [29,33], inside [1/16,64].)
import csv, sys
from fractions import Fraction as F
def clip(poly, a, b, c):   # keep a*s + b*d + c >= 0
    out = []
    for k in range(len(poly)):
        P, Q = poly[k], poly[(k + 1) % len(poly)]
        fp, fq = a*P[0] + b*P[1] + c, a*Q[0] + b*Q[1] + c
        if fp >= 0: out.append(P)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq); out.append((P[0] + t*(Q[0]-P[0]), P[1] + t*(Q[1]-P[1])))
    return out
def area(poly):
    return abs(sum(poly[k][0]*poly[(k+1)%len(poly)][1] - poly[(k+1)%len(poly)][0]*poly[k][1] for k in range(len(poly)))) / 2
key = {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(sys.argv[1]))}
P = {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(sys.argv[2]))}
C = {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(sys.argv[3]))}
res = {}
for (i, j), r in key.items():
    if r['reason'] != 'KEY_N31': continue
    sq = [(F(i), F(j, 2)), (F(i+1), F(j, 2)), (F(i+1), F(j+1, 2)), (F(i), F(j+1, 2))]
    # m = s + 2d - 79 ; B = s - 4d + 26
    pos = clip(sq, 1, 2, -79)                                   # m >= 0
    pos = clip(pos, 1 + F(5,8), -4 + F(5,4), 26 - F(5,8)*79)    # B + (5/8)m >= 0
    pos = clip(pos, F(256,3) - 1, F(512,3) + 4, -F(256,3)*79 - 26)  # (256/3)m - B >= 0
    neg = clip(sq, -1, -2, 79)                                  # m <= 0
    neg = clip(neg, -1 - F(5,8), 4 - F(5,4), -26 + F(5,8)*79)   # -(5/8)m - B >= 0
    neg = clip(neg, 1 - F(256,3), -4 - F(512,3), 26 + F(256,3)*79)  # B - (256/3)m >= 0
    a = (area(pos) if len(pos) >= 3 else 0) + (area(neg) if len(neg) >= 3 else 0)
    touch = len(pos) > 0 or len(neg) > 0
    res[(i, j)] = (a > 0, touch, P[(i, j)]['status'], P[(i, j)]['n'], C[(i, j)]['status'], C[(i, j)]['n'])
from collections import Counter
print(len(res), Counter((v[0], v[1], v[2], v[3], v[4], v[5]) for v in res.values()))
