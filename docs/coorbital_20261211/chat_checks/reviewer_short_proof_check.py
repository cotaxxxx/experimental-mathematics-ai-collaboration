"""chat audit: numerical sanity check (not a proof) of the reviewer's short form of the gap lemma:
   sum_j [f(beta_j+theta) - f(beta_j)] <= 2 [f(N theta/2) - f(theta)]  for the minimal gap theta,
on random configurations (not solutions)."""
import numpy as np
def f(t): t = np.mod(t, 2*np.pi); s = np.sin(t/2); return np.sin(t) - np.cos(t/2)/(4*s**2)
rng = np.random.default_rng(7)
for N in (4, 5, 6, 8, 12):
    worst = -1e9; viol = 0; n = 0
    for _ in range(100000):
        g = rng.dirichlet(np.full(N, rng.uniform(0.3, 5.0)))*2*np.pi
        if g.min() < 1e-3: continue
        k = int(np.argmin(g)); th = g[k]; a = np.concatenate(([0.0], np.cumsum(g)[:-1])); i, i1 = k, (k+1) % N
        lhs = sum(f(a[j]-a[i1]+th) - f(a[j]-a[i1]) for j in range(N) if j not in (i, i1))
        rhs = 2*(f(N*th/2) - f(th)); n += 1; worst = max(worst, lhs-rhs); viol += lhs > rhs + 1e-9
    print(f"N={N}: tested {n}, violations {viol}, max(lhs - rhs) = {worst:.3e}")
