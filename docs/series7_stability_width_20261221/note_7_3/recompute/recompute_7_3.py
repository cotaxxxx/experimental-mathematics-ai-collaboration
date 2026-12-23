"""GeoEnclosure 7-3: independent floating-point recomputation (no interval bounds).

Usage: python recompute_7_3.py OUT.json K [K ...]     n1 = 2/3 + 4K/3, K = -11..10
Needs: numpy, jax.  Potential: eqs. (4.7),(4.15),(4.16) of arXiv:2612.30255 at b = 0.
The half-integer winding sum is split by a theta transform (split point tau).
Energies are in units of 1e-36 M4^4; g means g_eff.
"""
import json, sys
from math import gamma, pi
import numpy as np
import jax, jax.numpy as jnp
from jax.scipy.special import gammaincc, expn
jax.config.update("jax_enable_x64", True)

Q, NU, N2 = (2*pi)**3, 5.5, 2/3
CAS = 64*(2*pi)**8*gamma(NU)/pi**NU
SCALE = 200.0

def lattice(U, V, F, W, Z, dw):
    o = 0.*U
    return jnp.array([[U,o,o,o,o],[o,V,o,o,o],[o,o,F,-5*F/6+dw*W,o],[o,o,o,W,o],[o,o,o,o,Z]])

def points(A, r2, shift):
    lim = np.ceil(np.linalg.norm(np.linalg.inv(A), axis=1)*np.sqrt(r2)+1).astype(int)
    n = np.mgrid[tuple(slice(-i, i+1) for i in lim)].reshape(5, -1)+shift
    return n[:, ((A@n)**2).sum(0) < r2]

def winding(tau=2.2, cut=48.):
    A0 = np.array(lattice(185.307, 122.617, 1243.52, 93.2368, 196.492, -6.04e-4))/SCALE
    n = jnp.array(points(A0, cut/tau, .5))
    k = points(np.linalg.inv(A0).T, cut*tau/pi**2, 0.)
    k = k[:, np.abs(k).sum(0) > 0]
    sign, k = jnp.array(1-2*(k.sum(0) % 2)), jnp.array(k)
    def S(A):
        A = A/SCALE
        r = ((A@n)**2).sum(0)
        w = pi**2*((jnp.linalg.inv(A).T@k)**2).sum(0)/tau
        dual = pi**2.5*tau**3/jnp.linalg.det(A)*(1/3.+jnp.sum(sign*expn(4, w)))/gamma(NU)
        return (jnp.sum(gammaincc(NU, tau*r)*r**-NU)+dual)/SCALE**11
    return S
S = winding()

def parts(x, n1, g):
    """x = logs of (X,Y,U,V,F,W,Z), then 1000*(dx,dy,dw). Returns (T, D) times the prefactor."""
    X, Y, U, V, F, W, Z = jnp.exp(x[:7]); dx, dy, dw = x[7:10]*1e-3
    a, l = 4*F/(X*Y), 8*Q/(U*V*F*Z)
    r1, r2, r3 = Q*n1/(X*V*W*Z), Q*N2/(Y*U*W*Z), Q*g/(X*Y*F*Z)
    T = .25*((a-l)**2+l*l*(dx**2+dy**2+dw**2)+(r1-l*dw*dx)**2+(r2+l*dw*dy)**2+(r3-l*dx*dy)**2) \
        + 2*Q/(3*Z*X**2*U**2)
    pre = 8*(2*pi)**8/(X*Y*U*V*F*W*Z)*1e36
    return T*pre, CAS*S(lattice(U, V, F, W, Z, dw))*pre

def pot(x, n1, g):
    t, d = parts(x, n1, g); return t-d
def aug(z, n1):                      # fold: grad = 0, H v = 0, |v| = 1
    x, v, g = z[:10], z[10:20], z[20]
    gr, hv = jax.jvp(lambda y: jax.grad(pot)(y, n1, g), (x,), (v,))
    return jnp.concatenate([gr, hv, jnp.array([v@v-1.])])
PARTS, GRAD, HESS = jax.jit(parts), jax.jit(jax.grad(pot)), jax.jit(jax.hessian(pot))
DG = jax.jit(jax.grad(pot, 2)); AUG, JAUG = jax.jit(aug), jax.jit(jax.jacfwd(aug))
X0 = np.r_[np.log([1.68236e6, 8276.37, 185.307, 122.617, 1243.52, 93.2368, 196.492]), [8.83e-5, 9.95e-3, -.604]]

def valley(x, n1, g):
    for _ in range(40):
        s = -np.linalg.solve(np.array(HESS(x, n1, g)), np.array(GRAD(x, n1, g)))
        m = np.abs(s).max(); x = x+s*min(1, .1/m)
        if m < 1e-10: return x
    raise RuntimeError(f"no convergence n1={n1} g={g}")

def energy(x, n1, g):
    t, d = map(float, PARTS(x, n1, g)); return t-d, d

def column(k):
    guess = lambda n: 79857.85-5.1*n*n+.00081*n**4
    x = valley(X0, 2/3, 79966.); x = valley(x, 2/3, guess(2/3))
    for j in np.linspace(0, k, abs(k)+1)[1:]: x = valley(x, 2/3+4*j/3, guess(2/3+4*j/3))
    n1 = 2/3+4*k/3; g0 = guess(n1)
    for _ in range(20):
        x = valley(x, n1, g0); step = -energy(x, n1, g0)[0]/float(DG(x, n1, g0)); g0 += step
        if abs(step) < 1e-8: break
    x = xs = valley(x, n1, g0)
    L = np.exp(x[:7]); slope = -(L[1]*L[4]/(L[3]*L[5]))**2/(2*g0)
    for g in np.linspace(g0, g0+340, 35)[1:]: x = valley(x, n1, g)
    z = np.r_[x, np.linalg.eigh(np.array(HESS(x, n1, g)))[1][:, 0], g0+348.]
    for _ in range(40):
        s = -np.linalg.solve(np.array(JAUG(z, n1)), np.array(AUG(z, n1)))
        m = max(np.abs(s[:20]).max(), abs(s[20])/50); z = z+s*min(1, .2/m)
        if m < 1e-9: break
    else: raise RuntimeError("fold")
    fold = float(z[20]); assert 300 < fold-g0 < 400
    grid = [g for g in range(78800, 80273) if g % 8 == (6 if k % 2 == 0 else 2)]; assert len(grid) == 184
    cells = [[g, "X", None, None, None] for g in grid if g >= fold]
    for side in ([g for g in grid if g0 < g < fold], [g for g in grid if g <= g0][::-1]):
        x = xs
        for g in side:
            x = valley(x, n1, float(g)); V, D = energy(x, n1, float(g))
            e = float(np.linalg.eigvalsh(np.array(HESS(x, n1, float(g))))[0]); assert e > 0
            cells.append([g, "P" if V > 0 else "N", V, D, e])
    return dict(k=k, n1=n1, g0=float(g0), fold=fold, slope=float(slope), cells=sorted(cells, key=lambda c: c[0]))

if __name__ == "__main__":
    out = []
    for k in map(int, sys.argv[2:]):
        out.append(column(k)); json.dump(out, open(sys.argv[1], "w"))
        c = [a[1] for a in out[-1]["cells"]]
        print(k, "%.5f %.4f" % (out[-1]["g0"], out[-1]["fold"]), c.count("P"), c.count("N"), c.count("X"), flush=True)
