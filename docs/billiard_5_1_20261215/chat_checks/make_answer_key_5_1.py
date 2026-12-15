"""Sealed answer key for Experiment 5-1, check model c = 0 (chat, 2026-12-15).
Curve r = 1 + a cos2φ + b cos4φ (centrally symmetric). Bouncing-ball orbits <-> r'(φ) = 0 on [0, π):
  φ = 0:    r = 1 + a + b,          r'' = -4a - 16b
  φ = π/2:  r = 1 - a + b,          r'' =  4a - 16b
  if |a| < 4|b|, two more with cos2φ = -a/(4b): r = 1 - b - a²/(8b), r'' = 16b - a²/b
g = 2r''/r - 1 (g1 = g2). Hyperbolic iff r'' < 0 or r'' > r; elliptic iff 0 < r'' < r and 2r'' != r; never inverse.
A cell is COUNTED iff, for every (a, b) in the closed cell, the orbit set is fixed (|b| - a/4 has one strict sign) and
every orbit's r'', r'' - r, 2r'' - r have strict signs. The quantities for φ = 0, π/2 and |b| - a/4 (with b of one sign)
are linear in (a, b), so their extremes over a closed cell are at its corners (exact rationals). For the extra pair
(b of one sign, |b| > a/4 on the whole cell): r'' = (16b² - a²)/b has the sign of b; for b > 0, r'' - r < 0 and
2r'' - r < 0 because 16b ≤ 2/5 and r ≥ 1 - 3b ≥ 37/40 on the plane; so they are elliptic for b > 0, hyperbolic for b < 0.
usage: python3 -I make_answer_key_5_1.py OUT.csv"""
import csv, sys
from fractions import Fraction as F
def strict_sign(f, cs):
    v = [f(a, b) for a, b in cs]
    if all(x > 0 for x in v): return 1
    if all(x < 0 for x in v): return -1
    return 0
def cell(i, j):
    a0, a1 = F(i, 640), F(i + 1, 640); b0, b1 = F(-1, 40) + F(j, 1280), F(-1, 40) + F(j + 1, 1280)
    cs = [(a, b) for a in (a0, a1) for b in (b0, b1)]
    sb = strict_sign(lambda a, b: b, cs)
    # orbit set: 2 if |b| < a/4 everywhere, 4 if |b| > a/4 everywhere
    if sb == 0:      # cell meets b = 0: |b| < a/4 needs a > 4|b| everywhere; check on the two halves via corners of |b|
        s = min(strict_sign(lambda a, b: a / 4 - b, cs), strict_sign(lambda a, b: a / 4 + b, cs))
        if s != 1: return None, 'BOUNDARY_ORBIT_BIRTH'
        four = False
    else:
        s = strict_sign(lambda a, b: abs(b) - a / 4, cs) if True else 0
        # |b| - a/4 is linear on a cell where b has one sign
        if s == 0: return None, 'BOUNDARY_ORBIT_BIRTH'
        four = s == 1
    ne = nh = 0
    for rr, r2 in ((lambda a, b: 1 + a + b, lambda a, b: -4 * a - 16 * b), (lambda a, b: 1 - a + b, lambda a, b: 4 * a - 16 * b)):
        s1 = strict_sign(r2, cs); s2 = strict_sign(lambda a, b: r2(a, b) - rr(a, b), cs); s3 = strict_sign(lambda a, b: 2 * r2(a, b) - rr(a, b), cs)
        if 0 in (s1, s2, s3): return None, 'BOUNDARY_TYPE'
        if s1 < 0 or s2 > 0: nh += 1
        else: ne += 1
    if four:
        if sb > 0: ne += 2
        else: nh += 2
    return (ne, nh, 0), ''
w = csv.writer(open(sys.argv[1], 'w', newline=''))
w.writerow(['i', 'j', 'status', 'n_e', 'n_h', 'n_i', 'reason'])
from collections import Counter
cnt = Counter()
for i in range(64):
    for j in range(64):
        t, why = cell(i, j)
        if t is None: w.writerow([i, j, 'UNDECIDED', '', '', '', why]); cnt['UNDECIDED ' + why] += 1
        else: w.writerow([i, j, 'COUNTED', *t, '']); cnt[t] += 1
print(dict(cnt))
