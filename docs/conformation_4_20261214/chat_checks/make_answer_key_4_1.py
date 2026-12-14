"""Sealed answer key of Experiment 4-1, kappa = 0 (chat). usage: python3 -I make_answer_key_4_1.py > ANSWER_KEY_EXPERIMENT_4_1.md"""
from fractions import Fraction as Q
import math
def touches(i, j):
    u0, u1 = Q(-8) + Q(i, 4), Q(-8) + Q(i + 1, 4)
    v0, v1 = Q(-4) + Q(j, 8), Q(-4) + Q(j + 1, 8)
    corners = [(u, v) for u in (u0, u1) for v in (v0, v1)]
    def lin(f):
        s = [f(u, v) for u, v in corners]
        return min(s) <= 0 <= max(s)
    if lin(lambda u, v: u - 4 * v + 9) or lin(lambda u, v: u + 4 * v + 9):  # g(1)=0, g(-1)=0
        return True
    vmin2 = Q(0) if v0 <= 0 <= v1 else min(v0 * v0, v1 * v1)
    vmax2 = max(v0 * v0, v1 * v1)
    lo, hi = u0 - 3 - vmax2 / 3, u1 - 3 - vmin2 / 3  # discriminant zero: u = 3 + v^2/3
    return lo <= 0 <= hi
def m_at(u, v):
    D = 4 * v * v + 12 * (3 - u)
    if D <= 0: return 1
    r = [(2 * v + s * math.sqrt(D)) / 12 for s in (1, -1)]  # roots of 6c^2 - 2vc - (3-u)/2
    return 1 + sum(1 for c in r if -1 < c < 1)
print("# ANSWER KEY — Experiment 4-1, kappa = 0 (sealed)\n")
print("V'(phi) = sin(phi) g(cos phi), g(c) = -6c^2 + 2vc + (3-u)/2. One torsion: minima m = 1 + #roots of g in (-1,1).")
print("Two torsions, kappa = 0: minima m^2, saddles 2m^2, maxima m^2. Count changes on u = 4v - 9 (g(1)=0), u = -4v - 9 (g(-1)=0), u = 3 + v^2/3 (double root).")
print("Cells touched (closed) by these curves: BOUNDARY (no count). Others: m at the cell centre.\n")
print("i,j,status,minima,saddles,maxima")
tally = {}
for i in range(64):
    for j in range(64):
        if touches(i, j):
            print(f"{i},{j},BOUNDARY,,,"); tally['B'] = tally.get('B', 0) + 1
        else:
            u = -8 + (i + 0.5) / 4; v = -4 + (j + 0.5) / 8; m = m_at(u, v)
            print(f"{i},{j},COUNT,{m*m},{2*m*m},{m*m}"); tally[m] = tally.get(m, 0) + 1
print("\ntally (m: cells):", dict(sorted(tally.items(), key=str)))
