# chat-only: independent float count from f(x) itself (no polynomials, Bardeen in x), at midpoints of the key's counted cells.
import csv, sys, mpmath as mp
mp.mp.dps = 40
F = {'RN': lambda x, t: 1 - 2/x + t**2/x**2,
     'HAY': lambda x, t: 1 - 2*x**2/(x**3 + 2*t**2),
     'BAR': lambda x, t: 1 - 2*x**2/(x**2 + t**2)**mp.mpf(1.5)}
def count(fn, t):
    f = lambda x: fn(x, t)
    d1 = lambda x: mp.diff(f, x); d2 = lambda x: mp.diff(f, x, 2)
    xs = [mp.mpf(10)**(-3 + 6*k/6000) for k in range(6001)]   # 1e-3 .. 1e3, log grid
    def roots(g):
        v = [g(x) for x in xs]; out = []
        for k in range(len(xs) - 1):
            if v[k] == 0 or v[k]*v[k+1] < 0:
                out.append(mp.findroot(g, (xs[k], xs[k+1]), solver='anderson'))
        return out
    hr = roots(f); h = len(hr); xp = max(hr) if hr else 0
    V = lambda x: f(x)/x**2
    dV = lambda x: mp.diff(V, x)
    pu = ps = 0
    for r in roots(dV):
        if r <= xp: continue
        if mp.diff(V, r, 2) < 0: pu += 1
        else: ps += 1
    a = sum(1 for r in roots(d1) if r > xp)
    Mf = lambda x: 3*f(x)*d1(x) - 2*x*d1(x)**2 + x*f(x)*d2(x)
    mpl = mmi = 0
    for r in roots(Mf):
        if r <= xp: continue
        if d1(r) > 0 and 2*f(r) - r*d1(r) > 0:
            if mp.diff(Mf, r) > 0: mpl += 1
            else: mmi += 1
    return (h, pu, ps, a, mpl, mmi)
bad = 0; n = 0
for name, fn, col in (('RN', 'out/ANSWER_KEY_6_3_CHECK_PLANE.csv', 'j'), ('HAY', 'out/ANSWER_KEY_6_3_HAYWARD_LINE.csv', 'i'), ('BAR', 'out/ANSWER_KEY_6_3_BARDEEN_LINE.csv', 'i')):
    seen = set()
    for r in csv.DictReader(open(fn)):
        k = int(r[col])
        if k in seen or r['status'] != 'COUNTED': continue
        if name == 'RN' and r['i'] != '0': continue
        seen.add(k)
        t = mp.mpf(5*(2*k + 1))/512
        key = tuple(int(r[c]) for c in ('h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus'))
        got = count(F[name], t); n += 1
        if got != key: bad += 1; print('MISMATCH', name, k, key, got)
print('checked', n, 'cells; mismatches', bad)
