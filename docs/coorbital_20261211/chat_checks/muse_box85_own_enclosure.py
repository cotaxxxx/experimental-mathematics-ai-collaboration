# auditor's own evaluation of Muse solver box 85 (N=6, gap variables). mpmath intervals, own code.
from mpmath import iv, mp, mpf
import itertools, numpy as np
iv.dps = 30; mp.dps = 30
N = 6; m = 5; PI = mp.pi; delta = 2*PI/(3*N)
LO = [0.3490658503988659]*5; HI = [1.3962634015954636, 1.3962634015954636, 2.443460952792061, 2.443460952792061, 2.443460952792061]
def f(t): s = mp.sin(t/2); return mp.sin(t) - mp.cos(t/2)/(4*s**2)
def fp(t): s = mp.sin(t/2); return mp.cos(t) + 1/(4*s**3) - 1/(8*s)
# hexagon point
hx = [PI/3]*5
def F_at(g):
    a = [mpf(0)]
    for x in g: a.append(a[-1]+x)
    return [sum(f((a[j]-a[i]) % (2*PI)) for j in range(N) if j != i) for i in range(1, N)]
print("hexagon inside box:", all(LO[k] <= hx[k] <= HI[k] for k in range(5)), " sum first five", float(sum(hx)), "limit", float(2*PI-delta))
print("F(hexagon) =", [mp.nstr(v, 3) for v in F_at(hx)])
# Muse-style centre
X = [(LO[k]+HI[k])/2 for k in range(5)]
s = sum(X); print("centre sum", s, "limit", float(2*PI-delta))
if s > float(2*PI-delta):
    t = (float(2*PI-delta) - sum(LO))/sum(HI[k]-LO[k] for k in range(5)); X = [LO[k]+t*(HI[k]-LO[k]) for k in range(5)]
    print("moved centre, t =", t, "sum", sum(X))
print("centre", [round(v, 6) for v in X], "g6 =", float(2*PI) - sum(X))
# ---- own interval pieces (float, generous) ----
pi = float(PI); dl = float(delta)
tha = float(mp.findroot(fp, 1.89))
def fr(a, b):
    v = [float(f(a)), float(f(b))]
    if a <= tha <= b: v.append(float(f(tha)))
    if a <= 2*pi-tha <= b: v.append(float(f(2*pi-tha)))
    return min(v)-1e-9, max(v)+1e-9
def fpr(a, b):
    v = [float(fp(a)), float(fp(b))]
    if a <= pi <= b: v.append(-7/8)
    return min(v)-1e-9, max(v)+1e-9
g_lo = LO + [max(dl, 2*pi - sum(HI))]; g_hi = HI + [min(2*pi-(N-1)*dl, 2*pi - sum(LO))]
def drange(i, j):   # alpha_j - alpha_i mod 2pi, own derivation: forward arc i->j
    k = list(range(i, j)) if j > i else list(range(i, N)) + list(range(0, j))
    lo = sum(g_lo[t] for t in k); hi = sum(g_hi[t] for t in k)
    rest_lo = sum(g_lo[t] for t in range(N) if t not in k); hi = min(hi, 2*pi - rest_lo)
    rest_hi = sum(g_hi[t] for t in range(N) if t not in k); lo = max(lo, 2*pi - rest_hi)
    return max(lo, dl), min(hi, 2*pi-dl)
Fl = []; Jl = np.zeros((5, 5)); Jh = np.zeros((5, 5))
for i in range(1, N):
    lo = hi = 0.0
    for j in range(N):
        if j == i: continue
        a, b = drange(i, j); u, v = fr(a, b); lo += u; hi += v
        pl, ph = fpr(a, b)
        # d(alpha_j - alpha_i)/dg_t = [j>t] - [i>t]   (alpha_k = g_0+..+g_{k-1})
        for t in range(5):
            c = (1 if j > t else 0) - (1 if i > t else 0)
            if c > 0: Jl[i-1, t] += pl; Jh[i-1, t] += ph
            elif c < 0: Jl[i-1, t] -= ph; Jh[i-1, t] -= pl
    Fl.append((lo, hi))
print("natural F enclosure over box 85:", [(round(a, 3), round(b, 3)) for a, b in Fl], " excludes 0:", any(a > 0 or b < 0 for a, b in Fl))
x = np.array(X); Fx = np.array([float(v) for v in F_at([mpf(v) for v in X])])
# point Jacobian at x
a = np.concatenate(([0.0], np.cumsum(x))); Jx = np.zeros((5, 5))
for i in range(1, N):
    for j in range(N):
        if j == i: continue
        d = (a[j]-a[i]) % (2*pi); p = float(fp(d))
        for t in range(5):
            c = (1 if j > t else 0) - (1 if i > t else 0); Jx[i-1, t] += c*p
Y = np.linalg.inv(Jx)
print("cond(Jx) =", np.linalg.cond(Jx))
Klo = x - Y @ Fx; Khi = Klo.copy()
for i in range(5):
    for t in range(5):
        # entry of I - Y J  (interval)
        lo = sum(min(Y[i, k]*Jl[k, t], Y[i, k]*Jh[k, t]) for k in range(5)); hi = sum(max(Y[i, k]*Jl[k, t], Y[i, k]*Jh[k, t]) for k in range(5))
        ml, mh = (1-hi, 1-lo) if i == t else (-hi, -lo)
        w0, w1 = LO[t]-x[t], HI[t]-x[t]
        pr = [ml*w0, ml*w1, mh*w0, mh*w1]; Klo[i] += min(pr); Khi[i] += max(pr)
print("K:", [(round(Klo[i], 3), round(Khi[i], 3)) for i in range(5)])
print("K excludes box:", bool(np.any(Khi < np.array(LO)) or np.any(Klo > np.array(HI))), " K contains hexagon:", all(Klo[k] <= pi/3 <= Khi[k] for k in range(5)))
print("Jx at centre:\n", np.round(Jx, 3)); print("F(x) =", np.round(Fx, 4))
