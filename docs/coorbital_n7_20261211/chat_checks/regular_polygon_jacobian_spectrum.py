"""chat audit: eigenvalues of the angle Jacobian dF_i/dalpha_j at the regular N-gon, N = 3..12 (own float code).
Motivation: the Judge noted the literature statement that the regular N-gon (equal infinitesimal satellites,
dominant central mass) is linearly stable iff N >= 7 (Moeckel 1994, as cited in arXiv:1505.05246). The Experiment 2
entrance found an ill-conditioned Jacobian at the regular heptagon (condition number about 2,360). This script shows
the link: one eigenvalue pair changes sign between N = 6 and N = 7 and is still close to 0 at N = 7."""
import numpy as np
PI = np.pi
def fp(t):
    s = np.sin(np.mod(t, 2*PI)/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
for N in range(3, 13):
    a = 2*PI*np.arange(N)/N; J = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            p = fp(a[j]-a[i]); J[i, j] += p; J[i, i] -= p
    ev = np.sort(np.linalg.eigvalsh((J+J.T)/2)); nz = ev[np.abs(ev) > 1e-9]
    print(f"N={N:2d}  positive {int((nz>0).sum())}  negative {int((nz<0).sum())}  eigenvalue closest to 0 {nz[np.argmin(np.abs(nz))]:+.5f}  "
          f"cond of the 'satellite 0 fixed' Jacobian {np.linalg.cond(J[1:,1:]):8.1f}")
