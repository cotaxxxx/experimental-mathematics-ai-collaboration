"""Sealed answer key for Experiment 5-2, check model c = 0 (chat, 2026-12-16).
f(theta) = K sin(theta) + L cos(theta) = R sin(theta + phi), R^2 = K^2 + L^2; on the plane R <= 2*sqrt(2) < pi.
Design section 5: fixed points (f_e, f_h, f_i) = (1, 1, 0) for 0 < R < 4; period-2 orbits (n_e, n_h, n_i) = (1, 1, 0)
for 0 < R < 2 and (0, 1, 1) for R > 2; R = 0 and R = 2 are degenerate. Cell (i, j) is K in [i/32, (i+1)/32],
L in [j/32, (j+1)/32]; R^2 is smallest at the lower-left corner and largest at the upper-right corner (K, L >= 0).
A cell is COUNTED iff R^2 > 0 on the closed cell and R^2 - 4 has one strict sign there. Exact rationals.
usage: python3 -I make_answer_key_5_2.py OUT.csv"""
import csv, sys
from fractions import Fraction as F
rows = []
for i in range(64):
    for j in range(64):
        lo = F(i, 32) ** 2 + F(j, 32) ** 2
        hi = F(i + 1, 32) ** 2 + F(j + 1, 32) ** 2
        if lo == 0:
            rows.append([i, j, 'UNDECIDED', '', '', '', '', '', '', 'DEGENERATE_R0'])
        elif hi < 4:
            rows.append([i, j, 'COUNTED', 1, 1, 0, 1, 1, 0, ''])
        elif lo > 4:
            rows.append([i, j, 'COUNTED', 1, 1, 0, 0, 1, 1, ''])
        else:
            rows.append([i, j, 'UNDECIDED', '', '', '', '', '', '', 'BOUNDARY_R2'])
with open(sys.argv[1], 'w', newline='') as o:
    w = csv.writer(o, lineterminator='\n')
    w.writerow(['i', 'j', 'status', 'f_e', 'f_h', 'f_i', 'n_e', 'n_h', 'n_i', 'reason'])
    w.writerows(rows)
