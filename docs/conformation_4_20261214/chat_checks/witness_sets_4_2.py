import csv, sys
from fractions import Fraction as F
def cls(p, q, main):
    r = 1 - p; h = 1 - q; d = r*h; t = r*q
    G = r*r*h*(1 + 3*q); L = 4*p*(1 - d) if main else 4*p*p
    D = (d + 2*p)**2 * (G - L)
    w = 1 - 2*p*p
    if main: u = w - t*t; v = p*t
    else: u = 1 - p*p - (p - t)**2; v = 0
    m = [u, w, u*w - v*v]
    if D == 0 or any(x == 0 for x in m): return None
    if D > 0: return 'SEP'
    return 'BELL' if any(x < 0 for x in m) else 'ENT'
from collections import Counter
for path, main in ((sys.argv[1], True), (sys.argv[2], False)):
    rows = [r for r in csv.DictReader(open(path)) if r['status'] != 'COUNTED']; c = Counter(); n = 16
    for r in rows:
        i, j = int(r['i']), int(r['j'])
        s = frozenset(filter(None, (cls(F(i*n+a, 64*n), F(j*n+b, 64*n), main) for a in range(n+1) for b in range(n+1))))
        c[tuple(sorted(s))] += 1
    print(path, len(rows), dict(c))
