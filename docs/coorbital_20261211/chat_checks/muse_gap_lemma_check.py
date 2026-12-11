"""chat audit of Muse's gap lemma (DERIVATION.md section 2): every gap >= 2*pi/(3N). Floating point, NOT a proof.
 A. the key inequality on random configurations (not solutions): with the minimal gap theta at (i, i+1),
      2 f(theta) + sum_j [f(beta_j + theta) - f(beta_j)]  <=  2 f(min(N theta/2, theta_a))      (corrected form)
    and how often Muse's uncorrected right-hand side 2 f(N theta/2) is violated.
 B. the minimal gap of every numerically found class for N = 3..9 against 2*pi/(3N)."""
import numpy as np
from scipy.optimize import root, brentq
def f(t): t = np.mod(t, 2*np.pi); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
def fp(t): s = np.sin(t/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
tha = brentq(fp, 1.0, 3.0)
print(f"theta_a = {tha:.6f} rad ({np.degrees(tha):.3f} deg)")
rng = np.random.default_rng(1)
for N in (4, 6, 8):
    viol_c = viol_u = tested = 0; worst = -1e9
    for _ in range(200000):
        g = rng.dirichlet(np.full(N, rng.uniform(0.3, 5.0)))*2*np.pi
        if g.min() < 1e-3: continue
        k = int(np.argmin(g)); th = g[k]
        a = np.concatenate(([0.0], np.cumsum(g)[:-1]))      # satellite k at a[k], k+1 at a[k]+th
        i, i1 = k, (k+1) % N
        lhs = 2*f(th) + sum(f(a[j]-a[i1]+th) - f(a[j]-a[i1]) for j in range(N) if j not in (i, i1))
        m = N*th/2
        tested += 1
        if lhs > 2*f(min(m, tha)) + 1e-9: viol_c += 1
        if m <= np.pi and lhs > 2*f(m) + 1e-9: viol_u += 1
        worst = max(worst, lhs - 2*f(min(m, tha)))
    print(f"A. N={N}: tested {tested}, corrected bound violated {viol_c}, uncorrected bound violated {viol_u}, max(lhs - corrected rhs) = {worst:.3e}")
def F(x, N):
    a = np.concatenate(([0.0], x)); return np.array([sum(f(a[j]-a[i]) for j in range(N) if j != i) for i in range(1, N)])
for N in range(3, 10):
    found = {}
    rng = np.random.default_rng(N)
    for _ in range(6000):
        r = root(F, np.sort(rng.uniform(0.05, 2*np.pi-0.05, N-1)), args=(N,), method="hybr", tol=1e-13)
        if np.max(np.abs(F(r.x, N))) > 1e-10: continue
        a = np.sort(np.mod(np.concatenate(([0.0], r.x)), 2*np.pi)); gg = np.diff(np.concatenate((a, [a[0]+2*np.pi])))
        if gg.min() < 1e-4: continue
        key = round(float(np.degrees(gg.max())), 3); found[key] = float(np.degrees(gg.min()))
    bound = 360/(3*N)
    print(f"B. N={N}: classes {len(found)}, max gaps {sorted(found)}, smallest gap over all {min(found.values()):.3f} deg, bound 2pi/(3N) = {bound:.3f} deg, holds {min(found.values()) >= bound}")
