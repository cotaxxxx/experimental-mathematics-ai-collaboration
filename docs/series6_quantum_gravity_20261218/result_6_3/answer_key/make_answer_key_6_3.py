"""Sealed answer keys for Experiment 6-3 (audit). Three one-parameter models, cells of width 5/256 on [0, 5/4]:
  RN   : Reissner-Nordstrom f = 1 - 2/x + q^2/x^2, parameter q  -> ANSWER_KEY_6_3_CHECK_PLANE.csv (64 x 64, depends on j only)
  HAY  : Hayward f = 1 - 2x^2/(x^3 + 2 l^2), parameter l       -> ANSWER_KEY_6_3_HAYWARD_LINE.csv (64 rows, j = 0)
  BAR  : Bardeen f = 1 - 2x^2/(x^2 + g^2)^(3/2), parameter g, in u = sqrt(x^2 + g^2) > g
                                                                   -> ANSWER_KEY_6_3_BARDEEN_LINE.csv (64 rows, j = 0)
Sign polynomials (positive factors removed), variable y = x (RN, HAY) or u (BAR), domain y > y0 (y0 = 0 or g):
  f ~ H, f' ~ A, 2f - x f' ~ P (V' ~ -P), 3ff' - 2xf'^2 + xff'' ~ M.
Counting (design section 3): D = (y_plus, inf) with y_plus the largest root of H in the domain (else the domain);
  h = #roots of H in the domain; p_u / p_s = roots of P in D with dP > 0 / dP < 0; a = #roots of A in D;
  m_plus / m_minus = roots of M in C = D & {A > 0, P > 0} with dM > 0 / dM < 0.
Exact: critical parameter values are the real roots in [0, 5/4] of all discriminants and pairwise resultants (in y),
plus 0. A critical value c is RELEVANT if the tuple differs on its two sides, or if at c two roots coincide at a real
point of the relevant closed set (H: the closed domain; others: the closure of D). A closed cell containing a relevant
value is UNDECIDED (KEY_UNDECIDED); otherwise COUNTED with the tuple at its midpoint (exact rational parameter).
The location test at c uses mpmath at 80 digits with explicit margins; any ambiguity stops the script.
Prints no counts."""
import sympy as sp, mpmath as mp, csv, sys
mp.mp.dps = 80
y, t = sp.symbols('y t', positive=True)
T = sp.Rational(5, 4)
MODELS = {
 'RN': dict(H=y**2 - 2*y + t**2, A=y - t**2, P=y**2 - 3*y + 2*t**2, M=y**3 - 6*y**2 + 9*t**2*y - 4*t**4, y0=lambda tv: 0),
 'HAY': dict(H=y**3 - 2*y**2 + 2*t**2, A=y**3 - 4*t**2, P=y**6 - 3*y**5 + 4*t**2*y**3 + 4*t**4,
             M=y**6 - 6*y**5 + 22*t**2*y**3 - 32*t**4, y0=lambda tv: 0),
 'BAR': dict(H=y**3 - 2*y**2 + 2*t**2, A=y**2 - 3*t**2, P=y**5 - 3*y**4 + 6*t**2*y**2 - 3*t**4,
             M=y**7 - 6*y**6 + 6*t**2*y**5 + 18*t**2*y**4 - 15*t**4*y**3 - 18*t**4*y**2 + 6*t**6, y0=lambda tv: tv),
}
NAMES = ['H', 'A', 'P', 'M']

def sgn_at(poly, yv, tv):
    v = sp.N(poly.subs(t, tv).subs(y, yv), 70)
    if abs(v) < sp.Float('1e-50'): return 0
    return 1 if v > 0 else -1

def tuple_at(m, tv):
    y0 = m['y0'](tv)
    def roots(p):
        P_ = sp.Poly(sp.expand(m[p].subs(t, tv)), y)
        rr = sp.real_roots(P_)
        if len(set(rr)) != len(rr): return None
        return [r for r in rr if r > y0]
    R = {k: roots(k) for k in NAMES}
    if any(v is None for v in R.values()): return None
    if any(sp.N(r - y0, 70) == 0 for v in R.values() for r in v): return None
    h = len(R['H'])
    yp = max(R['H']) if R['H'] else y0
    inD = lambda r: r > yp
    for k in ('A', 'P', 'M'):
        if any(r == yp for r in R[k]): return None
    pu = ps = a = mpl = mmi = 0
    for r in R['P']:
        if not inD(r): continue
        d = sgn_at(sp.diff(m['P'], y), r, tv)
        if d == 0: return None
        if d > 0: pu += 1
        else: ps += 1
    a = sum(1 for r in R['A'] if inD(r))
    for r in R['M']:
        if not inD(r): continue
        sa, spp = sgn_at(m['A'], r, tv), sgn_at(m['P'], r, tv)
        if sa == 0 or spp == 0: return None
        if sa > 0 and spp > 0:
            d = sgn_at(sp.diff(m['M'], y), r, tv)
            if d == 0: return None
            if d > 0: mpl += 1
            else: mmi += 1
    return (h, pu, ps, a, mpl, mmi)

def mroots(m, k, cv):
    coeffs = [sp.N(c, 90) for c in sp.Poly(sp.expand(m[k].subs(t, cv)), y).all_coeffs()]
    return mp.polyroots([mp.mpf(str(c)) for c in coeffs], maxsteps=400, extraprec=400)

def event_location_relevant(m, cv, kinds):
    """At parameter cv (an algebraic number, evaluated to 80 digits): do two roots coincide at a real point
    of the relevant set? kinds = ('H',) for a discriminant of H, ('P',) etc., or a pair for a resultant."""
    y0 = mp.mpf(str(sp.N(m['y0'](cv), 85)))
    hr = [z.real for z in mroots(m, 'H', cv) if abs(z.imag) < mp.mpf('1e-30') and z.real > y0 + mp.mpf('1e-30')]
    yp = max(hr) if hr else y0
    TIGHT, LOOSE = mp.mpf('1e-25'), mp.mpf('1e-12')
    if len(kinds) == 1:
        rs = mroots(m, kinds[0], cv); pairs = [(rs[i], rs[j]) for i in range(len(rs)) for j in range(i + 1, len(rs))]
    else:
        r1, r2 = mroots(m, kinds[0], cv), mroots(m, kinds[1], cv); pairs = [(a, b) for a in r1 for b in r2]
    hits = []
    for a, b in pairs:
        d = abs(a - b)
        if d < TIGHT: hits.append((a + b) / 2)
        elif d < LOOSE: sys.exit(f'ambiguous coincidence at {sp.N(cv, 15)} {kinds}')
    if not hits: sys.exit(f'no coincidence found at {sp.N(cv, 15)} {kinds}')
    lower = y0 if kinds == ('H',) else yp
    rel = False
    for z in hits:
        if abs(z.imag) > LOOSE: continue                      # complex coincidence: no real event
        if abs(z.imag) > TIGHT: sys.exit(f'ambiguous imaginary part at {sp.N(cv, 15)} {kinds}')
        if z.real > lower - LOOSE: rel = True                 # in the set or on its boundary: conservative
    return rel

def critical_values(m):
    out = {}
    def add(expr, kinds):
        if expr == 0: return
        for r in sp.real_roots(sp.Poly(expr, t)):
            if 0 <= r <= T: out.setdefault(r, []).append(kinds)
    for k in NAMES: add(sp.discriminant(sp.Poly(m[k], y)), (k,))
    for i in range(4):
        for j in range(i + 1, 4):
            add(sp.resultant(m[NAMES[i]], m[NAMES[j]], y), (NAMES[i], NAMES[j]))
    out.setdefault(sp.Integer(0), []).append(('end',))
    return sorted(out.items(), key=lambda kv: sp.N(kv[0], 60))

def key(name):
    m = MODELS[name]
    crit = critical_values(m)
    relevant, log = [], []
    vals = [c for c, _ in crit]
    for idx, (c, kinds) in enumerate(crit):
        gaps = [abs(sp.N(c - v, 60)) for v in vals if v != c]
        delta = sp.Rational(1, 10**12) if not gaps else min(sp.Rational(1, 10**12), sp.Rational(str(sp.N(min(gaps) / 4, 20))))
        cq = sp.Rational(str(sp.N(c, 50)))
        lo = tuple_at(m, cq - delta) if c > 0 else 'END'
        hi = tuple_at(m, cq + delta) if c < T else 'END'
        if lo is None or hi is None: sys.exit(f'{name}: tuple undefined next to {sp.N(c, 15)}')
        if c == 0 or lo != hi:
            relevant.append(c); log.append((sp.N(c, 12), 'change', kinds)); continue
        if any(k != ('end',) and event_location_relevant(m, c, k) for k in kinds):
            relevant.append(c); log.append((sp.N(c, 12), 'degenerate-in-domain', kinds))
        else:
            log.append((sp.N(c, 12), 'outside', kinds))
    rows = []
    for i in range(64):
        a_, b_ = sp.Rational(5 * i, 256), sp.Rational(5 * (i + 1), 256)
        if any(a_ <= c <= b_ for c in relevant):
            rows.append((i, None)); continue
        tv = tuple_at(m, (a_ + b_) / 2)
        if tv is None: sys.exit(f'{name}: undefined at the midpoint of cell {i}')
        rows.append((i, tv))
    return rows, log

HEAD = ['i', 'j', 'status', 'h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus', 'reason']
def row(i, j, tv):
    return [i, j, 'COUNTED' if tv else 'UNDECIDED'] + (list(tv) if tv else [''] * 6) + ['' if tv else 'KEY_UNDECIDED']

if __name__ == '__main__':
    outdir = sys.argv[1] if len(sys.argv) > 1 else '.'
    logs = {}
    rn, logs['RN'] = key('RN')
    with open(f'{outdir}/ANSWER_KEY_6_3_CHECK_PLANE.csv', 'w', newline='') as fh:
        wr = csv.writer(fh); wr.writerow(HEAD)
        for i in range(64):
            for j in range(64):
                wr.writerow(row(i, j, rn[j][1]))       # depends on q (index j) only
    for name, fn in (('HAY', 'HAYWARD_LINE'), ('BAR', 'BARDEEN_LINE')):
        rows, logs[name] = key(name)
        with open(f'{outdir}/ANSWER_KEY_6_3_{fn}.csv', 'w', newline='') as fh:
            wr = csv.writer(fh); wr.writerow(HEAD)
            for i, tv in rows: wr.writerow(row(i, 0, tv))
    with open(f'{outdir}/KEY_6_3_CRITICAL_VALUES_LOG.txt', 'w') as fh:
        for name, lg in logs.items():
            for c, kind, kinds in lg: fh.write(f'{name}\t{c}\t{kind}\t{kinds}\n')
    print('written (no counts printed)')
