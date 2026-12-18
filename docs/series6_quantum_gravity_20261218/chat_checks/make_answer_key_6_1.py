"""Sealed answer key for Experiment 6-1, check model gamma = 0: f0(x) = 1 - 2x/(x^2 + w).
Exact rational/algebraic arithmetic (sympy). Writes ANSWER_KEY_6_1_CHECK_MODEL.csv (64 x 64; answer depends on w only).
Cell (i, j): w in [i/40, (i+1)/40]. COUNTED with (h, p_u, p_s, a, m_plus, m_minus) iff the tuple is the same at every
sample point of the closed cell and no relevant degeneracy lies in it; else UNDECIDED. Prints no counts."""
import sympy as sp, csv, sys
x, w = sp.symbols('x w', positive=True)
H = x**2 - 2*x + w
P = x**4 - 3*x**3 + 2*w*x**2 - w*x + w**2
A = x**2 - w
M = x**4 - 6*x**3 + 6*w*x**2 + 2*w*x - 3*w**2
def roots_pos(poly, wv):
    p = sp.Poly(poly.subs(w, wv), x)
    return [r for r in sp.real_roots(p) if r > 0]
def sgn(poly, xv, wv):
    v = sp.nsimplify(poly.subs({w: wv})).subs(x, xv)
    v = sp.N(v, 60)
    return (v > 0) - (v < 0)
def tuple_at(wv):
    hr = roots_pos(H, wv)
    if len(set(hr)) != len(hr): return None
    h = len(hr)
    xp = max(hr) if hr else sp.Integer(0)
    inD = lambda r: r > xp
    # photon spheres: simple roots of P in D, classified by direction of sign change
    pr = roots_pos(P, wv)
    if len(set(pr)) != len(pr): return None
    pu = ps = 0
    eps = sp.Rational(1, 10**12)
    dP = sp.diff(P, x).subs(w, wv)
    for r in pr:
        if not inD(r): continue
        if r == xp: return None
        d = sp.N(dP.subs(x, r), 60)
        if d == 0: return None
        if d > 0: pu += 1
        else: ps += 1
    # static points: x = sqrt(w) in D with f > 0
    a = 0
    xs = sp.sqrt(wv)
    if inD(xs):
        hv = sp.N(H.subs({w: wv, x: xs}), 60)
        if hv == 0: return None
        if hv > 0: a = 1
    # marginal stability: simple roots of M in C = {H>0, x^2>w, P>0} inside D
    mr = roots_pos(M, wv)
    if len(set(mr)) != len(mr): return None
    mp = mm = 0
    dM = sp.diff(M, x).subs(w, wv)
    for r in mr:
        if not inD(r): continue
        hv = sp.N(H.subs({w: wv, x: r}), 60); av = sp.N((r**2 - wv), 60); pv = sp.N(P.subs({w: wv, x: r}), 60)
        if hv == 0 or av == 0 or pv == 0: return None
        if hv > 0 and av > 0 and pv > 0:
            d = sp.N(dM.subs(x, r), 60)
            if d == 0: return None
            if d > 0: mp += 1
            else: mm += 1
    return (h, pu, ps, a, mp, mm)
# critical values of w in (0, 8/5]
polys = [H, P, A, M]
crit = set()
for p in polys:
    d = sp.discriminant(sp.Poly(p, x))
    crit |= {r for r in sp.real_roots(sp.Poly(d, w)) if 0 < r <= sp.Rational(8, 5)}
for i in range(4):
    for j in range(i + 1, 4):
        r_ = sp.resultant(polys[i], polys[j], x)
        if r_ == 0: continue
        crit |= {r for r in sp.real_roots(sp.Poly(r_, w)) if 0 < r <= sp.Rational(8, 5)}
crit.add(sp.Integer(0))
crit = sorted(crit, key=lambda r: sp.N(r, 60))
flags = []
delta = sp.Rational(1, 10**9)
relevant = []
for c in crit:
    cq = sp.Rational(str(sp.N(c, 40)))
    lo = tuple_at(cq - delta) if c > 0 else ('w=0',)
    hi = tuple_at(cq + delta)
    same = (lo == hi)
    if same:
        flags.append(c)
        # Only known case: double root of M at w* = 3/4 - sqrt(2)/2, located at x = 3/2 - sqrt(2), inside the horizon
        # (x_plus = 1 + sqrt(1 - w*)), hence outside D: no event in D, the cell stays countable.
        if sp.simplify(c - (sp.Rational(3, 4) - sp.sqrt(2) / 2)) != 0: sys.exit(f'unexpected same-tuple critical value {sp.N(c, 12)}')
        Mc = sp.Poly(sp.expand(M.subs(w, c)), x, extension=sp.sqrt(2))
        assert sp.expand(Mc.as_expr().subs(x, sp.Rational(3, 2) - sp.sqrt(2))) == 0
        assert sp.N(sp.Rational(3, 2) - sp.sqrt(2) - (1 + sp.sqrt(1 - c)), 30) < 0
        continue
    relevant.append(c)   # every other critical value makes the cells that contain it UNDECIDED
rows = []
for i in range(64):
    a_, b_ = sp.Rational(i, 40), sp.Rational(i + 1, 40)
    if any(a_ <= c <= b_ for c in relevant):
        rows.append((i, 'UNDECIDED', None)); continue
    t = tuple_at((a_ + b_) / 2)
    rows.append((i, 'COUNTED', t) if t else (i, 'UNDECIDED', None))
with open('ANSWER_KEY_6_1_CHECK_MODEL.csv', 'w', newline='') as fh:
    wr = csv.writer(fh); wr.writerow(['i', 'j', 'status', 'h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus', 'reason'])
    for i, st, t in rows:
        for j in range(64):
            wr.writerow([i, j, st] + (list(t) if t else [''] * 6) + ['' if t else 'KEY_UNDECIDED'])
print('critical values:', len(crit), '; with the same tuple on both sides (inspect):', [sp.N(c, 8) for c in flags])
