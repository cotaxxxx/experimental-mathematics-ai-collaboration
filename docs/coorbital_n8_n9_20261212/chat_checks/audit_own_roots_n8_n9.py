"""chat audit (own code): float search for the classes of the 1+N coorbital equations, N = 8, 9.
Used ONLY by the auditor to place roots in the makers' ledgers after their runs; never given to the makers.
Many random starts (gaps from a Dirichlet distribution, all >= 2pi/(3N)), Newton (scipy hybr) in angle variables,
classes = gap sequences up to cyclic shift and reflection (rounded to 1e-6 deg). NOT a proof of completeness."""
import json, sys
import numpy as np
from scipy.optimize import root as sroot
PI = np.pi
def f(t):
    t = np.mod(t, 2*PI); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
def F(x, N):
    a = np.concatenate(([0.0], x)); d = a[None, :] - a[:, None]
    M = np.where(np.eye(N, dtype=bool), 0.0, f(np.where(np.eye(N, dtype=bool), 1.0, d)))
    return M.sum(1)[1:]
def canon(g):
    gd = np.degrees(g); best = None
    for seq in (list(gd), list(gd[::-1])):
        for k in range(len(seq)):
            c = tuple(round(v, 6) for v in seq[k:]+seq[:k]); best = c if best is None or c < best else best
    return best
out = {}
for N in (8, 9):
    rng = np.random.default_rng(N); dl = 2*PI/(3*N); classes = {}; ok = 0; trials = 20000
    for _ in range(trials):
        g = dl + rng.dirichlet(np.ones(N)) * (2*PI - N*dl)
        x0 = np.cumsum(g)[:-1]
        s = sroot(F, x0, args=(N,), method="hybr", tol=1e-13)
        if not s.success: continue
        x = np.sort(np.mod(s.x, 2*PI))
        if np.max(np.abs(F(x, N))) > 1e-10: continue
        a = np.concatenate(([0.0], x)); gg = np.diff(np.concatenate((a, [2*PI])))
        if gg.min() < 1e-6: continue
        ok += 1; k = canon(gg); classes.setdefault(k, [0, gg.tolist()]); classes[k][0] += 1
    print(f"N={N}: trials {trials}, converged {ok}, classes {len(classes)}")
    for k, (cnt, gg) in sorted(classes.items(), key=lambda kv: -max(kv[0])):
        print(f"  hits {cnt:5d}  max gap {max(k):.6f} deg  min gap {min(k):.6f} deg  gaps {[round(v,4) for v in k]}")
    out[str(N)] = [{"hits": c, "gaps_rad": gg, "gaps_deg_canon": list(k)} for k, (c, gg) in classes.items()]
json.dump(out, open(sys.argv[1], "w"), indent=1)
