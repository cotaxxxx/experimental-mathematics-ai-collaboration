r"""chat audit: CUT-AWAY re-check for Muse's coorbital check ledgers (gap variables 'solver' or angle variables 'reader').
Answers the independent reviewer's point (2026-12-12): the recorded child box C of a bisected node may be smaller than the
midpoint half H of its parent (constraint tightening and up to 6 Krawczyk contractions, with later centres not checked
for feasibility). Covering then needs  Z(F) ∩ (H \ C) ∩ P = ∅  for every child, which the tree check does not show.
This script shows it directly, without reproducing the maker's contraction steps:
  for every non-root node, H = the half of the parent's recorded box that the child sits in (the coordinate/half is
  chosen as the one containing the child or, for an inflated certified child, the complement of its sibling's half);
  H \ (C ∩ H) is split into at most 2(N-1) slabs; every slab is excluded by the auditor's own evaluation
  (constraint / natural form / Krawczyk with a FEASIBLE midpoint / own bisection 12 -> 16 -> 20 levels).
  The root's recorded box is compared with the declared starting domain (slabs again if it is smaller).
  A slab that cannot be excluded because a zero lies on (or very near) its face with the kept child C is handled by
  the auditor's own Krawczyk on the hull U of the piece and the nearby part of a KEPT box E (the child C itself, or one
  of the 4 nearest certified leaves, for zeros on a face shared with a sibling or neighbour): if K(U) is strictly
  inside U and inside C, the only zero in U lies in C; or, for a certified leaf E re-certified by the auditor, U is the
  hull of the piece and E widened by a small margin and has a unique zero, which is E's zero and stays in the cover
  (pieces bisected up to 60 levels, 65,536 pieces per slab).
  A certified leaf whose direct re-certification fails is re-certified through a small sub-box around a Newton point
  (auditor-certified) plus a zero-free remainder (same slab method).
  Each certified leaf: the auditor's own Krawczyk (feasible midpoint, strict inclusion, K inside the feasible set)
  on the recorded box, to check existence and uniqueness there.
Own code only (functions copied verbatim from the auditor's earlier scripts). NumPy only. NOT a proof.
usage: python3 -I muse_cutaway_recheck.py --n 7 --kind reader --ledger <ledger.jsonl[.gz]> --workdir <dir> [--out f]"""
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



# ---------------- load ----------------
def load(path, m, workdir):
    n = 0; maxid = -1
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as fh:
        for line in fh:
            n += 1
    par = np.lib.format.open_memmap(os.path.join(workdir, "par.npy"), "w+", np.int64, (n,))
    st = np.lib.format.open_memmap(os.path.join(workdir, "st.npy"), "w+", np.int8, (n,))
    LO = np.lib.format.open_memmap(os.path.join(workdir, "lo.npy"), "w+", np.float64, (n, m))
    HI = np.lib.format.open_memmap(os.path.join(workdir, "hi.npy"), "w+", np.float64, (n, m))
    seen = np.zeros(n, bool); bad_id = 0
    st[:] = -1
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as fh:
        for line in fh:
            r = json.loads(line); i = r["id"]
            if i < 0 or i >= n or seen[i]: bad_id += 1; continue
            seen[i] = True; par[i] = r["parent"]; st[i] = STAT[r["status"]]; LO[i] = r["lo"]; HI[i] = r["hi"]
    return n, par, st, LO, HI, bad_id + int((~seen).sum())


def slabs_of(H_lo, H_hi, C_lo, C_hi):
    """H minus (C ∩ H) as at most 2m boxes (vectorised over rows); returns lo, hi, row index."""
    Cl = np.clip(C_lo, H_lo, H_hi); Ch = np.clip(C_hi, H_lo, H_hi)
    curL, curH = H_lo.copy(), H_hi.copy(); L = []; Hh = []; R = []
    rows = np.arange(len(H_lo)); m = H_lo.shape[1]; tol = 1e-15
    for d in range(m):
        below = Cl[:, d] > curL[:, d] + tol
        if below.any():
            a, b = curL[below].copy(), curH[below].copy(); b[:, d] = Cl[below, d]; L.append(a); Hh.append(b); R.append(rows[below])
        above = Ch[:, d] < curH[:, d] - tol
        if above.any():
            a, b = curL[above].copy(), curH[above].copy(); a[:, d] = Ch[above, d]; L.append(a); Hh.append(b); R.append(rows[above])
        curL[:, d] = Cl[:, d]; curH[:, d] = Ch[:, d]
    if not L: return np.zeros((0, m)), np.zeros((0, m)), np.zeros(0, np.int64)
    return np.concatenate(L), np.concatenate(Hh), np.concatenate(R)

def own_exclude(kind, N, lo, hi):
    if kind == "solver": return exclude_batch(N, lo, hi)[0]
    return r_exclude(N, lo, hi)[0]

def confirm(kind, N, lo, hi, clo=None, chi=None):
    ex = own_exclude(kind, N, lo, hi); R = np.where(~ex)[0]; stats = {"direct": int(ex.sum()), 12: 0, "hull": 0}
    sp = split_confirm if kind == "solver" else r_split_confirm
    if len(R):
        ok = sp(N, lo[R], hi[R], levels=12, cap=4096); stats[12] += int(ok.sum()); R = R[~ok]
    if len(R) and clo is not None:
        okh = np.array([settle_leftover(kind, N, lo[i], hi[i], clo[i], chi[i]) for i in R], bool)
        stats["hull"] += int(okh.sum()); R = R[~okh]
    return stats, R

def declared_root(kind, N):
    dl = 2*PI/(3*N); m = N-1
    if kind == "solver": return np.full(m, dl), np.full(m, 2*PI-(N-1)*dl)
    return np.array([k*dl for k in range(1, N)]), np.array([2*PI-(N-k)*dl for k in range(1, N)])

def own_certify_K(kind, N, lo, hi):
    """auditor's Krawczyk on a certified box: feasible midpoint, K strictly inside the box -> unique zero in box∩P.
    angle variables only use the reader functions; gap variables the solver functions. Returns True/False."""
    m = N-1; dl = 2*PI/(3*N)
    if kind == "solver":
        feas, a, b = pair_ranges_v(N, lo[None], hi[None])
        x = (lo+hi)/2
        if not feas[0] or np.any(x < dl) or x.sum() > 2*PI-dl: return False, None, None
        ang = np.concatenate([[0.0], np.cumsum(x)])
        coef = lambda i, j, t: (1 if j > t else 0) - (1 if i > t else 0)
    else:
        feasP, L, U = propagate(N, lo[None], hi[None]); f2, a, b = r_pair_ranges(N, L, U)
        x = (lo+hi)/2; al = np.concatenate([[0.0], x, [2*PI]])
        if not (feasP[0] and f2[0]) or np.any(np.diff(al) < dl): return False, None, None
        ang = np.concatenate([[0.0], x])
        coef = lambda i, j, t: (1 if j == t+1 else 0) - (1 if i == t+1 else 0)
    Fx = np.zeros(m); Jx = np.zeros((m, m)); Jl = np.zeros((m, m)); Jh = np.zeros((m, m))
    for r, i in enumerate(range(1, N)):
        for j in range(N):
            if j == i: continue
            d = np.mod(ang[j]-ang[i], 2*PI); Fx[r] += f(d); p = fp(d)
            pl, ph = fprange_v(a[0, i, j], b[0, i, j])
            for t in range(m):
                c = coef(i, j, t)
                if c == 0: continue
                Jx[r, t] += c*p
                if c > 0: Jl[r, t] += pl; Jh[r, t] += ph
                else: Jl[r, t] -= ph; Jh[r, t] -= pl
    try: Y = np.linalg.inv(Jx)
    except np.linalg.LinAlgError: return False, None, None
    K = x - Y @ Fx; Kl = K - 1e-9*(1+np.abs(K)); Kh = K + 1e-9*(1+np.abs(K))
    Yp, Yn = np.maximum(Y, 0), np.minimum(Y, 0); prl = Yp@Jl + Yn@Jh; prh = Yp@Jh + Yn@Jl
    ml, mh = np.eye(m)-prh, np.eye(m)-prl; w0, w1 = lo-x, hi-x
    P = np.stack([ml*w0, ml*w1, mh*w0, mh*w1]); Kl = Kl + P.min(0).sum(1); Kh = Kh + P.max(0).sum(1)
    inside = np.all(Kl > lo) and np.all(Kh < hi)
    if kind == "solver":
        feasK = np.all(Kl >= dl) and Kh.sum() <= 2*PI - dl
    else:
        feasK = Kl[0] >= dl and Kh[-1] <= 2*PI - dl and all(Kl[k+1] - Kh[k] >= dl for k in range(m-1))
    return bool(inside and feasK), Kl, Kh


# ---------------- mpmath interval Krawczyk for small boxes (leftovers and certified leaves) ----------------
from mpmath import mp, iv, mpf, matrix as mpmatrix
mp.dps = 40; iv.dps = 40
def _alpha_forms(kind, N):
    """alpha_j as linear forms in the variables x_1..x_{N-1}: list of coefficient tuples, alpha_0 = 0."""
    m = N-1; forms = [tuple([0]*m)]
    for j in range(1, N):
        forms.append(tuple(1 if (t < j if kind == "solver" else t == j-1) else 0 for t in range(m)))
    return forms
def _ivf(d):
    s = iv.sin(d/2); return iv.sin(d) - iv.cos(d/2)/(4*s**2)
def _ivfp(d):
    s = iv.sin(d/2); return iv.cos(d) + 1/(4*s**3) - 1/(8*s)
def own_certify_iv(kind, N, lo, hi):
    """Krawczyk with mpmath intervals on U=[lo,hi]: returns (ok, Kl, Kh); ok = K strictly inside U and K feasible."""
    m = N-1; forms = _alpha_forms(kind, N); dl = 2*PI/(3*N)
    U = [iv.mpf([mpf(float(a)), mpf(float(b))]) for a, b in zip(lo, hi)]
    xm = [mpf(float(a) + float(b))/2 for a, b in zip(lo, hi)]
    al_U = [sum((c*u for c, u in zip(fm, U)), iv.mpf(0)) for fm in forms]
    al_x = [sum((c*iv.mpf(v) for c, v in zip(fm, xm)), iv.mpf(0)) for fm in forms]
    twopi = 2*iv.pi
    Fx = []; J = [[iv.mpf(0)]*m for _ in range(m)]; Jm = [[0.0]*m for _ in range(m)]
    for r, i in enumerate(range(1, N)):
        acc = iv.mpf(0)
        for j in range(N):
            if j == i: continue
            dx = al_x[j] - al_x[i]; dU = al_U[j] - al_U[i]
            if float(dU.b) <= 0: dx += twopi; dU += twopi
            if float(dU.a) <= 0 or float(dU.b) >= 2*PI: return False, None, None
            acc += _ivf(dx); g = _ivfp(dU); gm = _ivfp(dx)
            for t in range(m):
                c = forms[j][t] - forms[i][t]
                if c: J[r][t] += c*g; Jm[r][t] += c*float(gm.mid)
        Fx.append(acc)
    try: Y = np.linalg.inv(np.array(Jm))
    except np.linalg.LinAlgError: return False, None, None
    K = []
    for r in range(m):
        v = iv.mpf(xm[r])
        for t in range(m): v -= iv.mpf(float(Y[r, t])) * Fx[t]
        for t in range(m):
            e = iv.mpf(1 if r == t else 0)
            for q in range(m): e -= iv.mpf(float(Y[r, q])) * J[q][t]
            v += e * (U[t] - xm[t])
        K.append(v)
    Kl = np.array([float(k.a) for k in K]); Kh = np.array([float(k.b) for k in K])
    inside = all(k.a > u.a and k.b < u.b for k, u in zip(K, U))
    if kind == "solver":
        feasK = np.all(Kl >= dl) and Kh.sum() <= 2*PI - dl
    else:
        feasK = Kl[0] >= dl and Kh[-1] <= 2*PI - dl and all(Kl[k+1] - Kh[k] >= dl for k in range(m-1))
    return bool(inside and feasK), Kl, Kh

def own_certify(kind, N, lo, hi):
    return own_certify_K(kind, N, lo, hi)[0] or own_certify_iv(kind, N, lo, hi)[0]

def _F_vars(kind, N, x):
    a = np.concatenate([[0.0], np.cumsum(x) if kind == "solver" else x])
    return np.array([sum(f(np.mod(a[j]-a[i], 2*PI)) for j in range(N) if j != i) for i in range(1, N)])
def recertify_by_subbox(kind, N, lo, hi):
    """certified leaf E=[lo,hi] whose direct re-certification failed: Newton from the centre (float), a sub-box of
    radius 1e-7 around the point, re-certified by the auditor and inside E; then E minus the sub-box is shown zero-free
    (exclusion, or widened hull with the sub-box). Returns (ok, sub_lo, sub_hi)."""
    x = (lo + hi) / 2; m = len(x)
    for _ in range(30):
        Fv = _F_vars(kind, N, x); J = np.zeros((m, m)); h = 1e-8
        for t in range(m):
            e = np.zeros(m); e[t] = h; J[:, t] = (_F_vars(kind, N, x+e) - _F_vars(kind, N, x-e)) / (2*h)
        try: x = x - np.linalg.solve(J, Fv)
        except np.linalg.LinAlgError: return False, None, None
    if not (np.all(x >= lo) and np.all(x <= hi)): return False, None, None
    slo = np.maximum(lo, x - 1e-7); shi = np.minimum(hi, x + 1e-7)
    if not own_certify(kind, N, slo, shi): return False, None, None
    sl, sh, _ = slabs_of(lo[None], hi[None], slo[None], shi[None])
    for a, b in zip(sl, sh):
        if not settle_leftover(kind, N, a, b, slo, shi, extra=[(slo, shi)]): return False, None, None
    return True, slo, shi


def hull_settles(kind, N, plo, phi, clo, chi):
    """piece [plo,phi] adjacent to kept box C: unique zero in U = hull(piece, C near piece) and it lies in C."""
    w = phi - plo
    nl = np.maximum(clo, plo - w); nh = np.minimum(chi, phi + w)
    if np.any(nl > nh): return False
    U_lo = np.minimum(plo, nl); U_hi = np.maximum(phi, nh)
    ok, Kl, Kh = own_certify_K(kind, N, U_lo, U_hi)
    if not ok: ok, Kl, Kh = own_certify_iv(kind, N, U_lo, U_hi)
    return bool(ok and np.all(Kl >= clo) and np.all(Kh <= chi))

CERT_BOXES = []   # (lo, hi) of the certified leaves that the auditor re-certified itself (kept boxes), filled in main()
def hull_unique_with_certified(kind, N, plo, phi, elo, ehi):
    """E is a kept, auditor-re-certified leaf (one zero in E). U = hull(piece, E) widened by a small margin.
    If U has a unique zero (auditor's Krawczyk), the zero in the piece, if any, is E's zero, which stays in the cover."""
    w = np.maximum(phi - plo, ehi - elo); mg = np.maximum(1e-9, 0.01 * np.max(w))
    U_lo = np.minimum(plo, elo) - mg; U_hi = np.maximum(phi, ehi) + mg
    ok, Kl, Kh = own_certify_K(kind, N, U_lo, U_hi)
    if not ok: ok, Kl, Kh = own_certify_iv(kind, N, U_lo, U_hi)
    return bool(ok)
def settle_leftover(kind, N, slo, shi, clo, chi, levels=60, cap=1 << 16, extra=None):
    stack = [(slo, shi, 0)]; used = 0
    while stack:
        lo, hi, d = stack.pop(); used += 1
        if used > cap: return False
        if own_exclude(kind, N, lo[None], hi[None])[0]: continue
        if hull_settles(kind, N, lo, hi, clo, chi): continue
        # the zero may be kept elsewhere (a face shared with the sibling or a neighbour): try the nearest certified leaves
        c = (lo + hi) / 2
        near = (extra or []) + sorted(CERT_BOXES, key=lambda b: float(np.max(np.abs((b[0] + b[1]) / 2 - c))))[:4]
        if any(hull_unique_with_certified(kind, N, lo, hi, b[0], b[1]) for b in near): continue
        if d >= levels: return False
        k = int(np.argmax(hi - lo)); mid = (lo[k] + hi[k]) / 2
        a_hi = hi.copy(); a_hi[k] = mid; b_lo = lo.copy(); b_lo[k] = mid
        stack += [(lo, a_hi, d+1), (b_lo, hi, d+1)]
    return True

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, required=True); ap.add_argument("--kind", required=True, choices=["solver", "reader"])
    ap.add_argument("--ledger", required=True); ap.add_argument("--workdir", required=True); ap.add_argument("--out"); ap.add_argument("--chunk", type=int, default=200000)
    A = ap.parse_args(); N = A.n; m = N-1; t0 = time.time(); bad = 0; os.makedirs(A.workdir, exist_ok=True)
    say(f"chat cut-away recheck N={N} kind={A.kind}; numpy {np.__version__}; python {sys.version.split()[0]}; THA {THA:.10f}")
    n, par, st, LO, HI, bad_id = load(A.ledger, m, A.workdir)
    say(f"  loaded {n} records ({time.time()-t0:.0f}s); bad ids {bad_id}"); bad += bad_id > 0
    p = np.asarray(par); stv = np.asarray(st)
    # root vs declared domain
    r0 = int(np.where(p == -1)[0][0]); dlo, dhi = declared_root(A.kind, N)
    sl, sh, _ = slabs_of(dlo[None], dhi[None], np.asarray(LO[r0])[None], np.asarray(HI[r0])[None])
    rs, rleft = confirm(A.kind, N, sl, sh) if len(sl) else ({"direct": 0}, [])
    say(f"[A] root: recorded box equals the declared domain {len(sl) == 0}; cut-away slabs {len(sl)}, not confirmed {len(rleft)}"); bad += len(rleft)
    certs = np.where(stv == STAT["certified"])[0]
    own_ok = [bool(own_certify(A.kind, N, np.asarray(LO[c]), np.asarray(HI[c]))) for c in certs]
    CERT_BOXES.extend((np.asarray(LO[c]).copy(), np.asarray(HI[c]).copy()) for c, o in zip(certs, own_ok) if o)
    sub_ok = 0
    for i, c in enumerate(certs):
        if own_ok[i]: continue
        ok, slo, shi = recertify_by_subbox(A.kind, N, np.asarray(LO[c]).copy(), np.asarray(HI[c]).copy())
        if ok: CERT_BOXES.append((slo, shi)); own_ok[i] = True; sub_ok += 1
    # children pairs
    nonroot = np.where(p != -1)[0]; o = np.argsort(p[nonroot], kind="stable"); ch = nonroot[o]; pp = p[nonroot][o]
    c1all, c2all, Pall = ch[0::2], ch[1::2], pp[0::2]; del ch, pp, o
    tot_children = 0; shrunk = 0; nslab = 0; stats = {"direct": 0, 12: 0, "hull": 0}; left = []; nofit = 0
    tol = 1e-12
    for s in range(0, len(Pall), A.chunk):
        P = Pall[s:s+A.chunk]; c1 = c1all[s:s+A.chunk]; c2 = c2all[s:s+A.chunk]
        LP, HP = np.asarray(LO[P]), np.asarray(HI[P])
        A1l, A1h, A2l, A2h = np.asarray(LO[c1]), np.asarray(HI[c1]), np.asarray(LO[c2]), np.asarray(HI[c2])
        s1, s2 = stv[c1] == STAT["certified"], stv[c2] == STAT["certified"]
        H1l = np.zeros_like(LP); H1h = np.zeros_like(LP); H2l = np.zeros_like(LP); H2h = np.zeros_like(LP); found = np.zeros(len(P), bool)
        ins = lambda l, h, L, H: np.all((L - tol <= l) & (h <= H + tol), axis=1)
        for k in range(m):
            mid = (LP[:, k] + HP[:, k]) / 2
            La, Ha = LP.copy(), HP.copy(); Ha[:, k] = mid; Lb, Hb = LP.copy(), HP.copy(); Lb[:, k] = mid
            for swap in (False, True):
                (X1l, X1h, X2l, X2h) = (Lb, Hb, La, Ha) if swap else (La, Ha, Lb, Hb)
                i1 = ins(A1l, A1h, X1l, X1h); i2 = ins(A2l, A2h, X2l, X2h)
                hit = ~found & (i1 | s1) & (i2 | s2) & (i1 | i2)
                H1l[hit], H1h[hit], H2l[hit], H2h[hit] = X1l[hit], X1h[hit], X2l[hit], X2h[hit]; found |= hit
        nofit += int((~found).sum())
        for (Hl, Hh_, Cl, Chh, ids) in ((H1l, H1h, A1l, A1h, c1), (H2l, H2h, A2l, A2h, c2)):
            Hl, Hh_, Cl, Chh, ids = Hl[found], Hh_[found], Cl[found], Chh[found], ids[found]
            tot_children += len(ids)
            sl, sh, row = slabs_of(Hl, Hh_, Cl, Chh)
            shrunk += len(np.unique(row)); nslab += len(sl)
            if len(sl):
                st_, R = confirm(A.kind, N, sl, sh, Cl[row], Chh[row])
                for kk in stats: stats[kk] += st_[kk]
                left += np.unique(ids[row[R]]).tolist()
    say(f"[B] children {tot_children} (pairs without a consistent half {nofit}); children whose box is smaller than their half {shrunk}; "
        f"cut-away slabs {nslab}: excluded directly {stats['direct']}, own bisection 12 levels {stats[12]}, hull with the kept child, or widened hull with a nearby re-certified leaf (zero on a face or corner) {stats['hull']}; "
        f"children with an unconfirmed slab {len(left)}" + (f" e.g. {left[:20]}" if left else "") + f" ({time.time()-t0:.0f}s)")
    bad += nofit + len(left)
    cert = certs; okc = sum(own_ok)
    say(f"[C] certified leaves {len(cert)}: auditor's own Krawczyk (feasible midpoint, strict inclusion, K feasible) succeeds on {okc} (float with margins, then mpmath intervals; {sub_ok} of them via a certified sub-box and a zero-free remainder)")
    say(f"\nproblems: {bad}   (seconds {time.time()-t0:.0f})   [C failures are reported, not counted as problems]")
    if A.out: open(A.out, "w").write("\n".join(out_lines) + "\n")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
