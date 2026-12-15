"""Sealed answer key for Experiment 4-3, check model (sigma = 0) (chat, 2026-12-15).
N(R, w) = #{n >= 1 : (n - 1/2) pi < x},  x = R w + asin w.  x increases in R and in w, so on the closed cell
[R0,R1] x [w0,w1] its range is [x(R0,w0), x(R1,w1)]. The cell is COUNTED with N iff no (n - 1/2) pi lies in that
closed range; otherwise UNDECIDED. Values at 60 digits with a 1e-50 margin; any ambiguity stops the script."""
import sys, hashlib
from fractions import Fraction as Q
import mpmath as m
m.mp.dps = 60
EPS = m.mpf(10) ** -50
def mq(q): return m.mpf(q.numerator) / q.denominator
def x(R, w): return mq(R) * mq(w) + m.asin(mq(w))
rows = ["i,j,status,N,reason"]
for i in range(64):
    for j in range(64):
        R0, R1, w0, w1 = Q(i, 4), Q(i + 1, 4), Q(j, 64), Q(j + 1, 64)
        lo, hi = x(R0, w0), x(R1, w1)
        inside = []
        n_below = 0
        for n in range(1, 12):
            t = (n - m.mpf(1) / 2) * m.pi
            if t < lo - EPS: n_below += 1
            elif t > hi + EPS: pass
            elif lo + EPS < t < hi - EPS: inside.append(n)
            else: raise SystemExit(f"ambiguous cell {(i, j)} n={n}")
        rows.append(f"{i},{j},COUNTED,{n_below}," if not inside else f"{i},{j},UNDECIDED,,THRESHOLD")
data = ("\n".join(rows) + "\n").encode()
open(sys.argv[1], "wb").write(data)
print("cells", len(rows) - 1, "sha256", hashlib.sha256(data).hexdigest())
