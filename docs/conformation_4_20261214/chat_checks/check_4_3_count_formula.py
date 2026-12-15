"""Post-hoc check of the reviewer's count formula for 4-3 against the primary bundle's cell tables (chat).
usage: python3 -I check_4_3_formula.py RESULTS_DIR"""
import csv, sys, collections
import mpmath as mp
mp.mp.dps = 50
D = sys.argv[1]
def N(R, w, sig):
    R = mp.mpf(R); w = mp.mpf(w)
    if R == 0 or w == 0: return 0
    L = R/2; b = mp.sqrt(1 - w*w); d = w*w - sig
    if d > 0:
        k = mp.sqrt(d); C = mp.cos(k*L); S = mp.sin(k*L)/k; a = L*k - mp.atan(b/k)
    elif d < 0:
        k = mp.sqrt(-d); C = mp.cosh(k*L); S = mp.sinh(k*L)/k; a = 0
    else:
        C = 1; S = L; a = 0
    X = C + b*S; Y = b*C - d*S
    phi = a + mp.arg((w*X - 1j*Y) * mp.exp(-1j*a))
    return int(mp.ceil((L*w + phi)/mp.pi))
# flat reduction vs closed form ceil((Rw - arccos w)/pi) and vs #{n: (n-1/2)pi < Rw + arcsin w}
import random
random.seed(1); bad = 0
for _ in range(3000):
    R = mp.mpf(random.random()*16); w = mp.mpf(random.random())
    n1 = N(R, w, 0); n2 = int(mp.ceil((R*w - mp.acos(w))/mp.pi)); n3 = sum(1 for n in range(1, 20) if (n - mp.mpf(1)/2)*mp.pi < R*w + mp.asin(w))
    bad += (n1 != n2) or (n1 != n3)
print('flat reduction mismatches', bad)
for name, sig in (('step', mp.mpf(1)/4), ('flat', 0)):
    rows = list(csv.DictReader(open(f'{D}/primary_bundle_{name}_cells.csv')))
    c = collections.Counter()
    for r in rows:
        i, j = int(r['i']), int(r['j'])
        lo = N(mp.mpf(i)/4, mp.mpf(j)/64, sig); hi = N(mp.mpf(i+1)/4, mp.mpf(j+1)/64, sig)
        if r['status'] == 'COUNTED': c['counted_ok' if lo == hi == int(r['N']) else 'counted_BAD'] += 1
        else: c['undec_corners_differ' if lo != hi else 'undec_SAME'] += 1
    print(name, dict(c))
# N(16,1) flat
print('N_flat(16,1)=', N(16, 1 - mp.mpf(10)**-40, 0), 'N_flat(15.75,1-)=', N(mp.mpf('15.75'), 1 - mp.mpf(10)**-40, 0))
# step <= flat on cells both counted
P = {n: {(r['i'], r['j']): r for r in csv.DictReader(open(f'{D}/primary_bundle_{n}_cells.csv'))} for n in ('step', 'flat')}
c = collections.Counter()
for k, s in P['step'].items():
    f = P['flat'][k]
    if s['status'] == f['status'] == 'COUNTED': c[int(f['N']) - int(s['N'])] += 1
print('flat - step on cells counted in both models:', dict(c), sum(c.values()))
print('flat (62,63),(63,63):', P['flat'][('62','63')]['status'], P['flat'][('63','63')]['status'])
# reviewer's half-width example R=4, w=7/16
print('step N(4,7/16)=', N(4, mp.mpf(7)/16, mp.mpf(1)/4))
