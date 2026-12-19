"""Sealed answer for the 6-2 check model (DEP perturbative approximation, eqs. 35-38), N_V = 12.
Exact rational arithmetic; pi enters only through t = 46 - 3*pi/16 and is bounded by rationals with a margin.
Cell (i, j): N_S in [i, i+1], N_D in [j/2, (j+1)/2]. Box: G in [1/16, 64], Lambda in [-64, 15/32].
n = N_S + 2 N_D - 4 N_V; the only fixed point with G != 0 has G* = -12 pi/(n - 46),
Lambda* = -(3/4)(N_S - 4 N_D + 2 N_V + 2)/(n - 31), theta1 = 2, theta2 = 4(n - 31)/(n - 46) (real).
G* > 0 iff n < 46; G* <= 64 iff n <= t; G* >= 1/16 always here. At n = 31 there is no fixed point and theta2 = 0.
"""
import csv, sys
from fractions import Fraction as F
NV = 12
PI_LO, PI_HI = F(314159, 100000), F(314160, 100000)
T_LO, T_HI = 46 - 3 * PI_HI / 16, 46 - 3 * PI_LO / 16   # t in (T_LO, T_HI)
GLO, GHI, LLO, LHI = F(1, 16), F(64), F(-64), F(15, 32)
rows = []
for i in range(64):
    for j in range(64):
        corners = [(F(a), F(b, 2)) for a in (i, i + 1) for b in (j, j + 1)]
        ns = [s + 2 * d - 4 * NV for s, d in corners]
        lo, hi = min(ns), max(ns)
        def und(reason):
            rows.append([i, j, 'UNDECIDED', '', '', '', '', '', '', '', reason])
        if lo <= 31 <= hi:
            und('KEY_N31'); continue
        if not (hi < T_LO or lo > T_HI):    # the cell may contain n = t (G* = 64): undecided
            und('KEY_GMAX'); continue
        if lo > T_HI:                       # G* < 0, none, or G* > 64: nothing in the box
            rows.append([i, j, 'COUNTED', 0, 0, 0, 0, 0, 0, 0, '']); continue
        # here n < t for every corner (hence everywhere in the cell, n is linear); n - 31 has one sign
        sgn = 1 if lo > 31 else -1
        def lam_side(bound):                # sign of (Lambda* - bound) at each corner, exactly
            out = []
            for (s, d), n in zip(corners, ns):
                B = s - 4 * d + 2 * NV + 2
                lam = -F(3, 4) * B / (n - 31)
                out.append((lam > bound) - (lam < bound))
            return out
        up, dn = lam_side(LHI), lam_side(LLO)
        # Lambda* is a ratio of linear functions with a denominator of fixed sign: its sign conditions are linear,
        # so strict agreement at the four corners holds on the whole cell.
        if all(v < 0 for v in up) and all(v > 0 for v in dn):
            r_pp, r_pm = (1, 0) if sgn < 0 else (0, 1)
            rows.append([i, j, 'COUNTED', 1, r_pp, r_pm, 0, 0, 0, r_pp - r_pm, ''])
        elif all(v > 0 for v in up) or all(v < 0 for v in dn):
            rows.append([i, j, 'COUNTED', 0, 0, 0, 0, 0, 0, 0, ''])
        else:
            und('KEY_LAMBDA_BOX')
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['i', 'j', 'status', 'n', 'r_pp', 'r_pm', 'r_mm', 'c_p', 'c_m', 'W', 'reason'])
    w.writerows(rows)
