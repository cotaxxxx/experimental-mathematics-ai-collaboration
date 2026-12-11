"""chat audit: Newton probe inside the 224 reader leaves that the auditor's re-exclusion could not confirm.
Own code. Angle variables alpha_1..alpha_6 (alpha_0 = 0). For each leaf: Newton from the centre and from 20 random
points; report any root found inside (or near) the box and its class (gap sequence up to cyclic shift / reflection)."""
import json, sys
import numpy as np
from scipy.optimize import root as sroot
PI = np.pi; N = 7
def f(t):
    t = np.mod(t, 2*PI); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
def F(x):
    a = np.concatenate(([0.0], x)); return np.array([sum(f(a[j]-a[i]) for j in range(N) if j != i) for i in range(1, N)])
def canon(a):
    g = np.degrees(np.diff(np.concatenate((np.sort(np.mod(a, 2*PI)), [np.sort(np.mod(a, 2*PI))[0]+2*PI]))))
    best = None
    for seq in (list(g), list(g[::-1])):
        for k in range(N):
            c = tuple(round(v, 3) for v in seq[k:]+seq[:k]); best = c if best is None or c < best else best
    return best
KNOWN = {canon(np.radians(np.cumsum([0]+g[:-1]))): k for k, g in {
    "heptagon": [360/7]*7, "E179": [28.535506, 35.463237, 179.447175, 35.463237, 28.535506, 26.277669, 26.277669],
    "A69": [41.594733, 49.282395, 69.332270, 69.332270, 49.282395, 41.594733, 39.581203],
    "B60.55": [55.547507, 60.548136, 55.547507, 48.778453, 45.399971, 45.399971, 48.778453],
    "C60.39": [60.391818, 60.391818, 51.642868, 45.897464, 44.135698, 45.897464, 51.642868]}.items()}
R = [json.loads(l) for l in open(sys.argv[1])]
rng = np.random.default_rng(0); found = {}; inside_hits = 0; near = []
for r in R:
    lo, hi = np.array(r["lo"]), np.array(r["hi"]); hit_here = False
    starts = [(lo+hi)/2] + [lo + rng.random(6)*(hi-lo) for _ in range(20)]
    best = None
    for x0 in starts:
        s = sroot(F, x0, method="hybr", tol=1e-14)
        if not s.success or np.max(np.abs(F(s.x))) > 1e-10: continue
        a = np.concatenate(([0.0], s.x)); key = canon(a)
        cls = KNOWN.get(key, "NEW " + str(key))
        d = np.max(np.maximum(lo - s.x, s.x - hi).clip(0))   # distance outside the box (0 = inside)
        found[cls] = found.get(cls, 0) + 1
        if best is None or d < best[0]: best = (d, cls)
        if d == 0: hit_here = True
    inside_hits += hit_here
    near.append((r["id"], best))
print("leaves", len(R), "leaves with a Newton root inside the box:", inside_hits)
print("classes reached (counts over all starts):", found)
ds = [b[0] for _, b in near if b]
print("closest root to a leaf (rad, outside distance): min %.3e median %.3e max %.3e" % (min(ds), np.median(ds), max(ds)))
from collections import Counter
print("nearest class per leaf:", Counter(b[1] for _, b in near if b))
