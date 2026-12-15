"""For each undecided cell of the main model (noise |+0>), find exact rational points in the closed cell with different classes.
usage: python3 -I witness_4_2_main.py primary_bundle_plus0_cells.csv"""
import csv, sys
from fractions import Fraction as F
def cls(p, q):
    r = 1 - p; h = 1 - q; d = r*h; t = r*q
    G = r*r*h*(1 + 3*q); L = 4*p*(1 - d)
    D = (d + 2*p)**2 * (G - L)
    w = 1 - 2*p*p; u = w - t*t; v = p*t
    m = [u, u, w, u*u, u*w - v*v, u*w, u*(u*w - v*v)]
    if D == 0 or any(x == 0 for x in m): return None
    if D > 0: return 'SEP'
    return 'BELL' if any(x < 0 for x in m) else 'ENT'
rows = list(csv.DictReader(open(sys.argv[1])))
und = [r for r in rows if r['status'] != 'COUNTED']
n = 16; ok = 0; bad = []
for r in und:
    i, j = int(r['i']), int(r['j']); seen = set()
    for a in range(n + 1):
        for b in range(n + 1):
            c = cls(F(i*n + a, 64*n), F(j*n + b, 64*n))
            if c: seen.add(c)
    if len(seen) >= 2: ok += 1
    else: bad.append((i, j, seen))
# sanity: counted cells' class matches at cell centres
mis = sum(1 for r in rows if r['status'] == 'COUNTED' and cls(F(2*int(r['i'])+1,128), F(2*int(r['j'])+1,128)) not in (r['class'], None))
print('undecided', len(und), 'with two classes', ok, 'without', bad, 'counted centre mismatches', mis)
