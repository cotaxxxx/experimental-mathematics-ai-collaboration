"""chat audit: re-reading of Muse's coorbital check ledgers (solver: gap variables; reader: angle variables).
Written by the auditor (Claude) for the N=7 production run, to be run by Dig on the research PC
(ledgers are too large for git; Judge ruling 9709d47). Own code only: imports nothing from the bundle and
runs none of its code. Needs only Python 3 + NumPy. Floating point with margins: NOT a proof.

 [1] tree: one root; every 'bisected' node has exactly two children; each child's recorded box lies inside one
     half of the parent's recorded box, split at the midpoint of some coordinate, the two children taking different
     halves (certified children may be inflated for the certificate and are counted separately). Every id from 0 to
     max appears exactly once.
 [2] solver excluded leaves ('excluded', 'excluded_constraint'): the auditor's own evaluation re-excludes each one
     (sum constraint / natural interval form of all N equations / own Krawczyk with a feasible midpoint / own
     bisection up to 12 levels and 4096 boxes per leaf). Leaves not confirmed are listed by id.
 [3] roots: every representation (cyclic shift, reflection) of the auditor's own float roots lands only in
     'certified' leaves. Certified leaves that contain none of these roots are counted and listed (a new class
     would show up here).
 [4] undecided leaves (if the cap was hit): count and volume fraction of the root box.

usage: python3 -I muse_n7_ledger_recheck.py --n 7 --solver <ledger.jsonl> [--reader <ledger.jsonl>] [--out report.txt]
self-test on the published N=6 ledgers: --n 6 (the auditor's own N=6 roots are built in for N=4, 6, 7).
"""
import argparse, json, sys, time
import numpy as np

PI = np.pi
STAT = {"bisected": 0, "excluded": 1, "excluded_constraint": 2, "certified": 3, "undecided": 4}
SNAME = {v: k for k, v in STAT.items()}
out_lines = []
def say(s):
    out_lines.append(s); print(s, flush=True)

# ---------------- f, f' ----------------
def f(t):
    t = np.mod(t, 2*PI); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
def fp(t):
    s = np.sin(np.mod(t, 2*PI)/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
lo_, hi_ = 1.0, 3.0
for _ in range(200):
    mid = (lo_+hi_)/2
    if fp(mid) > 0: lo_ = mid
    else: hi_ = mid
THA = (lo_+hi_)/2   # zero of f' in (0, pi): 1.8910822898...
assert abs(THA - 1.8910822898) < 1e-9

def padv(a, b):
    e = 1e-9*(1+np.maximum(np.abs(a), np.abs(b))); return a-e, b+e
def frange_v(a, b):
    """enclosure of f on [a,b] subset of (0, 2pi), vectorised. f has extrema only at THA, 2pi-THA there."""
    fa, fb = f(a), f(b); lo = np.minimum(fa, fb); hi = np.maximum(fa, fb)
    for t in (THA, 2*PI-THA):
        inside = (a < t) & (t < b); ft = f(t)
        lo = np.where(inside, np.minimum(lo, ft), lo); hi = np.where(inside, np.maximum(hi, ft), hi)
    return padv(lo, hi)
def fprange_v(a, b):
    """f' decreasing on (0,pi), increasing on (pi,2pi); minimum -7/8 at pi."""
    fa, fb = fp(a), fp(b); lo = np.minimum(fa, fb); hi = np.maximum(fa, fb)
    inside = (a < PI) & (PI < b); lo = np.where(inside, np.minimum(lo, -7/8), lo)
    return padv(lo, hi)

# ---------------- own roots ----------------
SEEDS = {4: {"square": [90]*4, "60-120": [60, 60, 120, 120], "kite": [41.4977207, 37.3559081, 41.4977207, 239.6486504]},
         6: {"hexagon": [60]*6, "A": [47.5240066, 40.5198694, 40.5198694, 47.5240066, 91.9561240, 91.9561240],
             "B": [30.0127857, 28.5367337, 30.0127857, 36.3094839, 198.8187272, 36.3094839]},
         7: {"heptagon": [360/7]*7,
             "E179": [28.535506, 35.463237, 179.447175, 35.463237, 28.535506, 26.277669, 26.277669],
             "A69": [41.594733, 49.282395, 69.332270, 69.332270, 49.282395, 41.594733, 39.581203],
             "B60.55": [55.547507, 60.548136, 55.547507, 48.778453, 45.399971, 45.399971, 48.778453],
             "C60.39": [60.391818, 60.391818, 51.642868, 45.897464, 44.135698, 45.897464, 51.642868]}}
def Fg(g, N):
    a = np.concatenate(([0.0], np.cumsum(g)))
    return np.array([sum(f(a[j]-a[i]) for j in range(N) if j != i) for i in range(1, N)])
def newton(g0, N):
    g = np.array(g0, float)
    for _ in range(60):
        F = Fg(g, N); J = np.zeros((N-1, N-1)); h = 1e-7
        for k in range(N-1):
            e = np.zeros(N-1); e[k] = h; J[:, k] = (Fg(g+e, N)-Fg(g-e, N))/(2*h)
        g = g - np.linalg.solve(J, F)
        if np.max(np.abs(Fg(g, N))) < 1e-13: break
    return g
def own_roots(N):
    R = {}
    for k, deg in SEEDS[N].items():
        g = newton(np.radians(deg[:-1]), N); assert np.max(np.abs(Fg(g, N))) < 1e-11, (N, k)
        R[k] = np.concatenate((g, [2*PI - g.sum()]))
    return R
def reps(g):
    N = len(g); res = []
    for seq in (g, g[::-1]):
        for s in range(N): res.append(np.roll(seq, -s)[:-1])
    return res

# ---------------- ledger loading ----------------
def load(path, m):
    n = 0
    with open(path) as fh:
        for _ in fh: n += 1
    ids = np.empty(n, np.int64); par = np.empty(n, np.int64); st = np.empty(n, np.int8)
    LO = np.empty((n, m)); HI = np.empty((n, m))
    with open(path) as fh:
        for k, line in enumerate(fh):
            r = json.loads(line); ids[k] = r["id"]; par[k] = r["parent"]; st[k] = STAT[r["status"]]
            LO[k] = r["lo"]; HI[k] = r["hi"]
    order = np.argsort(ids, kind="stable")
    return ids[order], par[order], st[order], LO[order], HI[order]

def tree_check(name, ids, par, st, LO, HI):
    ok = True; msgs = []
    if not np.array_equal(ids, np.arange(len(ids))):
        ok = False; msgs.append("ids are not exactly 0..max once each")
    roots = np.where(par == -1)[0]
    if len(roots) != 1: ok = False; msgs.append(f"roots {len(roots)}")
    bis = np.where(st == STAT["bisected"])[0]
    nonroot = np.where(par != -1)[0]
    # parent must exist and be bisected
    pv = par[nonroot]
    if np.any(pv < 0) or np.any(pv >= len(ids)) or np.any(st[pv] != STAT["bisected"]):
        ok = False; msgs.append("some node's parent is missing or not bisected")
    cnt = np.bincount(pv, minlength=len(ids))
    badc = bis[cnt[bis] != 2]
    if len(badc): ok = False; msgs.append(f"bisected nodes without exactly 2 children: {len(badc)} e.g. {badc[:5].tolist()}")
    # children pairs
    o = np.argsort(pv, kind="stable"); ch = nonroot[o]; pp = pv[o]
    good = cnt[pp] == 2
    ch, pp = ch[good], pp[good]
    c1, c2, P = ch[0::2], ch[1::2], pp[0::2]
    assert np.array_equal(P, pp[1::2])
    tol = 1e-12
    def inside(lo, hi, L, H): return np.all((L - tol <= lo) & (hi <= H + tol), axis=1)
    fit = np.zeros(len(P), bool); infl = np.zeros(len(P), np.int64); shr = np.zeros(len(P), np.int64)
    m = LO.shape[1]
    for k in range(m):
        mid = (LO[P, k] + HI[P, k]) / 2
        L1, H1 = LO[P].copy(), HI[P].copy(); H1[:, k] = mid
        L2, H2 = LO[P].copy(), HI[P].copy(); L2[:, k] = mid
        for (A, B) in ((c1, c2), (c2, c1)):
            ia = inside(LO[A], HI[A], L1, H1); ib = inside(LO[B], HI[B], L2, H2)
            ca = st[A] == STAT["certified"]; cb = st[B] == STAT["certified"]
            hit = ~fit & (ia | ca) & (ib | cb) & (ia | ib)
            infl += hit * ((~ia).astype(np.int64) + (~ib).astype(np.int64))
            shr += hit * ((ia & np.any(np.abs(np.concatenate([LO[A]-L1, HI[A]-H1], 1)) > 1e-15, axis=1)).astype(np.int64)
                          + (ib & np.any(np.abs(np.concatenate([LO[B]-L2, HI[B]-H2], 1)) > 1e-15, axis=1)).astype(np.int64))
            fit |= hit
    if not np.all(fit):
        ok = False; msgs.append(f"children not midpoint halves of parent: {np.sum(~fit)} e.g. parents {P[~fit][:5].tolist()}")
    counts = {SNAME[s]: int(np.sum(st == s)) for s in range(5) if np.any(st == s)}
    say(f"[1] {name}: nodes {len(ids)}, statuses {counts}, one root {len(roots) == 1}, tree complete and "
        f"children are midpoint halves {ok}, shrunk children {int(shr.sum())}, inflated certified children {int(infl.sum())}"
        + ("" if ok else " | " + "; ".join(msgs)))
    return ok

# ---------------- own exclusion (gap variables) ----------------
def pair_ranges_v(N, lo, hi):
    """lo, hi: (B, N-1) gap boxes. returns feasible mask (B,) and arrays a, b of shape (B, N, N) for arc i->j."""
    B = lo.shape[0]; dl = 2*PI/(3*N)
    glo = np.concatenate([lo, np.maximum(dl, 2*PI - hi.sum(1))[:, None]], 1)
    ghi = np.concatenate([hi, np.minimum(2*PI - (N-1)*dl, 2*PI - lo.sum(1))[:, None]], 1)
    feas = glo[:, -1] <= ghi[:, -1]
    SL, SH = glo.sum(1), ghi.sum(1)
    cl = np.concatenate([np.zeros((B, 1)), np.cumsum(np.concatenate([glo, glo], 1), 1)], 1)
    chh = np.concatenate([np.zeros((B, 1)), np.cumsum(np.concatenate([ghi, ghi], 1), 1)], 1)
    a = np.full((B, N, N), np.nan); b = np.full((B, N, N), np.nan)
    for i in range(N):
        for j in range(N):
            if i == j: continue
            k = (j - i) % N
            sl = cl[:, i+k] - cl[:, i]; sh = chh[:, i+k] - chh[:, i]
            aa = np.maximum.reduce([sl, 2*PI - (SH - sh), np.full(B, k*dl)])
            bb = np.minimum.reduce([sh, 2*PI - (SL - sl), np.full(B, 2*PI - (N-k)*dl)])
            feas &= aa <= bb
            a[:, i, j] = aa; b[:, i, j] = bb
    return feas, a, b

def natural_excl_v(N, lo, hi):
    feas, a, b = pair_ranges_v(N, lo, hi)
    ex = ~feas
    ok = feas
    Fl = np.zeros((lo.shape[0], N)); Fh = np.zeros((lo.shape[0], N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            u, v = frange_v(np.where(ok, a[:, i, j], 1.0), np.where(ok, b[:, i, j], 1.0))
            Fl[:, i] += u; Fh[:, i] += v
    ex |= ok & np.any((Fl > 0) | (Fh < 0), axis=1)
    return ex

def krawczyk_excl_v(N, lo, hi, iters=4):
    m = N-1; dl = 2*PI/(3*N); B = lo.shape[0]
    lo = lo.copy(); hi = hi.copy(); ex = np.zeros(B, bool); alive = np.ones(B, bool)
    for _ in range(iters):
        idx = np.where(alive & ~ex)[0]
        if len(idx) == 0: break
        L, H = lo[idx], hi[idx]
        feas, a, b = pair_ranges_v(N, L, H)
        ex[idx[~feas]] = True
        x = (L+H)/2
        good = feas & np.all(x >= dl, axis=1) & (x.sum(1) <= 2*PI - dl)
        alive[idx[feas & ~good]] = False
        idx, L, H, x, a, b = idx[good], L[good], H[good], x[good], a[good], b[good]
        if len(idx) == 0: break
        n = len(idx)
        ang = np.concatenate([np.zeros((n, 1)), np.cumsum(x, 1)], 1)
        Fx = np.zeros((n, m)); Jx = np.zeros((n, m, m)); Jl = np.zeros((n, m, m)); Jh = np.zeros((n, m, m))
        for i in range(1, N):
            for j in range(N):
                if j == i: continue
                d = ang[:, j] - ang[:, i]
                Fx[:, i-1] += f(d); p = fp(np.mod(d, 2*PI))
                pl, ph = fprange_v(a[:, i, j], b[:, i, j])
                for t in range(m):
                    c = (1 if j > t else 0) - (1 if i > t else 0)
                    if c == 0: continue
                    Jx[:, i-1, t] += c*p
                    if c > 0: Jl[:, i-1, t] += pl; Jh[:, i-1, t] += ph
                    else: Jl[:, i-1, t] -= ph; Jh[:, i-1, t] -= pl
        det = np.linalg.det(Jx); ok = np.isfinite(det) & (np.abs(det) > 1e-300)
        alive[idx[~ok]] = False
        idx, L, H, x, Fx, Jx, Jl, Jh = idx[ok], L[ok], H[ok], x[ok], Fx[ok], Jx[ok], Jl[ok], Jh[ok]
        if len(idx) == 0: break
        Y = np.linalg.inv(Jx)
        K = x - np.einsum("nik,nk->ni", Y, Fx)
        Kl = K - 1e-9*(1+np.abs(K)); Kh = K + 1e-9*(1+np.abs(K))
        Yp, Yn = np.maximum(Y, 0), np.minimum(Y, 0)
        prl = np.einsum("nik,nkt->nit", Yp, Jl) + np.einsum("nik,nkt->nit", Yn, Jh)
        prh = np.einsum("nik,nkt->nit", Yp, Jh) + np.einsum("nik,nkt->nit", Yn, Jl)
        I = np.eye(m)[None]
        ml, mh = I - prh, I - prl
        w0 = (L - x)[:, None, :]; w1 = (H - x)[:, None, :]
        P = np.stack([ml*w0, ml*w1, mh*w0, mh*w1])
        Kl = Kl + P.min(0).sum(2); Kh = Kh + P.max(0).sum(2)
        nl = np.maximum(Kl, L); nh = np.minimum(Kh, H)
        empty = np.any(nl > nh, axis=1)
        ex[idx[empty]] = True
        lo[idx[~empty]] = nl[~empty]; hi[idx[~empty]] = nh[~empty]
    return ex

def exclude_batch(N, lo, hi):
    ex = natural_excl_v(N, lo, hi)
    nat = ex.copy()
    rest = np.where(~ex)[0]
    if len(rest):
        kr = krawczyk_excl_v(N, lo[rest], hi[rest]); ex[rest[kr]] = True
    return ex, nat

def split_confirm(N, lo, hi, levels=12, cap=4096):
    """own bisection for leaves not excluded directly; vectorised over the leaves."""
    n = lo.shape[0]; done = np.zeros(n, bool); failed = np.zeros(n, bool)
    used = np.zeros(n, np.int64)
    L, H, org = lo.copy(), hi.copy(), np.arange(n); d = 0
    while len(org):
        used += np.bincount(org, minlength=n)
        failed |= used > cap
        ex, _ = exclude_batch(N, L, H)
        keep = ~ex & ~failed[org]
        if d >= levels:
            failed[np.unique(org[keep])] = True; break
        L, H, org = L[keep], H[keep], org[keep]
        if len(org) == 0: break
        k = np.argmax(H - L, axis=1); r = np.arange(len(org)); mid = (L[r, k] + H[r, k])/2
        L1, H1 = L.copy(), H.copy(); H1[r, k] = mid; L2, H2 = L.copy(), H.copy(); L2[r, k] = mid
        L, H, org = np.concatenate([L1, L2]), np.concatenate([H1, H2]), np.concatenate([org, org]); d += 1
    done = ~failed
    return done

def solver_exclusion(N, st, LO, HI, chunk=200000):
    idx = np.where((st == STAT["excluded"]) | (st == STAT["excluded_constraint"]))[0]
    nat = kr = sp = 0; left = []
    for s in range(0, len(idx), chunk):
        I = idx[s:s+chunk]
        ex, natm = exclude_batch(N, LO[I], HI[I])
        nat += int(natm.sum()); kr += int((ex & ~natm).sum())
        R = I[~ex]
        if len(R):
            ok = split_confirm(N, LO[R], HI[R]); sp += int(ok.sum()); left += R[~ok].tolist()
    say(f"[2] N={N} solver excluded leaves {len(idx)}: natural/constraint {nat}, Krawczyk {kr}, own bisection {sp}, "
        f"not confirmed {len(left)}" + (f" ids e.g. {left[:20]}" if left else ""))
    return left

# ---------------- roots in leaves ----------------
def build_children(par, n):
    nonroot = np.where(par != -1)[0]; o = np.argsort(par[nonroot], kind="stable")
    ch = nonroot[o]; pv = par[nonroot][o]
    start = np.searchsorted(pv, np.arange(n)); end = np.searchsorted(pv, np.arange(n), side="right")
    return ch, start, end
def locate(par, st, LO, HI, kids, x, tol=1e-12):
    ch, start, end = kids; res = []; leaves = []
    stack = list(np.where(par == -1)[0])
    if not any(np.all((LO[r]-tol <= x) & (x <= HI[r]+tol)) for r in stack): return ["OUTSIDE_ROOT"], []
    while stack:
        nid = stack.pop()
        if not np.all((LO[nid]-tol <= x) & (x <= HI[nid]+tol)): continue
        if st[nid] != STAT["bisected"]:
            res.append(SNAME[int(st[nid])]); leaves.append(int(nid)); continue
        kids_ = ch[start[nid]:end[nid]]
        hit = [c for c in kids_ if np.all((LO[c]-tol <= x) & (x <= HI[c]+tol))]
        if not hit: res.append("REMOVED")
        stack += hit
    return res, leaves

def roots_check(N, name, var, par, st, LO, HI, roots):
    from collections import Counter
    kids = build_children(par, len(par)); bad = 0; met = set()
    for k, g in roots.items():
        tags = Counter()
        for q in reps(g):
            x = np.array(q) if var == "gap" else np.cumsum(q)
            t, lv = locate(par, st, LO, HI, kids, x)
            for u in t: tags[u] += 1
            met.update(lv)
        say(f"[3] N={N} {name} root {k}: leaves met {dict(tags)}")
        bad += any(t != "certified" for t in tags) + (not tags)
    cert = np.where(st == STAT["certified"])[0]
    lonely = [int(c) for c in cert if int(c) not in met]
    say(f"[3] N={N} {name}: certified leaves {len(cert)}, containing none of the auditor's roots {len(lonely)}"
        + (f" ids {lonely[:20]}; boxes e.g. lo {LO[lonely[0]].tolist()} hi {HI[lonely[0]].tolist()}" if lonely else ""))
    return bad + len(lonely)

def undecided(N, name, st, LO, HI, par):
    u = np.where(st == STAT["undecided"])[0]
    if len(u) == 0:
        say(f"[4] N={N} {name}: undecided leaves 0"); return
    r = np.where(par == -1)[0][0]
    vol = np.prod(HI[u]-LO[u], axis=1).sum(); v0 = np.prod(HI[r]-LO[r])
    say(f"[4] N={N} {name}: undecided leaves {len(u)}, volume fraction of the root box {vol/v0:.3e}")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--solver"); ap.add_argument("--reader"); ap.add_argument("--out")
    A = ap.parse_args(); N = A.n; m = N-1; t0 = time.time(); bad = 0
    say(f"chat ledger recheck N={N}; numpy {np.__version__}; python {sys.version.split()[0]}; THA {THA:.10f}")
    roots = own_roots(N)
    for k, g in roots.items():
        say(f"  own root {k}: gaps deg {np.round(np.degrees(g), 6).tolist()} max|F| {np.max(np.abs(Fg(g[:-1], N))):.1e}")
    for side, path, var in (("solver", A.solver, "gap"), ("reader", A.reader, "angle")):
        if not path: continue
        ids, par, st, LO, HI = load(path, m)
        say(f"  {side}: loaded {len(ids)} records from {path} ({time.time()-t0:.0f}s)")
        bad += not tree_check(f"N={N} {side}", ids, par, st, LO, HI)
        if side == "solver":
            bad += len(solver_exclusion(N, st, LO, HI))
            say(f"  ({time.time()-t0:.0f}s)")
        bad += roots_check(N, side, var, par, st, LO, HI, roots)
        undecided(N, side, st, LO, HI, par)
        del ids, par, st, LO, HI
    say(f"\nproblems: {bad}   (seconds {time.time()-t0:.0f})")
    if A.out:
        open(A.out, "w").write("\n".join(out_lines) + "\n")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
