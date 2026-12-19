"""Independent floating-point cross-check of the 6-4 key (gamma = 0): maximise A(r) on a grid, then the sign of Phi from finite differences of Delta.
Usage: python3 -I float_crosscheck_6_4.py KEY_CSV"""
import sys, csv, numpy as np
def tup(wv):
    rs = np.linspace(1e-4, 2.0, 400001)
    A = 2*rs**3/(rs**2 + wv) - rs**2
    k = np.argmax(A)
    if A[k] <= 0: return (0, 0, 0, 0)
    # refine maximiser by golden search
    lo, hi = rs[max(k-2, 0)], rs[min(k+2, len(rs)-1)]
    f = lambda x: 2*x**3/(x**2 + wv) - x**2
    for _ in range(200):
        m1, m2 = lo + (hi-lo)*0.382, lo + (hi-lo)*0.618
        if f(m1) < f(m2): lo = m1
        else: hi = m2
    r = (lo+hi)/2; a2 = f(r)
    D = lambda x: x**2 + a2 - 2*x**3/(x**2 + wv)
    h = 1e-4; Dpp = (D(r+h) - 2*D(r) + D(r-h))/h**2
    xi2 = (r*r + a2)**2/a2; eta = r*r*(8*a2/Dpp - r*r)/a2
    return (1,) + tuple(1 if eta + a2*c - xi2*c/(1-c) > 0 else 0 for c in (0, 0.25, 0.5))
bad = 0; n = 0
for row in csv.DictReader(open(sys.argv[1])):
    if row['j'] != '0' or row['status'] != 'COUNTED': continue
    i = int(row['i']); key = tuple(int(row[x]) for x in ('k', 'e90', 'e60', 'e45'))
    for t in np.linspace(i/64, (i+1)/64, 9):
        n += 1
        if tup(t) != key: bad += 1; print('mismatch', i, t, tup(t), key)
print('points checked', n, 'mismatches', bad)
