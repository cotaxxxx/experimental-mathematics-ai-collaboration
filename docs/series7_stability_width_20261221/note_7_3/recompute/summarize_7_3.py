"""Summarise recompute_7_3.py output: every number the note attributes to the writer's calculation.

Usage: python summarize_7_3.py OUT_PREFIX a.json [b.json ...]      (numpy only; g means g_eff)
Writes OUT_PREFIX_cells.csv and OUT_PREFIX_columns.csv.
"""
import json, sys
from fractions import Fraction as F
import numpy as np
C = {c["k"]: c for f in sys.argv[2:] for c in json.load(open(f))}
assert sorted(C) == list(range(-11, 11))
cells = ["k,n1,g_eff,p1,p1prime,p2,p2prime,g_of_ref1,label,V_1e-36_M4^4,D_1e-36_M4^4,min_hessian_eigenvalue"]
cols = ["k,n1,n_N,n_P,n_X,first_P,last_P,g_zero,g_fold,slope_dg0_dn1sq"]
tot, small, below, steps = dict(P=0, N=0, X=0), [], 0, []
for k, c in sorted(C.items()):
    n1 = F(2, 3)+F(4*k, 3)
    for g, lab, V, D, e in c["cells"]:
        p1, q1, p2, q2, G = 4+8*k, -4-8*k, 4, -4, g+2+4*k          # representative in section 2
        assert G % 8 == 0 and p1 % 8 == q1 % 8 == 4
        assert p1+F(5, 6)*q1 == n1 and p2+F(5, 6)*q2 == F(2, 3) and G-F(q1*q2, 8) == g
        tot[lab] += 1
        cells.append(f"{k},{n1},{g},{p1},{q1},{p2},{q2},{G},{lab}," + (",," if V is None else f"{V:.6f},{D:.4f},{e:.3f}"))
    P = [x for x in c["cells"] if x[1] == "P"]; N = [x for x in c["cells"] if x[1] == "N"]
    small += [(x[2], str(n1), x[0], x[2]/x[3]*1e6) for x in P]; below += sum(x[2] < 279e-6*x[3] for x in P)
    steps.append(P[0][2]-N[-1][2])
    cols.append(f"{k},{n1},{len(N)},{len(P)},{len(c['cells'])-len(N)-len(P)},{P[0][0]},{P[-1][0]},{c['g0']:.6f},{c['fold']:.5f},{c['slope']:.6f}")
open(sys.argv[1]+"_cells.csv", "w").write("\n".join(cells)+"\n")
open(sys.argv[1]+"_columns.csv", "w").write("\n".join(cols)+"\n")
x = np.array([c["n1"]**2 for c in (C[k] for k in range(11))])/196; g0 = np.array([C[k]["g0"] for k in range(11)])
prim = np.polyint(np.polyfit(x, [C[k]["slope"] for k in range(11)], 4))
curve = g0[0]+196*(np.polyval(prim, x)-np.polyval(prim, x[0]))
w = [c["fold"]-c["g0"] for c in C.values()]
print("labels", tot, "cells", len(cells)-1)
print("P with V < 279 ppm of D:", below)
print("smallest V (V, n1, g_eff, ppm of D):", sorted(small)[:3])
print("step of V across zero: %.3f - %.3f" % (min(steps), max(steps)))
print("ref. column: zero %.6f fold %.4f" % (C[0]["g0"], C[0]["fold"]))
print("fold - zero: %.2f - %.2f" % (min(w), max(w)), " drop of zero, |n1| 2/3 -> 14: %.2f" % (g0[0]-g0[-1]))
print("slope at n1 = 2/3, 14: %.4f %.4f" % (C[0]["slope"], C[10]["slope"]))
print("integrated slope vs zeros, max error: %.5f" % np.abs(curve-g0).max())
print("fit of the note, max error: %.4f" % max(abs(c["g0"]-(79857.85-5.1*c["n1"]**2+.00081*c["n1"]**4)) for c in C.values()))
print("n1 vs -n1: zero %.6f fold %.6f" % tuple(max(abs(C[k][a]-C[-1-k][a]) for k in range(11)) for a in ("g0", "fold")))
