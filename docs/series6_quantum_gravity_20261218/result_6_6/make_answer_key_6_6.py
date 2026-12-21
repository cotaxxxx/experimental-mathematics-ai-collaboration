"""Answer key for experiment 6-6, check model Reissner-Nordström f = 1 - 2/x + w/x^2.

Cells (i, j), w in [i/40, (i+1)/40], gamma in [j/8, (j+1)/8] (gamma does not enter RN).
Tuple (h, L, t, s_Omega, s_lambda, s_Q). Exact rational arithmetic only.

Facts used (derived by the audit, 2026-12-21):
- horizons: x^2 - 2x + w = 0 -> h = 2 (w < 1), double root at w = 1, h = 0 (w > 1).
- light rings: 2f - x f' = 2(x^2 - 3x + 2w)/x^2 -> x = (3 +- sqrt(9 - 8w))/2, exist iff w < 9/8.
  w < 1: only the outer ring lies outside x_+ = 1 + sqrt(1 - w) (L = 1, t = 0).
  1 < w < 9/8: both rings in D (L = 1); the inner one is stable (t = 1).
- on the outer ring, w = (3x - x^2)/2 with x in (3/2, 3]:
  Omega^2 - 1/27 = -(x - 3)(2x^2 + 6x - 9)/(54 x^3)  > 0 on (3/2, 3)
  lambda^2 - 1/27 = -(x - 3)(2x^3 + 6x^2 - 36x + 27)/(54 x^4)
  2 - D = 4w/x^2 > 0  (Q > 1/2)
"""
import hashlib
from fractions import Fraction as F

def sqrt_bounds(r, bits=80):
    """Rational lo <= sqrt(r) <= hi, r a non-negative Fraction."""
    lo, hi = F(0), max(F(1), r)
    for _ in range(bits):
        m = (lo + hi) / 2
        if m * m <= r: lo = m
        else: hi = m
    return lo, hi

def xc_bounds(w):
    lo, hi = sqrt_bounds(9 - 8 * w)
    return (3 + lo) / 2, (3 + hi) / 2

c = lambda x: 2 * x**3 + 6 * x**2 - 36 * x + 27
q = lambda x: 2 * x**2 + 6 * x - 9

# lambda = lambda_S between w = 4/5 and w = 33/40: c is increasing for x > -1 + sqrt(7) (< 1.65),
# x(w) is decreasing in w, so c(x(4/5)) > 0 > c(x(33/40)) brackets the crossing inside cell 32.
xa = xc_bounds(F(33, 40)); xb = xc_bounds(F(4, 5))
assert xa[0] > F(165, 100) and c(xa[1]) < 0 < c(xb[0])
# Omega > Omega_S: q > 0 on [3/2, 3] (q is increasing there and q(3/2) = 9/2 > 0).
assert q(F(3, 2)) > 0

def label(i):
    lo, hi = F(i, 40), F(i + 1, 40)
    if lo <= 0 <= hi: return "UNDECIDED"                  # w = 0: Schwarzschild, signs 0
    if lo <= 1 <= hi: return "UNDECIDED"                  # horizon double root
    if lo <= F(9, 8) <= hi: return "UNDECIDED"            # light rings merge
    if lo < F(33, 40) and hi > F(4, 5): return "UNDECIDED"   # lambda = lambda_S inside (cell 32)
    if hi < 1:
        s_l = "+" if hi <= F(4, 5) else "-"
        return f"h=2,L=1,t=0,sO=+,sL={s_l},sQ=+"
    if hi < F(9, 8):
        return "h=0,L=1,t=1,sO=+,sL=-,sQ=+"
    return "h=0,L=0,t=0,sO=none,sL=none,sQ=none"

rows = ["i,j,label"]
for i in range(64):
    for j in range(64):
        rows.append(f"{i},{j},{label(i)}")
text = "\n".join(rows) + "\n"
open("ANSWER_KEY_6_6_CHECK_RN.csv", "w", encoding="utf-8").write(text)
print("sha256", hashlib.sha256(text.encode()).hexdigest())
from collections import Counter
print(Counter(label(i) for i in range(64)))
