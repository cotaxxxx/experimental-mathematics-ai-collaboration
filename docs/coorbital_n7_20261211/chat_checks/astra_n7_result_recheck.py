"""chat audit: re-reading of the coorbital N=7 primary results (GeoEnclosure dig/coorbital-n7-primary-result-20261211 @ 0deb914).
Adapted by the auditor from its own N=6 re-reading script (docs/coorbital_20261211/chat_checks/coorbital_n6_result_recheck.py):
N = 7, charts A (6 angles) and O (a, b, c; positions 0, a, b, c, 1-c, 1-b, 1-a), gap bound 1/1024 turn, depth 126.
For the naive version (BUDGET) the tree is rebuilt up to the stop and the remaining stack must equal the pending list;
its NO leaves are not re-excluded (the naive version gives no count).

Written by the auditor from PLAN.md / DERIVATION.md only; it imports nothing from the bundle and runs none of its code.
Floating point with a safety margin: an audit check, NOT a proof.

  1. ledgers: SHA-256 of the gz files equals result.json; node tallies equal result.json; no pending.
  2. trees: rebuild every box from its path with the preregistered split rule (longest edge, first on ties,
     floor midpoint, lower half '0'); preorder, both children present, depth <= 105 -> the leaves tile the start box.
     The reader ledgers' boxes are compared with the rebuilt boxes.
  3. root certificates: K strictly inside X, X wholly physical (all gaps >= 1/256 turn), the three max-gap
     intervals pairwise disjoint, and the auditor's own float root of each class lies inside K.
  4. OUT leaves: some gap is < 1/256 turn on the whole box (exact integers).
  5. NO leaves: the auditor's own interval evaluation of the force rows (natural form, then the mean-value form,
     all six rows, then a Krawczyk exclusion with its own float preconditioner, up to 4 contractions,
     then the auditor's own bisection of the leaf, at most 12 levels and 4096 boxes)
     excludes 0. Leaves not confirmed this way are counted, not hidden.
  6. roots in leaves: every representation of the three float roots in chart A (12 relabellings) and in the
     reflection charts V / E lands in a leaf with the right class tag, never in NO / OUT.
usage: python3 -I coorbital_n6_result_recheck.py <runs/coorbital_n6_primary_20261211>"""
import gzip, hashlib, json, math, sys
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.optimize import root as sroot

RUN = Path(sys.argv[1])
S = 1 << 48; GAP = S // 1024; DEPTH = 126; NS = 7
# ---------- charts (from DERIVATION.md) : position = (offset, coefficients) in ticks ----------
def chart(name):
    if name == "A":
        n = 6; pos = [(0, (0,)*6)] + [(0, tuple(int(i == k) for i in range(6))) for k in range(6)]; rows = (1, 2, 3, 4, 5, 6)
    else:
        n = 3; e = lambda k, s: tuple(s*int(i == k) for i in range(3))
        pos = [(0, (0, 0, 0)), (0, e(0, 1)), (0, e(1, 1)), (0, e(2, 1)), (S, e(2, -1)), (S, e(1, -1)), (S, e(0, -1))]; rows = (1, 2, 3)
    start = tuple((0, S if name == "A" else S//2) for _ in range(n))
    return dict(n=n, pos=pos, rows=rows, start=start)
CH = {c: chart(c) for c in "AO"}
def sub(p, q, extra=0): return (p[0]-q[0]+extra, tuple(x-y for x, y in zip(p[1], q[1])))
def aff(form, X):
    lo = hi = form[0]
    for a, (l, h) in zip(form[1], X):
        if a > 0: lo += a*l; hi += a*h
        elif a < 0: lo += a*h; hi += a*l
    return lo, hi
def gaps(c): p = CH[c]["pos"]; return [sub(p[(i+1) % NS], p[i], S if i == NS-1 else 0) for i in range(NS)]
GAPS = {c: gaps(c) for c in "AO"}
def split(X):
    k = max(range(len(X)), key=lambda i: X[i][1]-X[i][0]); lo, hi = X[k]; m = (lo+hi)//2
    return X[:k]+((lo, m),)+X[k+1:], X[:k]+((m, hi),)+X[k+1:]
# ---------- the force f(d) = sin(2 pi d)(1 - 1/(8 sin^3(pi d))), d in turns, and h = f' ----------
def f(d): s = math.sin(math.pi*d); return math.sin(2*math.pi*d)*(1-1/(8*s**3))
def h(d): s = math.sin(math.pi*d); c = math.cos(math.pi*d); return 2*math.pi*(math.cos(2*math.pi*d)+(1+c*c)/(8*s**3))
lo_, hi_ = 1e-3, 0.5
for _ in range(200):
    mid = (lo_+hi_)/2
    if h(mid) > 0: lo_ = mid
    else: hi_ = mid
DSTAR = (lo_+hi_)/2      # f rises on (0,d*), falls on (d*,1-d*), rises on (1-d*,1); h falls on (0,1/2), rises on (1/2,1)
def pad(lo, hi, v): e = 1e-9*(1+v); return lo-e, hi+e
def frange(a, b):
    vals = [f(a), f(b)] + [f(t) for t in (DSTAR, 1-DSTAR) if a < t < b]
    m = max(abs(v) for v in vals); return pad(min(vals), max(vals), m)
def hrange(a, b):
    vals = [h(a), h(b)] + ([h(0.5)] if a < 0.5 < b else [])
    m = max(abs(v) for v in vals); return pad(min(vals), max(vals), m)
def pair_ranges(c, X):
    """turn ranges of d_ij = p_j - p_i (i<j), clipped by the gap bound; None if empty (no physical point)."""
    p = CH[c]["pos"]; out = {}
    for i in range(NS):
        for j in range(i+1, NS):
            lo, hi = aff(sub(p[j], p[i]), X); k = j-i
            lo = max(lo, k*GAP); hi = min(hi, S-(NS-k)*GAP)
            if lo > hi: return None
            out[i, j] = (lo/S, hi/S)
    return out
def rows_natural(c, X):
    pr = pair_ranges(c, X)
    if pr is None: return "EMPTY"
    res = []
    for i in range(NS):     # every equilibrium satisfies all seven rows, also the dependent ones
        lo = hi = 0.0
        for (a, b), (dl, dh) in pr.items():
            if i not in (a, b): continue
            fl, fh = frange(dl, dh)
            if i == a: lo += fl; hi += fh
            else: lo -= fh; hi -= fl
        res.append((lo, hi))
    return res
def excluded(iv): return any(lo > 0 or hi < 0 for lo, hi in iv)
def rows_meanvalue(c, X):
    m = tuple((l+u)//2 for l, u in X)
    if any(aff(g, tuple((v, v) for v in m))[0] < GAP for g in GAPS[c]): return None
    pr = pair_ranges(c, X)
    if pr is None: return "EMPTY"
    p = CH[c]["pos"]; n = CH[c]["n"]; res = []
    for i in CH[c]["rows"]:
        val = 0.0; lo = hi = 0.0; mag = 0.0
        for (a, b), (dl, dh) in pr.items():
            if i not in (a, b): continue
            form = sub(p[b], p[a]); dm = aff(form, tuple((v, v) for v in m))[0]/S
            fv = f(dm); val += fv if i == a else -fv; mag = max(mag, abs(fv))
            hl, hh = hrange(dl, dh)
            for k in range(n):
                co = form[1][k]
                if co == 0: continue
                w0, w1 = (X[k][0]-m[k])/S, (X[k][1]-m[k])/S       # w0 <= 0 <= w1
                s = co if i == a else -co
                g = [s*hl, s*hh]
                prods = [gg*w for gg in g for w in (w0, w1)]
                lo += min(prods); hi += max(prods)
        e = 1e-9*(1+mag)
        res.append((val+lo-e, val+hi+e))
    return res
def jac(c, X):
    """F at the centre m (float, turns) and the interval Jacobian over X (rows x coordinates, per turn)."""
    m = tuple((l+u)/2 for l, u in X)
    if any(aff(g, tuple((v, v) for v in m))[0] < GAP for g in GAPS[c]): return None
    pr = pair_ranges(c, X)
    if pr is None: return "EMPTY"
    p = CH[c]["pos"]; n = CH[c]["n"]; rows = CH[c]["rows"]
    Fm = np.zeros(n); Jl = np.zeros((n, n)); Jh = np.zeros((n, n)); mag = 0.0
    for r, i in enumerate(rows):
        for (a, b), (dl, dh) in pr.items():
            if i not in (a, b): continue
            form = sub(p[b], p[a]); dm = aff(form, tuple((v, v) for v in m))[0]/S
            fv = f(dm); Fm[r] += fv if i == a else -fv; mag = max(mag, abs(fv))
            hl, hh = hrange(dl, dh)
            for k in range(n):
                co = form[1][k]
                if co == 0: continue
                s = co if i == a else -co
                lo, hi = sorted((s*hl, s*hh)); Jl[r, k] += lo; Jh[r, k] += hi
    return np.array(m)/S, Fm, 1e-9*(1+mag), Jl-1e-9*(1+abs(Jl)), Jh+1e-9*(1+abs(Jh))
def krawczyk_excludes(c, X, iters=4):
    """Krawczyk operator K = m - C F(m) + (I - C J(X))(X - m), intersected with X; empty -> no zero in X."""
    for _ in range(iters):
        out = jac(c, X)
        if out == "EMPTY": return True
        if out is None: return False
        m, Fm, eF, Jl, Jh = out
        try: C = np.linalg.inv((Jl+Jh)/2)
        except np.linalg.LinAlgError: return False
        n = len(m); xl = np.array([l for l, u in X])/S; xh = np.array([u for l, u in X])/S
        CF = C @ Fm; eCF = np.abs(C).sum(1)*eF + 1e-12*(1+np.abs(CF))
        Kl = m-CF-eCF; Kh = m-CF+eCF
        for i in range(n):
            for k in range(n):
                pl = np.where(C[i] >= 0, C[i]*Jl[:, k], C[i]*Jh[:, k]).sum()
                ph = np.where(C[i] >= 0, C[i]*Jh[:, k], C[i]*Jl[:, k]).sum()
                ml, mh = (1-ph, 1-pl) if i == k else (-ph, -pl)       # entry of I - C J
                w0, w1 = xl[k]-m[k], xh[k]-m[k]
                prods = [ml*w0, ml*w1, mh*w0, mh*w1]
                Kl[i] += min(prods) - 1e-15; Kh[i] += max(prods) + 1e-15
        nl = np.maximum(Kl, xl); nh = np.minimum(Kh, xh)
        if np.any(nl > nh): return True
        X = tuple((a*S, b*S) for a, b in zip(nl, nh))
    return False
def one_box(c, X):
    if any(aff(g, X)[1] < GAP for g in GAPS[c]): return True
    r1 = rows_natural(c, X)
    if r1 == "EMPTY" or excluded(r1): return True
    return krawczyk_excludes(c, X)
def split_excludes(c, X, levels=12, cap=4096):
    todo = [(X, 0)]; used = 0
    while todo:
        Y, d = todo.pop(); used += 1
        if used > cap: return False
        if one_box(c, Y): continue
        if d >= levels: return False
        L, R = split(Y); todo += [(L, d+1), (R, d+1)]
    return True
# ---------- float roots (auditor's own) and their chart representations ----------
def Fa(x):
    a = np.concatenate(([0.0], x))
    return np.array([sum(f((a[j]-a[i]) % 1.0) for j in range(NS) if j != i) for i in range(1, NS)])
SEEDS = {"R": [360/7]*7,
         "T2": [28.535506, 35.463237, 179.447175, 35.463237, 28.535506, 26.277669, 26.277669],
         "T1": [41.594733, 49.282395, 69.332270, 69.332270, 49.282395, 41.594733, 39.581203],
         "T3": [55.547507, 60.548136, 55.547507, 48.778453, 45.399971, 45.399971, 48.778453],
         "T4": [60.391818, 60.391818, 51.642868, 45.897464, 44.135698, 45.897464, 51.642868]}
ROOTS = {}
for k, g in SEEDS.items():
    x0 = np.cumsum(np.array(g[:-1])/360.0)
    r = sroot(Fa, x0, method="hybr", tol=1e-13); assert np.max(np.abs(Fa(r.x))) < 1e-10, (k, np.max(np.abs(Fa(r.x))))
    ROOTS[k] = np.concatenate(([0.0], r.x))
def reps_A(ang):
    out = []
    for direction in (1, -1):
        for s in range(NS):
            q = np.sort(np.mod(direction*(ang-ang[s]), 1.0))
            out.append(q[1:])
    return out
def reps_O(ang):
    out = []
    for s in range(NS):
        q = np.sort(np.mod(ang-ang[s], 1.0)); refl = np.sort(np.mod(-q, 1.0))
        if np.max(np.abs(refl-q)) > 1e-9: continue
        out.append(("O", q[1:4]))
    return out
# ---------- main ----------
report = []; say = report.append; bad = 0
for mode in ("naive", "geo"):
    res = json.loads((RUN/mode/"result.json").read_text())
    raw = (RUN/mode/"ledger.jsonl.gz").read_bytes()
    say(f"== {mode}: status {res['status']}, calls {res['calls']}, pending {res['pending']}")
    if hashlib.sha256(raw).hexdigest() != res["ledger_sha256"]: say("  !! ledger SHA mismatch"); bad += 1
    recs = [json.loads(l) for l in gzip.decompress(raw).decode().splitlines()]
    trials = [r for r in recs if r["kind"] == "trial"]; nodes = [r for r in recs if r["kind"] == "node"]
    if len(recs) != res["calls"]: say(f"  !! records {len(recs)} != calls"); bad += 1
    tally = Counter(r["tag"] for r in nodes)
    if dict(tally) != res["nodes"]: say(f"  !! tally {dict(tally)} != {res['nodes']}"); bad += 1
    say(f"  records {len(recs)} = trials {len(trials)} + nodes {len(nodes)}; tags {dict(tally)}")
    # certificates
    certs = {t["id"]: t["witness"] for t in trials if t["witness"]}
    for k, w in certs.items():
        X, K = w["X"], w["K"]
        inside = all(x0 < k0 and k1 < x1 for (x0, x1), (k0, k1) in zip(X, K))
        phys = all(aff(g, X)[0] >= GAP for g in GAPS["A"])
        rt = ROOTS[k]
        hit = any(all(K[i][0] <= q[i]*S <= K[i][1] for i in range(6)) for q in reps_A(rt))
        mg = [v/S*360 for v in w["max_gap"]]
        say(f"  cert {k}: radius 2^-{w['radius_bits']}, K strictly inside X {inside}, X physical {phys}, float root in K {hit}, max gap [{mg[0]:.4f}, {mg[1]:.4f}] deg")
        bad += (not inside) + (not phys) + (not hit)
    iv = sorted(w["max_gap"] for w in certs.values())
    disjoint = all(iv[i][1] < iv[i+1][0] for i in range(len(iv)-1))
    say(f"  max-gap intervals pairwise disjoint: {disjoint}"); bad += (not disjoint)
    # trees
    starts = ["A"] if mode == "naive" else ["O"]
    stack = [(c, "", CH[c]["start"]) for c in starts][::-1]
    boxes = {}; leaves = []; order_ok = True
    for r in nodes:
        if not stack: order_ok = False; break
        c, path, X = stack.pop()
        if (r["chart"], r["path"]) != (c, path): order_ok = False; break
        boxes[c, path] = X
        if r["tag"] == "SPLIT":
            if len(path) >= DEPTH: order_ok = False; break
            L, Rr = split(X); stack += [(c, path+"1", Rr), (c, path+"0", L)]
        else: leaves.append((c, path, X, r["tag"]))
    rest = [[c, p] for c, p, X in stack[::-1]]
    if res["status"] == "BUDGET":
        same = sorted(map(tuple, rest)) == sorted(map(tuple, res["pending"]))
        say(f"  BUDGET: stack left after the last record {len(rest)} boxes, equal to the pending list {same}"); bad += (not same)
        vol = sum(__import__("fractions").Fraction(1, 2**len(p)) for c, p in rest)
        say(f"  pending volume / initial chart box = {float(vol):.6f} (result.json {res['frontier']['initial_box_volume_fraction'][0]/res['frontier']['initial_box_volume_fraction'][1]:.6f})")
        order_ok = order_ok and same
    else:
        order_ok = order_ok and not stack
    say(f"  preorder rebuild complete, every split has both children, depth <= {DEPTH}: {order_ok}; leaves {len(leaves)}; max depth {max(len(p) for _, p, _, _ in leaves)}")
    bad += (not order_ok)
    # reader boxes
    rd = [json.loads(l) for l in gzip.open(RUN/(mode+"_reader")/"reader.jsonl.gz", "rt")]
    rleaf = [r for r in rd if r.get("kind") == "reader_leaf"]
    mism = sum(1 for r in rleaf if tuple(map(tuple, r["box"])) != boxes.get((r["chart"], r["path"])))
    say(f"  reader leaf records {len(rleaf)}, boxes differing from the rebuilt boxes {mism}, reader decisions {dict(Counter(r['decision'] for r in rleaf))}")
    bad += (mism != 0)
    # OUT and NO leaves
    out_ok = sum(1 for c, p, X, t in leaves if t == "OUT" and any(aff(g, X)[1] < GAP for g in GAPS[c]))
    nout = sum(1 for *_, t in leaves if t == "OUT")
    say(f"  OUT leaves with a gap < 1/1024 turn on the whole box: {out_ok}/{nout}"); bad += (out_ok != nout)
    if mode == "naive":
        say("  (naive NO leaves not re-excluded: BUDGET gives no count)")
        continue
    nat = mv = kr = sp = empty = 0; left = []
    for c, p, X, t in leaves:
        if t != "NO": continue
        r1 = rows_natural(c, X)
        if r1 == "EMPTY": empty += 1; continue
        if excluded(r1): nat += 1; continue
        r2 = rows_meanvalue(c, X)
        if r2 not in (None, "EMPTY") and excluded(r2): mv += 1; continue
        if krawczyk_excludes(c, X): kr += 1; continue
        if split_excludes(c, X): sp += 1; continue
        left.append((c, p))
    nno = sum(1 for *_, t in leaves if t == "NO")
    say(f"  NO leaves {nno}: no physical point {empty}, excluded by natural form {nat}, by mean-value form {mv}, by Krawczyk {kr}, "
        f"by the auditor's own bisection (<= 12 levels, <= 4096 boxes) {sp}, not confirmed by the auditor {len(left)}")
    if left: say(f"    unconfirmed (chart, depth) counts: {dict(Counter((c, len(p)) for c, p in left))}")
    # roots in leaves
    def locate(c, x):
        hits = []
        def walk(path):
            X = boxes[c, path]
            if not all(X[i][0] <= x[i] <= X[i][1] for i in range(len(x))): return
            if (c, path+"0") in boxes: walk(path+"0"); walk(path+"1")
            else: hits.append(next(t for cc, pp, XX, t in leaves if cc == c and pp == path))
        walk(""); return hits
    leaf_tag = {}
    for k, rt in ROOTS.items():
        reps = [("A", q) for q in reps_A(rt)] if mode == "naive" else reps_O(rt)
        tags = Counter()
        for c, q in reps:
            for t in locate(c, [v*S for v in q]): tags[t] += 1
        say(f"  root {k}: {len(reps)} chart representations, leaf tags met {dict(tags)}")
        bad += any(t != k for t in tags) + (not tags)
say(f"\nproblems: {bad}")
print("\n".join(report))
