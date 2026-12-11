"""chat audit: streaming re-reading of Muse's coorbital check ledgers (ledger.jsonl.gz, fields id/parent/status/lo/hi),
for the large N = 8, 9 runs on the research PC. Own code only (the evaluation functions are copied verbatim from the
auditor's earlier scripts docs/coorbital_n7_20261211/chat_checks/muse_n7_ledger_recheck.py (gap variables) and
muse_reader_exclusion_recheck.py (angle variables)); imports nothing from the bundle, runs none of its code.
NumPy only. Floating point with margins: NOT a proof.

Pass 1 streams the gzip ledger once into id-indexed memory-mapped arrays in --workdir (disk, not RAM).
 [1] tree: every id 0..max exactly once; one root; every 'bisected' node has exactly two children; the children
     lie in the two midpoint halves of some coordinate (certified children may be inflated).
 [2] every 'excluded' / 'excluded_constraint' leaf is re-excluded by the auditor (constraint / natural form /
     Krawczyk with feasible midpoint / own bisection, first 12 levels then 16 and 20 for what remains).
 [3] roots: every representation (cyclic shift, reflection) of the auditor's own float roots (--roots json, from
     audit_own_roots_n8_n9.py) is located in the tree; reports the leaf statuses met. Certified leaves that contain
     none of these roots are counted and listed (a new class would show up here).
 [4] undecided leaves: count, volume fraction of the root box, and how many root representations sit in them.

usage: python3 -I muse_ledger_recheck_stream.py --n 8 --kind solver|reader --ledger <ledger.jsonl.gz>
        --roots audit_own_roots_n8_n9.json --workdir <empty dir on a large disk> [--out report.txt]
"""
import argparse, gzip, json, os, sys, time
import numpy as np
PI = np.pi
STAT = {"bisected": 0, "excluded": 1, "excluded_constraint": 2, "certified": 3, "undecided": 4}
SNAME = {v: k for k, v in STAT.items()}
out_lines = []
def say(s):
    out_lines.append(s); print(s, flush=True)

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


def propagate(N, lo, hi):
    """box of alpha_1..alpha_{N-1}; returns feasible mask and tightened L, U (B, N+1) incl. alpha_0=0, alpha_N=2pi."""
    B = lo.shape[0]; dl = 2*PI/(3*N)
    L = np.concatenate([np.zeros((B, 1)), lo, np.full((B, 1), 2*PI)], 1)
    U = np.concatenate([np.zeros((B, 1)), hi, np.full((B, 1), 2*PI)], 1)
    for _ in range(2):
        for k in range(1, N+1): L[:, k] = np.maximum(L[:, k], L[:, k-1] + dl)
        for k in range(N-1, -1, -1): U[:, k] = np.minimum(U[:, k], U[:, k+1] - dl)
    feas = np.all(L <= U + 1e-15, axis=1)
    return feas, L, U

def r_pair_ranges(N, L, U):
    """d_ij = alpha_j - alpha_i mod 2pi for satellites i != j (0..N-1); (B,N,N) lo/hi; feasible mask."""
    B = L.shape[0]; dl = 2*PI/(3*N); a = np.zeros((B, N, N)); b = np.zeros((B, N, N)); feas = np.ones(B, bool)
    for i in range(N):
        for j in range(N):
            if i == j: continue
            if j > i:
                k = j - i; aa = np.maximum(L[:, j] - U[:, i], k*dl); bb = np.minimum(U[:, j] - L[:, i], 2*PI - (N-k)*dl)
            else:
                k = i - j; aa = np.maximum(2*PI - (U[:, i] - L[:, j]), (N-k)*dl); bb = np.minimum(2*PI - (L[:, i] - U[:, j]), 2*PI - k*dl)
            feas &= aa <= bb + 1e-15
            a[:, i, j] = aa; b[:, i, j] = np.maximum(aa, bb)
    return feas, a, b

def r_natural(N, lo, hi):
    feas, L, U = propagate(N, lo, hi)
    f2, a, b = r_pair_ranges(N, L, U); ok = feas & f2
    ex_c = ~ok
    Fl = np.zeros((lo.shape[0], N)); Fh = np.zeros((lo.shape[0], N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            u, v = frange_v(np.where(ok, a[:, i, j], 1.0), np.where(ok, b[:, i, j], 1.0)); Fl[:, i] += u; Fh[:, i] += v
    ex_n = ok & np.any((Fl > 0) | (Fh < 0), axis=1)
    return ex_c, ex_n

def r_krawczyk(N, lo, hi, iters=4):
    m = N-1; dl = 2*PI/(3*N); B = lo.shape[0]
    lo = lo.copy(); hi = hi.copy(); ex = np.zeros(B, bool); alive = np.ones(B, bool)
    for _ in range(iters):
        idx = np.where(alive & ~ex)[0]
        if len(idx) == 0: break
        feas, L, U = propagate(N, lo[idx], hi[idx])
        f2, a, b = r_pair_ranges(N, L, U); feas &= f2
        ex[idx[~feas]] = True
        idx, L, U, a, b = idx[feas], L[feas], U[feas], a[feas], b[feas]
        if len(idx) == 0: break
        Lx, Ux = L[:, 1:N], U[:, 1:N]
        x = (Lx + Ux)/2
        al = np.concatenate([np.zeros((len(idx), 1)), x, np.full((len(idx), 1), 2*PI)], 1)
        good = np.all(np.diff(al, axis=1) >= dl, axis=1)
        alive[idx[~good]] = False
        idx, Lx, Ux, x, a, b = idx[good], Lx[good], Ux[good], x[good], a[good], b[good]
        if len(idx) == 0: break
        n = len(idx); ang = np.concatenate([np.zeros((n, 1)), x], 1)
        Fx = np.zeros((n, m)); Jx = np.zeros((n, m, m)); Jl = np.zeros((n, m, m)); Jh = np.zeros((n, m, m))
        for r, i in enumerate(range(1, N)):
            for j in range(N):
                if j == i: continue
                d = np.mod(ang[:, j] - ang[:, i], 2*PI); Fx[:, r] += f(d); p = fp(d)
                pl, ph = fprange_v(a[:, i, j], b[:, i, j])
                if j >= 1: Jx[:, r, j-1] += p; Jl[:, r, j-1] += pl; Jh[:, r, j-1] += ph
                Jx[:, r, i-1] -= p; Jl[:, r, i-1] -= ph; Jh[:, r, i-1] -= pl
        det = np.linalg.det(Jx); ok = np.isfinite(det) & (np.abs(det) > 1e-300)
        alive[idx[~ok]] = False
        idx, Lx, Ux, x, Fx, Jx, Jl, Jh = idx[ok], Lx[ok], Ux[ok], x[ok], Fx[ok], Jx[ok], Jl[ok], Jh[ok]
        if len(idx) == 0: break
        Y = np.linalg.inv(Jx); K = x - np.einsum("nik,nk->ni", Y, Fx)
        Kl = K - 1e-9*(1+np.abs(K)); Kh = K + 1e-9*(1+np.abs(K))
        Yp, Yn = np.maximum(Y, 0), np.minimum(Y, 0)
        prl = np.einsum("nik,nkt->nit", Yp, Jl) + np.einsum("nik,nkt->nit", Yn, Jh)
        prh = np.einsum("nik,nkt->nit", Yp, Jh) + np.einsum("nik,nkt->nit", Yn, Jl)
        I = np.eye(m)[None]; ml, mh = I - prh, I - prl
        w0 = (Lx - x)[:, None, :]; w1 = (Ux - x)[:, None, :]
        P = np.stack([ml*w0, ml*w1, mh*w0, mh*w1])
        Kl = Kl + P.min(0).sum(2); Kh = Kh + P.max(0).sum(2)
        nl = np.maximum(Kl, Lx); nh = np.minimum(Kh, Ux); empty = np.any(nl > nh, axis=1)
        ex[idx[empty]] = True; lo[idx[~empty]] = nl[~empty]; hi[idx[~empty]] = nh[~empty]
    return ex

def r_exclude(N, lo, hi):
    ex_c, ex_n = r_natural(N, lo, hi); ex = ex_c | ex_n
    kr = np.zeros(len(lo), bool); rest = np.where(~ex)[0]
    if len(rest): kr[rest] = r_krawczyk(N, lo[rest], hi[rest])
    return ex | kr, ex_c, ex_n, kr

def r_split_confirm(N, lo, hi, levels=12, cap=4096):
    n = lo.shape[0]; failed = np.zeros(n, bool); used = np.zeros(n, np.int64)
    L, H, org = lo.copy(), hi.copy(), np.arange(n); d = 0
    while len(org):
        used += np.bincount(org, minlength=n); failed |= used > cap
        ex = r_exclude(N, L, H)[0]; keep = ~ex & ~failed[org]
        if d >= levels: failed[np.unique(org[keep])] = True; break
        L, H, org = L[keep], H[keep], org[keep]
        if len(org) == 0: break
        k = np.argmax(H - L, axis=1); r = np.arange(len(org)); mid = (L[r, k] + H[r, k])/2
        L1, H1 = L.copy(), H.copy(); H1[r, k] = mid; L2, H2 = L.copy(), H.copy(); L2[r, k] = mid
        L, H, org = np.concatenate([L1, L2]), np.concatenate([H1, H2]), np.concatenate([org, org]); d += 1
    return ~failed


# ---------------- streaming load ----------------
def load(path, m, workdir):
    n = 0; maxid = -1
    with gzip.open(path, "rt") as fh:
        for line in fh:
            n += 1
    par = np.lib.format.open_memmap(os.path.join(workdir, "par.npy"), "w+", np.int64, (n,))
    st = np.lib.format.open_memmap(os.path.join(workdir, "st.npy"), "w+", np.int8, (n,))
    LO = np.lib.format.open_memmap(os.path.join(workdir, "lo.npy"), "w+", np.float64, (n, m))
    HI = np.lib.format.open_memmap(os.path.join(workdir, "hi.npy"), "w+", np.float64, (n, m))
    seen = np.zeros(n, bool); bad_id = 0
    st[:] = -1
    with gzip.open(path, "rt") as fh:
        for line in fh:
            r = json.loads(line); i = r["id"]
            if i < 0 or i >= n or seen[i]: bad_id += 1; continue
            seen[i] = True; par[i] = r["parent"]; st[i] = STAT[r["status"]]; LO[i] = r["lo"]; HI[i] = r["hi"]
    return n, par, st, LO, HI, bad_id + int((~seen).sum())

def tree_check(n, par, st, LO, HI, chunk=2_000_000):
    ok = True; msgs = []
    roots = np.where(np.asarray(par) == -1)[0]
    if len(roots) != 1: ok = False; msgs.append(f"roots {len(roots)}")
    p = np.asarray(par); nonroot = np.where(p != -1)[0]; pv = p[nonroot]
    if np.any(pv < 0) or np.any(pv >= n): ok = False; msgs.append("parent id out of range")
    pv = np.clip(pv, 0, n-1)
    if np.any(np.asarray(st)[pv] != STAT["bisected"]): ok = False; msgs.append("some parent is not 'bisected'")
    cnt = np.bincount(pv, minlength=n)
    bis = np.where(np.asarray(st) == STAT["bisected"])[0]
    badc = bis[cnt[bis] != 2]
    if len(badc): ok = False; msgs.append(f"bisected nodes without exactly 2 children: {len(badc)} e.g. {badc[:5].tolist()}")
    o = np.argsort(pv, kind="stable"); ch = nonroot[o]; pp = pv[o]; del o
    good = cnt[pp] == 2; ch, pp = ch[good], pp[good]
    c1all, c2all, Pall = ch[0::2], ch[1::2], pp[0::2]
    del ch, pp
    tol = 1e-12; m = LO.shape[1]; nfit_bad = 0; infl = 0; shr = 0
    for s in range(0, len(Pall), chunk):
        P = Pall[s:s+chunk]; c1 = c1all[s:s+chunk]; c2 = c2all[s:s+chunk]
        LP, HP = np.asarray(LO[P]), np.asarray(HI[P]); L1c, H1c = np.asarray(LO[c1]), np.asarray(HI[c1]); L2c, H2c = np.asarray(LO[c2]), np.asarray(HI[c2])
        s1 = np.asarray(st)[c1]; s2 = np.asarray(st)[c2]
        fit = np.zeros(len(P), bool)
        def inside(lo, hi, L, H): return np.all((L - tol <= lo) & (hi <= H + tol), axis=1)
        for k in range(m):
            mid = (LP[:, k] + HP[:, k]) / 2
            La, Ha = LP.copy(), HP.copy(); Ha[:, k] = mid
            Lb, Hb = LP.copy(), HP.copy(); Lb[:, k] = mid
            for (Al, Ah, sa, Bl, Bh, sb) in ((L1c, H1c, s1, L2c, H2c, s2), (L2c, H2c, s2, L1c, H1c, s1)):
                ia = inside(Al, Ah, La, Ha); ib = inside(Bl, Bh, Lb, Hb)
                ca = sa == STAT["certified"]; cb = sb == STAT["certified"]
                hit = ~fit & (ia | ca) & (ib | cb) & (ia | ib)
                infl += int((hit & ~ia).sum() + (hit & ~ib).sum())
                shr += int((hit & ia & np.any(np.abs(np.concatenate([Al-La, Ah-Ha], 1)) > 1e-15, axis=1)).sum()
                           + (hit & ib & np.any(np.abs(np.concatenate([Bl-Lb, Bh-Hb], 1)) > 1e-15, axis=1)).sum())
                fit |= hit
        nfit_bad += int((~fit).sum())
    if nfit_bad: ok = False; msgs.append(f"children not midpoint halves of the parent: {nfit_bad}")
    return ok, msgs, len(roots), shr, infl

def exclusion(kind, N, st, LO, HI, chunk=200_000):
    idx = np.where((np.asarray(st) == STAT["excluded"]) | (np.asarray(st) == STAT["excluded_constraint"]))[0]
    sp_fn = split_confirm if kind == "solver" else r_split_confirm
    direct = 0; split = {12: 0, 16: 0, 20: 0}; left = []
    for s in range(0, len(idx), chunk):
        I = idx[s:s+chunk]; lo = np.asarray(LO[I]); hi = np.asarray(HI[I])
        if kind == "solver": ex, _ = exclude_batch(N, lo, hi)
        else: ex = r_exclude(N, lo, hi)[0]
        direct += int(ex.sum()); R = np.where(~ex)[0]
        for lev, cap in ((12, 4096), (16, 1 << 16), (20, 1 << 20)):
            if len(R) == 0: break
            okm = sp_fn(N, lo[R], hi[R], levels=lev, cap=cap); split[lev] += int(okm.sum()); R = R[~okm]
        left += I[R].tolist()
    return len(idx), direct, split, left

def reps(g):
    N = len(g); res = []
    for seq in (g, g[::-1]):
        for s in range(N): res.append(np.roll(seq, -s)[:-1])
    return res

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, required=True); ap.add_argument("--kind", required=True, choices=["solver", "reader"])
    ap.add_argument("--ledger", required=True); ap.add_argument("--roots", required=True); ap.add_argument("--workdir", required=True); ap.add_argument("--out")
    A = ap.parse_args(); N = A.n; m = N-1; t0 = time.time(); bad = 0
    os.makedirs(A.workdir, exist_ok=True)
    say(f"chat streaming ledger recheck N={N} kind={A.kind}; numpy {np.__version__}; python {sys.version.split()[0]}; THA {THA:.10f}")
    n, par, st, LO, HI, bad_id = load(A.ledger, m, A.workdir)
    counts = {SNAME[s]: int(np.sum(np.asarray(st) == s)) for s in range(5) if np.any(np.asarray(st) == s)}
    say(f"  loaded {n} records ({time.time()-t0:.0f}s); statuses {counts}; duplicate/missing/out-of-range ids {bad_id}")
    bad += bad_id > 0
    ok, msgs, nroots, shr, infl = tree_check(n, par, st, LO, HI)
    say(f"[1] tree: one root {nroots == 1}, complete and children are midpoint halves {ok}, shrunk children {shr}, inflated certified children {infl}"
        + ("" if ok else " | " + "; ".join(msgs)) + f" ({time.time()-t0:.0f}s)")
    bad += not ok
    tot, direct, split, left = exclusion(A.kind, N, st, LO, HI)
    say(f"[2] excluded leaves {tot}: re-excluded directly {direct}, by own bisection 12 levels {split[12]}, 16 levels {split[16]}, 20 levels {split[20]}, "
        f"not confirmed {len(left)}" + (f" ids e.g. {left[:20]}" if left else "") + f" ({time.time()-t0:.0f}s)")
    bad += len(left)
    # roots
    p = np.asarray(par); nonroot = np.where(p != -1)[0]; o = np.argsort(p[nonroot], kind="stable")
    ch = nonroot[o]; pv = p[nonroot][o]; start = np.searchsorted(pv, np.arange(n)); end = np.searchsorted(pv, np.arange(n), side="right")
    del o, pv
    def locate(x, tol=1e-12):
        res = []; leaves = []; stack = list(np.where(p == -1)[0])
        while stack:
            nid = stack.pop()
            if not np.all((LO[nid]-tol <= x) & (x <= HI[nid]+tol)): continue
            if st[nid] != STAT["bisected"]: res.append(SNAME[int(st[nid])]); leaves.append(int(nid)); continue
            kids = ch[start[nid]:end[nid]]
            hit = [c for c in kids if np.all((LO[c]-tol <= x) & (x <= HI[c]+tol))]
            if not hit: res.append("REMOVED")
            stack += hit
        return res, leaves
    R = json.load(open(A.roots))[str(N)]; met = set(); in_undec = 0
    from collections import Counter
    for k, c in enumerate(R):
        g = np.array(c["gaps_rad"]); tags = Counter()
        for q in reps(g):
            x = np.array(q) if A.kind == "solver" else np.cumsum(q)
            t, lv = locate(x)
            for u in t: tags[u] += 1
            met.update(lv)
        in_undec += tags.get("undecided", 0)
        say(f"[3] auditor root #{k} (max gap {max(c['gaps_deg_canon']):.4f} deg): leaves met {dict(tags)}")
        bad += any(t not in ("certified", "undecided") for t in tags) + (not tags)
    cert = np.where(np.asarray(st) == STAT["certified"])[0]
    lonely = [int(c) for c in cert if int(c) not in met]
    say(f"[3] certified leaves {len(cert)}, containing none of the auditor's roots {len(lonely)}"
        + (f" ids {lonely[:20]}; first box lo {np.asarray(LO[lonely[0]]).tolist()} hi {np.asarray(HI[lonely[0]]).tolist()}" if lonely else ""))
    bad += len(lonely)
    u = np.where(np.asarray(st) == STAT["undecided"])[0]
    if len(u):
        r0 = int(np.where(p == -1)[0][0]); v0 = np.prod(np.asarray(HI[r0]) - np.asarray(LO[r0])); vol = 0.0
        for s in range(0, len(u), 2_000_000):
            U = u[s:s+2_000_000]; vol += float(np.prod(np.asarray(HI[U]) - np.asarray(LO[U]), axis=1).sum())
        say(f"[4] undecided leaves {len(u)}, volume fraction of the root box {vol/v0:.3e}, auditor-root representations inside them {in_undec}")
    else:
        say("[4] undecided leaves 0")
    say(f"\nproblems: {bad}   (seconds {time.time()-t0:.0f})   [a root inside an undecided leaf is not counted as a problem]")
    if A.out: open(A.out, "w").write("\n".join(out_lines) + "\n")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
