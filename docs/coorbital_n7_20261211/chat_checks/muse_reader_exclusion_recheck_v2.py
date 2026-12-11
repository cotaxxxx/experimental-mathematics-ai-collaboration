"""v2 = v1 (muse_reader_exclusion_recheck.py, run on the research PC at c5b1371) plus --dump: writes every
not-confirmed leaf (full ledger record) to a jsonl file. The checks themselves are unchanged.

chat audit: re-exclusion of every excluded leaf of Muse's READER ledger (angle variables alpha_1..alpha_{N-1},
alpha_0 = 0, satellites ordered, all gaps >= delta = 2pi/(3N)). Written by the auditor (Claude) because in the N=7
production run the reader (not the solver) covered the domain, so the reader's exclusions carry the count.
Own code only; imports nothing from the bundle and runs none of its code. NumPy only. Floating point with margins:
NOT a proof.

For each 'excluded' / 'excluded_constraint' leaf of the reader ledger the auditor tries, in order:
  (a) constraint: no point of the box has all gaps >= delta (forward/backward propagation);
  (b) natural interval form of all N equations on the propagated box (pair differences from the box, intersected with
      the arc bounds k*delta <= d <= 2pi - (N-k)*delta);
  (c) own Krawczyk in angle variables (equations i = 1..N-1) with a FEASIBLE midpoint of the propagated box (the
      feasible part of a box is convex, so the mean-value step stays inside it), up to 4 contractions;
  (d) own bisection (widest edge) up to 12 levels / 4096 boxes per leaf, each piece by (a)-(c).
Leaves not confirmed are listed by id. The tree and root checks are in muse_n7_ledger_recheck.py.

usage: python3 -I muse_reader_exclusion_recheck.py --n 7 --reader <ledger.jsonl> [--out report.txt]
"""
import argparse, json, sys, time
import numpy as np

PI = np.pi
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
THA = (lo_+hi_)/2
assert abs(THA - 1.8910822898) < 1e-9
def padv(a, b):
    e = 1e-9*(1+np.maximum(np.abs(a), np.abs(b))); return a-e, b+e
def frange_v(a, b):
    fa, fb = f(a), f(b); lo = np.minimum(fa, fb); hi = np.maximum(fa, fb)
    for t in (THA, 2*PI-THA):
        ins = (a < t) & (t < b); ft = f(t)
        lo = np.where(ins, np.minimum(lo, ft), lo); hi = np.where(ins, np.maximum(hi, ft), hi)
    return padv(lo, hi)
def fprange_v(a, b):
    fa, fb = fp(a), fp(b); lo = np.minimum(fa, fb); hi = np.maximum(fa, fb)
    ins = (a < PI) & (PI < b); lo = np.where(ins, np.minimum(lo, -7/8), lo)
    return padv(lo, hi)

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

def pair_ranges(N, L, U):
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

def natural(N, lo, hi):
    feas, L, U = propagate(N, lo, hi)
    f2, a, b = pair_ranges(N, L, U); ok = feas & f2
    ex_c = ~ok
    Fl = np.zeros((lo.shape[0], N)); Fh = np.zeros((lo.shape[0], N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            u, v = frange_v(np.where(ok, a[:, i, j], 1.0), np.where(ok, b[:, i, j], 1.0)); Fl[:, i] += u; Fh[:, i] += v
    ex_n = ok & np.any((Fl > 0) | (Fh < 0), axis=1)
    return ex_c, ex_n

def krawczyk(N, lo, hi, iters=4):
    m = N-1; dl = 2*PI/(3*N); B = lo.shape[0]
    lo = lo.copy(); hi = hi.copy(); ex = np.zeros(B, bool); alive = np.ones(B, bool)
    for _ in range(iters):
        idx = np.where(alive & ~ex)[0]
        if len(idx) == 0: break
        feas, L, U = propagate(N, lo[idx], hi[idx])
        f2, a, b = pair_ranges(N, L, U); feas &= f2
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

def exclude(N, lo, hi):
    ex_c, ex_n = natural(N, lo, hi); ex = ex_c | ex_n
    kr = np.zeros(len(lo), bool); rest = np.where(~ex)[0]
    if len(rest): kr[rest] = krawczyk(N, lo[rest], hi[rest])
    return ex | kr, ex_c, ex_n, kr

def split_confirm(N, lo, hi, levels=12, cap=4096):
    n = lo.shape[0]; failed = np.zeros(n, bool); used = np.zeros(n, np.int64)
    L, H, org = lo.copy(), hi.copy(), np.arange(n); d = 0
    while len(org):
        used += np.bincount(org, minlength=n); failed |= used > cap
        ex = exclude(N, L, H)[0]; keep = ~ex & ~failed[org]
        if d >= levels: failed[np.unique(org[keep])] = True; break
        L, H, org = L[keep], H[keep], org[keep]
        if len(org) == 0: break
        k = np.argmax(H - L, axis=1); r = np.arange(len(org)); mid = (L[r, k] + H[r, k])/2
        L1, H1 = L.copy(), H.copy(); H1[r, k] = mid; L2, H2 = L.copy(), H.copy(); L2[r, k] = mid
        L, H, org = np.concatenate([L1, L2]), np.concatenate([H1, H2]), np.concatenate([org, org]); d += 1
    return ~failed

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, required=True); ap.add_argument("--reader", required=True)
    ap.add_argument("--out"); ap.add_argument("--dump"); ap.add_argument("--chunk", type=int, default=200000); A = ap.parse_args()
    N = A.n; m = N-1; t0 = time.time()
    say(f"chat reader exclusion recheck N={N}; numpy {np.__version__}; python {sys.version.split()[0]}; THA {THA:.10f}")
    ids = []; LO = []; HI = []; total = 0; cnt = {}; keep_line = {}
    with open(A.reader) as fh:
        for line in fh:
            r = json.loads(line); total += 1; cnt[r["status"]] = cnt.get(r["status"], 0) + 1
            if r["status"] in ("excluded", "excluded_constraint"):
                ids.append(r["id"]); LO.append(r["lo"]); HI.append(r["hi"])
                if A.dump: pass
    ids = np.array(ids, np.int64); LO = np.array(LO, float).reshape(-1, m); HI = np.array(HI, float).reshape(-1, m)
    say(f"  records {total}, statuses {cnt}, excluded leaves to recheck {len(ids)} ({time.time()-t0:.0f}s)")
    nc = nn = nk = ns = 0; left = []
    for s in range(0, len(ids), A.chunk):
        lo, hi = LO[s:s+A.chunk], HI[s:s+A.chunk]
        ex, c, n_, k = exclude(N, lo, hi)
        nc += int(c.sum()); nn += int((n_ & ~c).sum()); nk += int(k.sum())
        R = np.where(~ex)[0]
        if len(R):
            ok = split_confirm(N, lo[R], hi[R]); ns += int(ok.sum()); left += ids[s:s+A.chunk][R[~ok]].tolist()
    say(f"[2r] N={N} reader excluded leaves {len(ids)}: constraint {nc}, natural {nn}, Krawczyk (feasible midpoint) {nk}, "
        f"own bisection {ns}, not confirmed {len(left)}" + (f" ids e.g. {left[:20]}" if left else ""))
    say(f"\nproblems: {len(left)}   (seconds {time.time()-t0:.0f})")
    if A.out: open(A.out, "w").write("\n".join(out_lines) + "\n")
    if A.dump:
        want = set(left)
        with open(A.reader) as fh, open(A.dump, "w") as g:
            for line in fh:
                r = json.loads(line)
                if r["id"] in want: g.write(line if line.endswith("\n") else line + "\n")
        say(f"  dumped {len(want)} not-confirmed leaves to {A.dump}")
    return 0 if not left else 1

if __name__ == "__main__":
    sys.exit(main())
