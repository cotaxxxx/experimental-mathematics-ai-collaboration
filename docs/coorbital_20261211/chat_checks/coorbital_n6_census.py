"""chat audit: independent floating-point census of the equal-mass 1+6 coorbital angular equations (NOT a proof).
f(t) = sin t (1 - 1/(8|sin(t/2)|^3)); equations sum_{j!=i} f(a_j - a_i) = 0, a_0 = 0 fixed.
Random starts (seeded), scipy root, keep collision-free converged solutions, canonicalise the gap sequence
under rotation, reflection and relabelling, and report the classes with their largest gap in degrees."""
import numpy as np
from scipy.optimize import root
N = 6
def f(t):
    s = np.sin(t/2)
    return np.sin(t)*(1 - 1/(8*np.abs(s)**3))
def F(x):
    a = np.concatenate(([0.0], x))
    return np.array([sum(f(a[j]-a[i]) for j in range(N) if j != i) for i in range(1, N)])
def canon(a):
    a = np.sort(np.mod(a, 2*np.pi)); g = np.diff(np.concatenate((a, [a[0]+2*np.pi])))
    seqs = []
    for s in (g, g[::-1]):
        for k in range(N): seqs.append(tuple(np.round(np.degrees(np.roll(s, k)), 4)))
    return min(seqs)
rng = np.random.default_rng(20261211); classes = {}
for _ in range(40000):
    x0 = np.sort(rng.uniform(0.05, 2*np.pi-0.05, N-1))
    r = root(F, x0, method='hybr', tol=1e-14)
    if not r.success or np.max(np.abs(F(r.x))) > 1e-11: continue
    a = np.mod(np.concatenate(([0.0], r.x)), 2*np.pi); a.sort()
    gaps = np.diff(np.concatenate((a, [a[0]+2*np.pi])))
    if gaps.min() < 1e-3: continue
    c = canon(a); key = tuple(round(v, 2) for v in c)
    classes.setdefault(key, [c, 0]); classes[key][1] += 1
for k, (c, n) in sorted(classes.items(), key=lambda kv: max(kv[1][0])):
    print(f"max gap {max(c):9.4f} deg  hits {n:6d}  gaps {c}")
print("classes:", len(classes))
