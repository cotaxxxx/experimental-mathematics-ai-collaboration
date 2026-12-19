"""Answer key for Experiment 6-4, check model gamma = 0 (audit; sealed before any result).
Usage: python3 -I make_answer_key_6_4.py OUTDIR
Cells i = 0..63: w in [i/64, (i+1)/64]; the answer does not depend on gamma (j), so one row per i is written for every j.
Tuple (k, e90, e60, e45). Boundaries: real roots in [0, 1] of resultants/discriminants, decided at 80 digits with explicit margins."""
import sys, sympy as sp, mpmath as mp
mp.mp.dps = 80
OUT = sys.argv[1]
r, w, c = sp.symbols('r w c')
S = r**3 + w*r                      # gamma = 0
A = sp.cancel(2*r**4/S - r**2)      # = r^2 (2r - r^2 - w)/(r^2 + w)
Q = sp.expand(r**4 - r**3 + 2*w*r**2 - 3*w*r + w**2)      # E / r^2
assert sp.expand(sp.numer(sp.together(sp.diff(A, r))) * 1) != 0
assert sp.simplify(sp.diff(A, r) + 2*r*(r**2*Q)/S**2) == 0
Dpp = sp.cancel(sp.diff(-2*r**4/S, r, 2) + 2)
def Phi(cv):
    Ae = A; xi2 = (r**2 + Ae)**2/Ae; eta = r**2*(8*Ae/Dpp - r**2)/Ae
    return sp.cancel(sp.together(eta + Ae*cv - xi2*cv/(1 - cv)))
PH = {0: Phi(0), 1: Phi(sp.Rational(1, 4)), 2: Phi(sp.Rational(1, 2))}
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s)
# candidate boundaries in w
cands = {sp.Integer(0), sp.Integer(1)}
def add_roots(poly, name):
    p = sp.Poly(sp.factor(poly), w)
    for fac, _ in sp.factor_list(p.as_expr())[1]:
        if not fac.has(w): continue
        for rt in sp.Poly(fac, w).real_roots():
            v = mp.mpf(sp.N(rt, 100))
            if -mp.mpf('1e-60') <= v <= 1 + mp.mpf('1e-60'):
                cands.add(rt); log('candidate', name, sp.N(rt, 30), 'factor', fac)
add_roots(sp.discriminant(sp.Poly(Q, r)), 'disc(Q)')
add_roots(sp.resultant(sp.Poly(Q, r), sp.Poly(sp.numer(sp.together(A)), r)), 'res(Q, A)')
add_roots(sp.resultant(sp.Poly(Q, r), sp.Poly(sp.numer(sp.together(Dpp)), r)), 'res(Q, Dpp)')
for k_, ph in PH.items():
    add_roots(sp.resultant(sp.Poly(Q, r), sp.Poly(sp.numer(ph), r)), f'res(Q, Phi[{k_}])')
fA = sp.lambdify((r, w), A, 'mpmath'); fD = sp.lambdify((r, w), Dpp, 'mpmath')
fP = {k_: sp.lambdify((r, w), ph, 'mpmath') for k_, ph in PH.items()}
MARGIN = mp.mpf('1e-40')
def tuple_at(wv):
    wv = mp.mpf(wv)
    roots = [x for x in mp.polyroots([1, -1, 2*wv, -3*wv, wv*wv], maxsteps=400, extraprec=400) if abs(mp.im(x)) < MARGIN and mp.re(x) > MARGIN]
    roots = [mp.re(x) for x in roots]
    vals = sorted(((fA(x, wv), x) for x in roots), reverse=True)
    if not vals or vals[0][0] <= MARGIN:
        if vals and abs(vals[0][0]) <= MARGIN: raise ValueError('a_e^2 near 0')
        # A max over r>0 may also be at r -> 0 (A -> 0^-) : no horizon
        return (0, 0, 0, 0)
    if len(vals) > 1 and vals[0][0] - vals[1][0] <= MARGIN: raise ValueError('two maxima')
    rs = vals[0][1]
    if fD(rs, wv) <= MARGIN: raise ValueError('Dpp not positive')
    e = []
    for k_ in (0, 1, 2):
        p = fP[k_](rs, wv)
        if abs(p) <= MARGIN: raise ValueError('Phi near 0')
        e.append(1 if p > 0 else 0)
    return (1, *e)
cs = sorted(cands, key=lambda z: float(sp.N(z, 50)))
# decide which candidates are genuine boundaries
genuine = []
for z in cs:
    zv = mp.mpf(sp.N(z, 100)); eps = mp.mpf('1e-12')
    left = tuple_at(zv - eps) if zv - eps > 0 else (tuple_at(0) if zv == 0 else None)  # w = 0 is Kerr: compare the value at w = 0 itself
    right = tuple_at(zv + eps) if zv + eps < 1 else None
    log('check', mp.nstr(zv, 25), 'left', left, 'right', right)
    if left is None or right is None or left != right: genuine.append(zv)
log('genuine boundaries', [mp.nstr(z, 25) for z in genuine])
rows = []
for i in range(64):
    lo, hi = sp.Rational(i, 64), sp.Rational(i + 1, 64)
    inside = [z for z in genuine if mp.mpf(lo) - MARGIN <= z <= mp.mpf(hi) + MARGIN]
    if inside:
        t = None; status = 'UNDECIDED'
    else:
        t = tuple_at(mp.mpf((lo + hi)/2)); status = 'COUNTED'
    for j in range(64):
        rows.append((i, j, status) + (t if t else ('', '', '', '')))
    log('cell', i, status, t)
with open(f"{OUT}/ANSWER_KEY_6_4_CHECK_GAMMA0.csv", "w") as f:
    f.write("i,j,status,k,e90,e60,e45\n")
    for row in rows: f.write(",".join(str(x) for x in row) + "\n")
open(f"{OUT}/KEY_6_4_LOG.txt", "w").write("\n".join(LOG) + "\n")
