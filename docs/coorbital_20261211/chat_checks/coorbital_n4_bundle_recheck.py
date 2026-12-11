"""chat audit of the N=4 coorbital primary bundle (Astra, GeoEnclosure astra/coorbital-n4-20261211 @ 08058d9).
Imports nothing from the bundle and runs none of its code. Floating point, NOT a proof.

 1. own census of the equal-mass 1+4 angular equations (random starts), classes up to rotation/reflection/relabelling
 2. the collision lemma of DERIVATION.md: the two inequalities sampled densely, and the chain bound
 3. the entry witnesses (solver 0_*, reader 1_*): K strictly inside X, X wholly physical (gaps >= 1/256 turn),
    the auditor's float root inside K, the three max-gap intervals pairwise disjoint
usage: python3 -I coorbital_n4_bundle_recheck.py <examples/coorbital-n4>"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import root

D = Path(sys.argv[1]); S = 1 << 48; GAP = S // 256; out = []; bad = 0
def say(s): out.append(s)
def f(t):
    s = np.sin(t/2); return np.sin(t)*(1-1/(8*np.abs(s)**3))
def F(x):
    a = np.concatenate(([0.0], x)); return np.array([sum(f(a[j]-a[i]) for j in range(4) if j != i) for i in range(1, 4)])
def canon(a):
    a = np.sort(np.mod(a, 2*np.pi)); g = np.diff(np.concatenate((a, [a[0]+2*np.pi])))
    return min(tuple(np.round(np.degrees(np.roll(s, k)), 4)) for s in (g, g[::-1]) for k in range(4))
rng = np.random.default_rng(20261211); classes = {}; roots = {}
for _ in range(20000):
    r = root(F, np.sort(rng.uniform(0.05, 2*np.pi-0.05, 3)), method="hybr", tol=1e-14)
    if np.max(np.abs(F(r.x))) > 1e-11: continue
    a = np.mod(np.concatenate(([0.0], r.x)), 2*np.pi); a.sort()
    if np.min(np.diff(np.concatenate((a, [a[0]+2*np.pi])))) < 1e-3: continue
    c = canon(a); k = tuple(round(v, 2) for v in c)
    classes.setdefault(k, [c, 0]); classes[k][1] += 1; roots.setdefault(k, a/(2*np.pi))
for k, (c, n) in sorted(classes.items(), key=lambda kv: max(kv[1][0])):
    say(f"[1] class max gap {max(c):9.4f} deg, hits {n:5d}, gaps {c}")
say(f"[1] classes found: {len(classes)}"); bad += (len(classes) != 3)
# ---------- 2. collision lemma ----------
u = np.linspace(1e-6, 0.25, 200001)
fu = np.sin(u) - np.cos(u/2)/(4*np.sin(u/2)**2)
ok_a = bool(np.all(fu < -1/(2*u**2)))
t = np.linspace(1e-6, np.pi-1e-9, 200001)
ft = -np.sin(t) + np.cos(t/2)/(4*np.sin(t/2)**2)
ok_b = bool(np.all(ft <= np.pi**2/(4*t**2)))
v = np.linspace(1e-6, np.pi, 200001); ok_c = bool(np.all(np.sin(v) - np.cos(v/2)/(4*np.sin(v/2)**2) <= 1))
chain = (1+math.pi+math.pi**2+math.pi**3)/40
say(f"[2] f(u) < -1/(2u^2) on (0,1/4]: {ok_a};  backward f <= pi^2/(4t^2) on (0,pi): {ok_b};  forward f <= 1 on (0,pi]: {ok_c};  "
    f"2pi/256 = {2*math.pi/256:.5f} < 1/40;  pi^2/40 = {math.pi**2/40:.4f} < 1/4;  chain sum {chain:.4f} < 2pi")
bad += (not ok_a) + (not ok_b) + (not ok_c) + (not (2*math.pi/256 < 1/40)) + (not (math.pi**2/40 < 0.25)) + (not chain < 2*math.pi)
# ---------- 3. entry witnesses ----------
def gaps_A(X):
    # positions (0,x,y,z) in ticks; gap forms over the box
    (x0, x1), (y0, y1), (z0, z1) = X
    return [(x0, x1), (y0-x1, y1-x0), (z0-y1, z1-y0), (S-z1, S-z0)]
def reps(a):
    res = []
    for d in (1, -1):
        for s in range(4):
            q = np.sort(np.mod(d*(a-a[s]), 1.0)); res.append(q[1:])
    return res
by_max = {max(c): k for k, (c, n) in classes.items()}
for role in ("0", "1"):
    mg = []
    for cid in ("E1", "E2", "E3"):
        rec = json.loads((D/"entry_results"/f"{role}_{cid}.json").read_text())
        w = [tr["value"] for tr in rec["trials"] if tr["value"]][-1]
        X, K = w["X"], w["K"]
        inside = all(a0 < k0 and k1 < a1 for (a0, a1), (k0, k1) in zip(X, K))
        phys = all(lo >= GAP for lo, hi in gaps_A(X))
        lo, hi = (v/S*360 for v in w["max_gap"])
        k = by_max[min(by_max, key=lambda m: abs(m-(lo+hi)/2))]
        hit = any(all(K[i][0] <= q[i]*S <= K[i][1] for i in range(3)) for q in reps(roots[k]))
        say(f"[3] {'solver' if role == '0' else 'reader'} {cid}: radius 2^-{w['radius_bits']}, K strictly inside X {inside}, X physical {phys}, "
            f"auditor root in K {hit}, max gap [{lo:.3f}, {hi:.3f}] deg")
        bad += (not inside) + (not phys) + (not hit); mg.append(tuple(w["max_gap"]))
    mg.sort(); disj = all(mg[i][1] < mg[i+1][0] for i in range(len(mg)-1))
    say(f"[3] {'solver' if role == '0' else 'reader'}: max-gap intervals pairwise disjoint {disj}"); bad += (not disj)
say(f"\nproblems: {bad}")
print("\n".join(out))
