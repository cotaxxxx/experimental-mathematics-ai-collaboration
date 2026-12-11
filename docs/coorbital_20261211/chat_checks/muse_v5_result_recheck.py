"""chat audit: re-reading of Muse's coorbital check results (GeoEnclosure muse/coorbital-check-20261211 @ 90138ad):
v5 solver ledgers (runs/v5/n4_solver, n6_solver) and v3 reader ledgers (runs/v3/n4_reader, n6_reader).
Own code only; imports nothing from the bundle and runs none of its code. Floating point with margins: NOT a proof.

 1. tree: every 'bisected' node has exactly two children; each child's recorded box lies inside one half of the
    parent's recorded box, split at the midpoint of some coordinate (the solver splits the widest edge, the reader
    uses its own rule), the two children taking different halves; recorded boxes smaller than their half are counted
    as 'shrunk' (constraint propagation or Krawczyk contraction). Certified children may be larger (box inflation
    for the certificate) and are counted separately.
 2b. one N=4 solver leaf (1862) needs tighter arithmetic: see muse_v5_leaf1862_check.py.
 2. solver excluded leaves: the auditor's own evaluation (all N rows, natural form; own Krawczyk with a feasible
    midpoint; own bisection <= 12 levels / 4096 boxes) excludes zeros.
 3. roots: every representation (cyclic shift, reflection) of the auditor's float roots of each class lands in a
    'certified' leaf, never in an excluded leaf and never in a shrunk-away part, in all four ledgers.
usage: python3 -I muse_v5_result_recheck.py <examples/coorbital-check>"""
import json, sys
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.optimize import root

D = Path(sys.argv[1]); PI = np.pi; out = []; bad = 0
def say(s): out.append(s); print(s, flush=True)
def f(t): t = np.mod(t, 2*PI); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
def fp(t): s = np.sin(t/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
lo_, hi_ = 1.0, 3.0
for _ in range(200):
    mid = (lo_+hi_)/2
    if fp(mid) > 0: lo_ = mid
    else: hi_ = mid
THA = (lo_+hi_)/2
def pad(a, b): e = 1e-9*(1+max(abs(a), abs(b))); return a-e, b+e
def frange(a, b):
    v = [f(a), f(b)] + [f(t) for t in (THA, 2*PI-THA) if a < t < b]; return pad(min(v), max(v))
def fprange(a, b):
    v = [fp(a), fp(b)] + ([-7/8] if a < PI < b else []); return pad(min(v), max(v))
# ---------- float roots ----------
SEEDS = {4: {"square": [90]*4, "60-120": [60, 60, 120, 120], "kite": [41.4977207, 37.3559081, 41.4977207, 239.6486504]},
         6: {"hexagon": [60]*6, "type-A": [47.5240066, 40.5198694, 40.5198694, 47.5240066, 91.9561240, 91.9561240],
             "type-B": [30.0127857, 28.5367337, 30.0127857, 36.3094839, 198.8187272, 36.3094839]}}
def Fg(g, N):
    a = np.concatenate(([0.0], np.cumsum(g)))
    return np.array([sum(f(a[j]-a[i]) for j in range(N) if j != i) for i in range(1, N)])
ROOTS = {}
for N, cl in SEEDS.items():
    for k, deg in cl.items():
        r = root(Fg, np.radians(deg[:-1]), args=(N,), method="hybr", tol=1e-14)
        assert np.max(np.abs(Fg(r.x, N))) < 1e-10, (N, k)
        g = np.concatenate((r.x, [2*PI - r.x.sum()])); ROOTS[N, k] = g
def reps(g):
    N = len(g); res = []
    for seq in (g, g[::-1]):
        for s in range(N): res.append(np.roll(seq, -s)[:-1])
    return res
# ---------- ledgers ----------
def load(p):
    recs = [json.loads(l) for l in open(p)]
    nodes = {r["id"]: r for r in recs}; kids = {}
    for r in recs: kids.setdefault(r["parent"], []).append(r["id"])
    return nodes, kids
def halves(lo, hi):
    w = [b-a for a, b in zip(lo, hi)]; k = int(np.argmax(w)); m = (lo[k]+hi[k])/2
    l1, h1, l2, h2 = list(lo), list(hi), list(lo), list(hi); h1[k] = m; l2[k] = m
    return (l1, h1), (l2, h2)
def inside(lo, hi, LO, HI, tol=1e-12): return all(LO[i]-tol <= lo[i] and hi[i] <= HI[i]+tol for i in range(len(lo)))
def all_halves(lo, hi):
    res = []
    for k in range(len(lo)):
        m = (lo[k]+hi[k])/2; l1, h1, l2, h2 = list(lo), list(hi), list(lo), list(hi); h1[k] = m; l2[k] = m
        res.append(((l1, h1), (l2, h2)))
    return res
def tree_check(name, nodes, kids):
    global bad
    roots = kids.get(-1, []); okk = True; shrunk = 0; inflated = 0; badn = []
    for nid, r in nodes.items():
        if r["status"] != "bisected": continue
        ch = kids.get(nid, [])
        if len(ch) != 2: okk = False; badn.append(nid); continue
        a, b = (nodes[c] for c in ch); fit = False
        for H1, H2 in all_halves(r["lo"], r["hi"]):
            for P, Q in ((H1, H2), (H2, H1)):
                ia = inside(a["lo"], a["hi"], *P) or a["status"] == "certified"
                ib = inside(b["lo"], b["hi"], *Q) or b["status"] == "certified"
                if ia and ib and (inside(a["lo"], a["hi"], *P) or inside(b["lo"], b["hi"], *Q)):
                    fit = True
                    for c, H in ((a, P), (b, Q)):
                        if not inside(c["lo"], c["hi"], *H): inflated += 1
                        elif any(abs(x-y) > 1e-15 for x, y in zip(c["lo"]+c["hi"], H[0]+H[1])): shrunk += 1
                    break
            if fit: break
        if not fit: okk = False; badn.append(nid)
    say(f"[1] {name}: nodes {len(nodes)}, statuses {dict(Counter(r['status'] for r in nodes.values()))}, one root {len(roots) == 1}, "
        f"children are midpoint halves of the parent {okk}, shrunk children {shrunk}, inflated certified children {inflated}"
        + (f", bad parents e.g. {badn[:5]}" if badn else ""))
    bad += (not okk) + (len(roots) != 1)
def locate(nodes, kids, x):
    """walk down; return list of (status or 'REMOVED') for every leaf / removed region reached."""
    res = []
    def walk(nid):
        r = nodes[nid]
        if not inside(x, x, r["lo"], r["hi"], 1e-12): return False
        if r["status"] != "bisected": res.append(r["status"]); return True
        got = [walk(c) for c in kids.get(nid, [])]
        if not any(got): res.append("REMOVED")
        return True
    for r0 in kids.get(-1, []):
        if not walk(r0): res.append("OUTSIDE_ROOT")
    return res
# ---------- own exclusion check (gap variables) ----------
def pair_ranges(N, lo, hi):
    dl = 2*PI/(3*N); glo = list(lo)+[max(dl, 2*PI-sum(hi))]; ghi = list(hi)+[min(2*PI-(N-1)*dl, 2*PI-sum(lo))]
    if glo[-1] > ghi[-1]: return None
    R = {}
    for i in range(N):
        for j in range(N):
            if i == j: continue
            arc = list(range(i, j)) if j > i else list(range(i, N))+list(range(0, j)); k = len(arc)
            a = sum(glo[t] for t in arc); b = sum(ghi[t] for t in arc)
            a = max(a, 2*PI - sum(ghi[t] for t in range(N) if t not in arc), k*dl)
            b = min(b, 2*PI - sum(glo[t] for t in range(N) if t not in arc), 2*PI-(N-k)*dl)
            if a > b: return None
            R[i, j] = (a, b)
    return R
def natural_excl(N, lo, hi):
    R = pair_ranges(N, lo, hi)
    if R is None: return True
    for i in range(N):
        a = b = 0.0
        for j in range(N):
            if j != i: u, v = frange(*R[i, j]); a += u; b += v
        if a > 0 or b < 0: return True
    return False
def krawczyk_excl(N, lo, hi, iters=4):
    dl = 2*PI/(3*N); m = N-1; lo = np.array(lo, float); hi = np.array(hi, float)
    for _ in range(iters):
        R = pair_ranges(N, lo, hi)
        if R is None: return True
        x = (lo+hi)/2
        if np.any(x < dl) or x.sum() > 2*PI-dl: return False
        a = np.concatenate(([0.0], np.cumsum(x))); Fx = np.zeros(m); Jx = np.zeros((m, m)); Jl = np.zeros((m, m)); Jh = np.zeros((m, m))
        for i in range(1, N):
            for j in range(N):
                if j == i: continue
                Fx[i-1] += f(a[j]-a[i]); p = fp((a[j]-a[i]) % (2*PI)); pl, ph = fprange(*R[i, j])
                for t in range(m):
                    c = (1 if j > t else 0) - (1 if i > t else 0)
                    if c: Jx[i-1, t] += c*p
                    if c > 0: Jl[i-1, t] += pl; Jh[i-1, t] += ph
                    elif c < 0: Jl[i-1, t] -= ph; Jh[i-1, t] -= pl
        try: Y = np.linalg.inv(Jx)
        except np.linalg.LinAlgError: return False
        K = x - Y @ Fx; Kl = K - 1e-9*(1+np.abs(K)); Kh = K + 1e-9*(1+np.abs(K))
        for i in range(m):
            for t in range(m):
                pr_lo = sum(min(Y[i, k]*Jl[k, t], Y[i, k]*Jh[k, t]) for k in range(m)); pr_hi = sum(max(Y[i, k]*Jl[k, t], Y[i, k]*Jh[k, t]) for k in range(m))
                ml, mh = (1-pr_hi, 1-pr_lo) if i == t else (-pr_hi, -pr_lo)
                w0, w1 = lo[t]-x[t], hi[t]-x[t]; pr = [ml*w0, ml*w1, mh*w0, mh*w1]; Kl[i] += min(pr); Kh[i] += max(pr)
        nl = np.maximum(Kl, lo); nh = np.minimum(Kh, hi)
        if np.any(nl > nh): return True
        lo, hi = nl, nh
    return False
def split_excl(N, lo, hi, levels=12, cap=4096):
    todo = [(list(lo), list(hi), 0)]; used = 0
    while todo:
        a, b, d = todo.pop(); used += 1
        if used > cap: return False
        if natural_excl(N, a, b) or krawczyk_excl(N, a, b): continue
        if d >= levels: return False
        (l1, h1), (l2, h2) = halves(a, b); todo += [(l1, h1, d+1), (l2, h2, d+1)]
    return True
for N in (4, 6):
    for side, path in (("solver v5", D/"runs"/"v5"/f"n{N}_solver"/"ledger.jsonl"), ("reader v3", D/"runs"/"v3"/f"n{N}_reader"/"ledger.jsonl")):
        nodes, kids = load(path); tree_check(f"N={N} {side}", nodes, kids)
        for (NN, k), g in ROOTS.items():
            if NN != N: continue
            tags = Counter()
            for q in reps(g):
                x = list(q) if side.startswith("solver") else list(np.cumsum(q))
                for t in locate(nodes, kids, x): tags[t] += 1
            say(f"[3] N={N} {side} root {k}: leaves met {dict(tags)}")
            bad += any(t != "certified" for t in tags) + (not tags)
        if side.startswith("solver"):
            nat = kr = sp = 0; left = []
            for nid, r in nodes.items():
                if r["status"] != "excluded": continue
                if natural_excl(N, r["lo"], r["hi"]): nat += 1
                elif krawczyk_excl(N, r["lo"], r["hi"]): kr += 1
                elif split_excl(N, r["lo"], r["hi"]): sp += 1
                else: left.append(nid)
            say(f"[2] N={N} solver v5 excluded leaves: natural {nat}, Krawczyk {kr}, own bisection {sp}, not confirmed {len(left)}" + (f" e.g. {left[:5]}" if left else ""))
            bad += len([x for x in left if not (N == 4 and x == 1862)])  # 1862: confirmed by muse_v5_leaf1862_check.py
say(f"\nproblems: {bad}")
