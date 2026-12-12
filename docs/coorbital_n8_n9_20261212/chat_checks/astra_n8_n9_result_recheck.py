r"""chat audit: re-reading of the coorbital N=8 / N=9 primary results (candidate-free)
GeoEnclosure dig/coorbital-n8-primary-result-20261212 @ 1291afe, dig/coorbital-n9-primary-result-20261212 @ 8e0741a.
Adapted by the auditor from its own N=7 re-reading script (docs/coorbital_n7_20261211/chat_checks/astra_n7_result_recheck.py).

Written from PLAN.md / DERIVATION.md / PLAN_INPUTS.json only; imports nothing from the bundle and runs none of its code.
Floating point with a safety margin: an audit check, NOT a proof.

Charts (DERIVATION.md):  A = (0, x1..x_{N-1}), start [0,1]^(N-1), rows 1..N-1  (naive)
  N=8  V = (0,a,b,c,1/2,1-c,1-b,1-a) rows 1..3 ; E = (a,b,c,d,1-d,1-c,1-b,1-a) rows 0..3 ; start [0,1/2]^k
  N=9  O = (0,a,b,c,d,1-d,1-c,1-b,1-a) rows 1..4 ; start [0,1/2]^4
Grid: S = multiplier * 2^48 ticks per turn; gap bound delta = 1/4096 turn (N=8), 1/27 turn (N=9).
Split rule: longest edge, first on ties, floor midpoint, lower half first, preorder.

Checks
  1. ledger SHA-256 / bytes / lines equal result.json; tag tally equals result.json.
  2. tree: preorder rebuild from the start boxes; every SPLIT has both children; for BUDGET the remaining
     stack equals the pending list; for COVERED nothing is left.
  3. new-representative certificates: K strictly inside X, X wholly physical, the auditor's own float Krawczyk
     on X (A chart) gives K' strictly inside X, the auditor's own float root of exactly one class lies in K,
     the chart certificate's K mapped to A (subtract the first point) lies inside the A box X,
     max-gap intervals of different representatives pairwise disjoint.
  4. OUT leaves: some gap < delta on the whole box, or some ordered difference range is empty.
  5. NO leaves (geo only): natural form / mean-value form / Krawczyk exclusion / own bisection (<=12 levels).
  6. tagged leaves C* (geo only): the auditor shows every zero in the leaf is the class of the tag:
     pieces are excluded, or contracted by own Krawczyk to a box with a unique zero (K strictly inside)
     that contains the auditor's root of that class in some chart representation (<=12 bisection levels).
  7. roots in leaves: every chart representation of the auditor's float roots lands only in leaves carrying
     the tag of its class (geo); for naive, reported only.
usage: python3 -I astra_n8_n9_result_recheck.py <N> <results dir> <own roots json>"""
import gzip, hashlib, json, math, sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import root as sroot

NS = int(sys.argv[1]); RES = Path(sys.argv[2]); ROOTJ = Path(sys.argv[3])
MULT = {8: 1, 9: 27}[NS]; S = MULT << 48
GAP = {8: S // 4096, 9: S // 27}[NS]
assert (NS == 8 and GAP * 4096 == S) or (NS == 9 and GAP * 27 == S)
H = S // 2

def e(k, n, s=1): return tuple(s * int(i == k) for i in range(n))
def chart(name):
    if name == "A":
        n = NS - 1
        pos = [(0, (0,) * n)] + [(0, e(k, n)) for k in range(n)]
        return dict(n=n, pos=pos, rows=tuple(range(1, NS)), start=tuple((0, S) for _ in range(n)))
    if name == "V":     # N = 8
        n = 3; pos = [(0, (0,) * 3)] + [(0, e(k, 3)) for k in range(3)] + [(H, (0,) * 3)] + [(S, e(k, 3, -1)) for k in (2, 1, 0)]
        rows = (1, 2, 3)
    elif name == "E":   # N = 8
        n = 4; pos = [(0, e(k, 4)) for k in range(4)] + [(S, e(k, 4, -1)) for k in (3, 2, 1, 0)]
        rows = (0, 1, 2, 3)
    elif name == "O":   # N = 9
        n = 4; pos = [(0, (0,) * 4)] + [(0, e(k, 4)) for k in range(4)] + [(S, e(k, 4, -1)) for k in (3, 2, 1, 0)]
        rows = (1, 2, 3, 4)
    return dict(n=n, pos=pos, rows=rows, start=tuple((0, H) for _ in range(n)))
CHARTS = ["A"] + (["V", "E"] if NS == 8 else ["O"])
CH = {c: chart(c) for c in CHARTS}
for c in CHARTS: assert len(CH[c]["pos"]) == NS
def sub(p, q, extra=0): return (p[0] - q[0] + extra, tuple(x - y for x, y in zip(p[1], q[1])))
def aff(form, X):
    lo = hi = form[0]
    for a, (l, h) in zip(form[1], X):
        if a > 0: lo += a * l; hi += a * h
        elif a < 0: lo += a * h; hi += a * l
    return lo, hi
def gaps(c): p = CH[c]["pos"]; return [sub(p[(i + 1) % NS], p[i], S if i == NS - 1 else 0) for i in range(NS)]
GAPS = {c: gaps(c) for c in CHARTS}
def split(X):
    k = max(range(len(X)), key=lambda i: X[i][1] - X[i][0]); lo, hi = X[k]; m = (lo + hi) // 2
    return X[:k] + ((lo, m),) + X[k + 1:], X[:k] + ((m, hi),) + X[k + 1:]

# ---------- force in turns ----------
def f(d): s = math.sin(math.pi * d); return math.sin(2 * math.pi * d) * (1 - 1 / (8 * s ** 3))
def h(d): s = math.sin(math.pi * d); c = math.cos(math.pi * d); return 2 * math.pi * (math.cos(2 * math.pi * d) + (1 + c * c) / (8 * s ** 3))
lo_, hi_ = 1e-3, 0.5
for _ in range(200):
    mid = (lo_ + hi_) / 2
    if h(mid) > 0: lo_ = mid
    else: hi_ = mid
DSTAR = (lo_ + hi_) / 2
def pad(lo, hi, v): ee = 1e-9 * (1 + v); return lo - ee, hi + ee
def frange(a, b):
    vals = [f(a), f(b)] + [f(t) for t in (DSTAR, 1 - DSTAR) if a < t < b]
    m = max(abs(v) for v in vals); return pad(min(vals), max(vals), m)
def hrange(a, b):
    vals = [h(a), h(b)] + ([h(0.5)] if a < 0.5 < b else [])
    m = max(abs(v) for v in vals); return pad(min(vals), max(vals), m)
def pair_ranges(c, X):
    p = CH[c]["pos"]; out = {}
    for i in range(NS):
        for j in range(i + 1, NS):
            lo, hi = aff(sub(p[j], p[i]), X); k = j - i
            lo = max(lo, k * GAP); hi = min(hi, S - (NS - k) * GAP)
            if lo > hi: return None
            out[i, j] = (lo / S, hi / S)
    return out
def rows_natural(c, X):
    pr = pair_ranges(c, X)
    if pr is None: return "EMPTY"
    res = []
    for i in range(NS):
        lo = hi = 0.0
        for (a, b), (dl, dh) in pr.items():
            if i not in (a, b): continue
            fl, fh = frange(dl, dh)
            if i == a: lo += fl; hi += fh
            else: lo -= fh; hi -= fl
        res.append((lo, hi))
    return res
def excluded(iv): return any(lo > 0 or hi < 0 for lo, hi in iv)
def feasible_point(c, m): return all(aff(g, tuple((v, v) for v in m))[0] >= GAP for g in GAPS[c])
def jac(c, X):
    m = tuple((l + u) / 2 for l, u in X)
    if not feasible_point(c, m): return None
    pr = pair_ranges(c, X)
    if pr is None: return "EMPTY"
    p = CH[c]["pos"]; n = CH[c]["n"]; rows = CH[c]["rows"]
    Fm = np.zeros(n); Jl = np.zeros((n, n)); Jh = np.zeros((n, n)); mag = 0.0
    for r, i in enumerate(rows):
        for (a, b), (dl, dh) in pr.items():
            if i not in (a, b): continue
            form = sub(p[b], p[a]); dm = aff(form, tuple((v, v) for v in m))[0] / S
            fv = f(dm); Fm[r] += fv if i == a else -fv; mag = max(mag, abs(fv))
            hl, hh = hrange(dl, dh)
            for k in range(n):
                co = form[1][k]
                if co == 0: continue
                s = co if i == a else -co
                lo, hi = sorted((s * hl, s * hh)); Jl[r, k] += lo; Jh[r, k] += hi
    return np.array(m) / S, Fm, 1e-9 * (1 + mag), Jl - 1e-9 * (1 + abs(Jl)), Jh + 1e-9 * (1 + abs(Jh))
def kstep(c, X):
    """one Krawczyk step. returns ('EMPTY',), ('NA',) or ('BOX', newX, strictly_inside)"""
    out = jac(c, X)
    if out == "EMPTY": return ("EMPTY",)
    if out is None: return ("NA",)
    m, Fm, eF, Jl, Jh = out
    try: C = np.linalg.inv((Jl + Jh) / 2)
    except np.linalg.LinAlgError: return ("NA",)
    if not np.all(np.isfinite(C)): return ("NA",)
    n = len(m); xl = np.array([l for l, u in X]) / S; xh = np.array([u for l, u in X]) / S
    CF = C @ Fm; eCF = np.abs(C).sum(1) * eF + 1e-12 * (1 + np.abs(CF))
    Kl = m - CF - eCF; Kh = m - CF + eCF
    for i in range(n):
        for k in range(n):
            pl = np.where(C[i] >= 0, C[i] * Jl[:, k], C[i] * Jh[:, k]).sum()
            ph = np.where(C[i] >= 0, C[i] * Jh[:, k], C[i] * Jl[:, k]).sum()
            ml, mh = (1 - ph, 1 - pl) if i == k else (-ph, -pl)
            w0, w1 = xl[k] - m[k], xh[k] - m[k]
            prods = [ml * w0, ml * w1, mh * w0, mh * w1]
            Kl[i] += min(prods) - 1e-15; Kh[i] += max(prods) + 1e-15
    strict = bool(np.all(Kl > xl) and np.all(Kh < xh))
    nl = np.maximum(Kl, xl); nh = np.minimum(Kh, xh)
    if np.any(nl > nh): return ("EMPTY",)
    return ("BOX", tuple((math.floor(a * S), math.ceil(b * S)) for a, b in zip(nl, nh)), strict, (Kl, Kh))
def krawczyk_excludes(c, X, iters=4):
    for _ in range(iters):
        r = kstep(c, X)
        if r[0] == "EMPTY": return True
        if r[0] == "NA": return False
        X = r[1]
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
        L, R = split(Y); todo += [(L, d + 1), (R, d + 1)]
    return True

# ---------- auditor's own float roots ----------
def Fa(x):
    a = np.concatenate(([0.0], x))
    return np.array([sum(f((a[j] - a[i]) % 1.0) for j in range(NS) if j != i) for i in range(1, NS)])
own = json.loads(ROOTJ.read_text())[str(NS)]
ROOTS = []
for cl in own:
    g = np.array(cl["gaps_rad"]) / (2 * math.pi)
    x0 = np.cumsum(g[:-1])
    r = sroot(Fa, x0, method="hybr", tol=1e-14); assert np.max(np.abs(Fa(r.x))) < 1e-11
    ROOTS.append(np.concatenate(([0.0], r.x)))
def maxgap_deg(ang): q = np.sort(np.mod(ang, 1.0)); return max(np.diff(np.concatenate((q, [q[0] + 1])))) * 360
ROOTS.sort(key=maxgap_deg)
def reps(c, ang):
    out = []
    if c == "A":
        for direction in (1, -1):
            for s in range(NS):
                q = np.sort(np.mod(direction * (ang - ang[s]), 1.0)); out.append(q[1:])
        return out
    if c in ("V", "O"):
        for s in range(NS):
            q = np.sort(np.mod(ang - ang[s], 1.0))
            if np.max(np.abs(np.sort(np.mod(-q, 1.0)) - q)) > 1e-9: continue
            if c == "V" and abs(q[4] - 0.5) > 1e-9: continue
            out.append(q[1:1 + CH[c]["n"]])
        return out
    if c == "E":
        q0 = np.sort(np.mod(ang, 1.0))
        for i in range(NS):
            mid = (q0[i] + (q0[(i + 1) % NS] + (1 if i == NS - 1 else 0))) / 2
            q = np.sort(np.mod(q0 - mid, 1.0))
            if np.max(np.abs(np.sort(np.mod(-q, 1.0)) - q)) > 1e-9: continue
            out.append(q[:4])
        return out
def in_box(x, X, slack=0): return all(X[i][0] - slack <= x[i] * S <= X[i][1] + slack for i in range(len(x)))
def classes_in(c, X, slack=0):
    return {k for k, rt in enumerate(ROOTS) for q in reps(c, rt) if in_box(q, X, slack)}

def widened_unique(c, Z, k):
    """a root on a face or corner of Z (e.g. a regular polygon on split lines) cannot be strictly inside a
    Krawczyk image of Z.  Widen Z on every side by its own width plus 2^-30 turn; if the auditor's Krawczyk
    gives K strictly inside the widened box W and the only auditor root in W is of class k, then W holds
    exactly one zero, of class k, and so does Z (subset of W)."""
    for extra in (1, 4):
        W = tuple((l - extra * (u - l) - (S >> 30), u + extra * (u - l) + (S >> 30)) for l, u in Z)
        r = kstep(c, W)
        if r[0] == "BOX" and r[2] and classes_in(c, W) == {k}: return True
    return False
def attribute(c, X, k, levels=12, cap=4096):
    """all zeros in X are of class k: pieces excluded, or contracted to a box with a unique zero holding root k."""
    todo = [(X, 0)]; used = 0
    while todo:
        Y, d = todo.pop(); used += 1
        if used > cap: return False
        if one_box(c, Y): continue
        Z = Y; done = False
        for _ in range(8):
            r = kstep(c, Z)
            if r[0] == "EMPTY": done = True; break
            if r[0] == "NA": break
            if r[2]:
                cl = classes_in(c, Z)
                if cl == {k}: done = True; break
                return False          # unique zero of another (or no) class of the auditor
            Z = r[1]
        if not done and widened_unique(c, Z, k): done = True
        if done: continue
        if d >= levels: return False
        L, R = split(Y); todo += [(L, d + 1), (R, d + 1)]
    return True

# ---------- main ----------
report = []; say = report.append; bad = 0
say(f"N = {NS}, S = {MULT} * 2^48, delta = {Fraction(GAP, S)} turn")
for k, rt in enumerate(ROOTS):
    say(f"  auditor root R{k}: max gap {maxgap_deg(rt):.6f} deg; chart representations " +
        ", ".join(f"{c} {len(reps(c, rt))}" for c in CHARTS))
LABEL = {}
for mode in ("naive", "geo"):
    res = json.loads((RES / mode / "result.json").read_text()); dec = res["decision"]
    raw = (RES / mode / "ledger.jsonl.gz").read_bytes()
    say(f"== {mode}: status {res['status']}, calls {dec['calls']}, nodes {dec['nodes']}, witness trials {dec['witness_trials']}, pending {dec['frontier']['pending_boxes']}")
    L = res["ledger"]
    if hashlib.sha256(raw).hexdigest() != L["sha256"] or len(raw) != L["bytes"]: say("  !! ledger SHA / bytes mismatch"); bad += 1
    recs = [json.loads(l) for l in gzip.decompress(raw).decode().splitlines()]
    if len(recs) != L["lines"] or len(recs) != dec["nodes"]: say("  !! line count mismatch"); bad += 1
    tally = Counter(r["tag"] for r in recs)
    if dict(tally) != dec["tags"]: say(f"  !! tally {dict(tally)} != {dec['tags']}"); bad += 1
    ntrials = sum(len(r.get("trials", [])) for r in recs)
    say(f"  records {len(recs)}; certificate trials in records {ntrials}; nodes + trials = {len(recs) + ntrials} (calls {dec['calls']}); tags {dict(tally)}")
    if len(recs) + ntrials != dec["calls"]: say("  !! nodes + trials != calls"); bad += 1
    # certificates of new representatives
    news = [r for r in recs if r.get("match") and r["match"][0] == "new"]
    say(f"  new representatives: {[r['match'][1] for r in news]} (result.json {dec['representatives']})")
    if [r["match"][1] for r in news] != dec["representatives"]: bad += 1
    mgs = {}
    for r in news:
        lab = r["match"][1]
        pa = [t for t in r["trials"] if t["chart"] == "A"][-1]["proof"]
        X, K = [tuple(v) for v in pa["X"]], pa["K"]
        inside = all(x0 < k0 and k1 < x1 for (x0, x1), (k0, k1) in zip(X, K))
        phys = all(aff(g, X)[0] >= GAP for g in GAPS["A"])
        rk = kstep("A", tuple(X)); own_ok = rk[0] == "BOX" and rk[2]
        cl = classes_in("A", tuple(tuple(v) for v in K))
        mg = [v / S * 360 for v in pa["max_gap"]]; mgs[lab] = pa["max_gap"]
        say(f"  cert {lab} (chart {r['chart']}): A radius 2^-{pa['radius_bits']}, K strictly inside X {inside}, X physical {phys}, "
            f"auditor Krawczyk K' strictly inside X {own_ok}, auditor roots in K {sorted('R%d' % k for k in cl)}, max gap [{mg[0]:.4f}, {mg[1]:.4f}] deg")
        bad += (not inside) + (not phys) + (not own_ok) + (len(cl) != 1)
        if len(cl) == 1: LABEL[lab] = next(iter(cl))
        cps = [t for t in r["trials"] if t["chart"] != "A"]
        if mode == "geo":
            if not cps: say("  !! no chart certificate"); bad += 1
            else:
                cp = cps[-1]["proof"]; c = cps[-1]["chart"]; Kc = [tuple(v) for v in cp["K"]]; Xc = [tuple(v) for v in cp["X"]]
                p = CH[c]["pos"]; img = [aff(sub(p[i], p[0]), Kc) for i in range(1, NS)]
                linked = all(X[i][0] <= img[i][0] and img[i][1] <= X[i][1] for i in range(NS - 1))
                cin = all(x0 < k0 and k1 < x1 for (x0, x1), (k0, k1) in zip(Xc, Kc))
                rc = kstep(c, tuple(Xc)); cown = rc[0] == "BOX" and rc[2]
                say(f"      chart {c} certificate radius 2^-{cp['radius_bits']}: K strictly inside X {cin}, auditor Krawczyk strict {cown}, "
                    f"chart K mapped to A inside A box X {linked}")
                bad += (not linked) + (not cin) + (not cown)
    iv = sorted(mgs.values())
    disj = all(iv[i][1] < iv[i + 1][0] for i in range(len(iv) - 1))
    say(f"  max-gap intervals pairwise disjoint: {disj}"); bad += (not disj)
    say(f"  labels -> auditor roots: {{{', '.join(f'{a}: R{b}' for a, b in LABEL.items())}}}")
    # tree
    starts = ["A"] if mode == "naive" else [c for c in CHARTS if c != "A"]
    stack = [(c, "", CH[c]["start"]) for c in starts][::-1]
    boxes = {}; leaves = []; ok = True
    for r in recs:
        if not stack: ok = False; break
        c, path, X = stack.pop()
        if (r["chart"], r["path"]) != (c, path): ok = False; break
        boxes[c, path] = X
        if r["tag"] == "SPLIT":
            Lb, Rb = split(X); stack += [(c, path + "1", Rb), (c, path + "0", Lb)]
        else: leaves.append((c, path, X, r["tag"]))
    rest = [(c, p) for c, p, X in stack[::-1]]
    if res["status"] == "BUDGET":
        pend = [tuple(v) for v in dec["frontier"]["pending"]]
        same = sorted(rest) == sorted(pend)
        vol = sum(Fraction(1, 2 ** len(p)) for c, p in rest)
        rf = dec["frontier"]["by_chart"]["A"]["rectangle_fraction"]
        say(f"  BUDGET: stack left {len(rest)} boxes, equal to the pending list {same}; pending volume {float(vol):.6f} (result.json {rf[0] / rf[1]:.6f}, equal {vol == Fraction(rf[0], rf[1])})")
        ok = ok and same and vol == Fraction(rf[0], rf[1])
    else:
        ok = ok and not stack
    say(f"  preorder rebuild complete, every split has both children: {ok}; leaves {len(leaves)}; max depth {max(len(p) for _, p, _, _ in leaves)}")
    bad += (not ok)
    # OUT
    def out_ok(c, X): return any(aff(g, X)[1] < GAP for g in GAPS[c]) or pair_ranges(c, X) is None
    no = [(c, X) for c, p, X, t in leaves if t == "OUT"]
    good = sum(out_ok(c, X) for c, X in no)
    say(f"  OUT leaves with a gap < delta on the whole box or an empty difference range: {good}/{len(no)}"); bad += (good != len(no))
    if mode == "naive":
        say("  (naive: BUDGET, no count; NO leaves not re-excluded)")
        continue
    # NO
    nat = kr = sp = empty = 0; left = []
    for c, p, X, t in leaves:
        if t != "NO": continue
        r1 = rows_natural(c, X)
        if r1 == "EMPTY": empty += 1; continue
        if excluded(r1): nat += 1; continue
        if krawczyk_excludes(c, X): kr += 1; continue
        if split_excludes(c, X): sp += 1; continue
        left.append((c, p))
    nno = sum(1 for *_, t in leaves if t == "NO")
    say(f"  NO leaves {nno}: no physical point {empty}, natural form {nat}, Krawczyk {kr}, own bisection {sp}, not confirmed {len(left)}")
    if left: say(f"    unconfirmed (chart, depth): {dict(Counter((c, len(p)) for c, p in left))}")
    bad += len(left)
    # tagged leaves
    tl = [(c, p, X, t) for c, p, X, t in leaves if t not in ("NO", "OUT")]
    att = Counter(); fail = []
    for c, p, X, t in tl:
        if t in LABEL and attribute(c, X, LABEL[t]): att[t] += 1
        else: fail.append((c, p, t))
    say(f"  tagged leaves {len(tl)} {dict(Counter(t for *_, t in tl))}: attribution confirmed by the auditor {dict(att)}, not confirmed {len(fail)}")
    if fail: say(f"    not confirmed: {fail[:10]}")
    bad += len(fail)
    # roots in leaves
    def locate(c, x):
        hits = []
        def walk(path):
            X = boxes[c, path]
            if not in_box(x, X): return
            if (c, path + "0") in boxes: walk(path + "0"); walk(path + "1")
            else: hits.append(next(t for cc, pp, XX, t in leaves if cc == c and pp == path))
        walk(""); return hits
    inv = {v: k for k, v in LABEL.items()}
    for k, rt in enumerate(ROOTS):
        tags = Counter(); nrep = 0
        for c in starts:
            for q in reps(c, rt):
                nrep += 1
                for t in locate(c, q): tags[t] += 1
        want = inv.get(k)
        say(f"  root R{k} (label {want}): {nrep} chart representations, leaf tags met {dict(tags)}")
        bad += (not tags) + any(t != want for t in tags)
say(f"\nproblems: {bad}")
print("\n".join(report))
