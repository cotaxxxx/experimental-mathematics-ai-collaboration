"""chat audit: deeper re-exclusion of the 224 reader leaves not confirmed by muse_reader_exclusion_recheck.py.
Uses the SAME auditor functions (constraint / natural / Krawczyk with feasible midpoint), loaded from that file,
with a deeper own bisection (widest edge) than the 12 levels / 4096 boxes used on the research PC.
Also records, per leaf, which of the auditor's tests fails at the leaf itself (diagnosis)."""
import importlib.util, json, sys, time
import numpy as np
spec = importlib.util.spec_from_file_location("rx", sys.argv[1]); rx = importlib.util.module_from_spec(spec)
sys.argv_saved = sys.argv; spec.loader.exec_module(rx)
R = [json.loads(l) for l in open(sys.argv[2])]
N = 7; lo = np.array([r["lo"] for r in R]); hi = np.array([r["hi"] for r in R]); ids = [r["id"] for r in R]
t0 = time.time()
# diagnosis at the leaf: how far is the natural F-range from excluding, and does Krawczyk even run (feasible midpoint)?
feas, L, U = rx.propagate(N, lo, hi)
Lx, Ux = L[:, 1:N], U[:, 1:N]; x = (Lx+Ux)/2
al = np.concatenate([np.zeros((len(x), 1)), x, np.full((len(x), 1), 2*np.pi)], 1)
mid_ok = np.all(np.diff(al, axis=1) >= 2*np.pi/(3*N), axis=1)
print("leaves", len(R), "| propagated box feasible", int(feas.sum()), "| feasible midpoint", int(mid_ok.sum()))
for levels, cap in ((16, 1 << 16), (20, 1 << 20)):
    ok = rx.split_confirm(N, lo, hi, levels=levels, cap=cap)
    print(f"own bisection up to {levels} levels / {cap} boxes per leaf: tried {len(ok)}, confirmed {int(ok.sum())}"
          + (f" (ids passed on: {[i for i, k in zip(ids, ok) if not k]})" if not ok.all() else "") + f"  ({time.time()-t0:.0f}s)")
    lo, hi = lo[~ok], hi[~ok]; ids = [i for i, k in zip(ids, ok) if not k]
    if not ids: break
print("not confirmed after all passes:", len(ids), ids)
