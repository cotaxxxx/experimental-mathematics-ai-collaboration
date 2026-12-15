"""Sealed answer key for Experiment 4-2, check model N = |01><01| (chat, 2026-12-15).
Exact rational Bernstein bounds on each closed cell, with subdivision. Classes:
  f = (1-p)^2 (1+3q)(1-q) - 4p^2   (sign of det rho^TB away from the corner (0,1); f>0 SEP, f<0 entangled)
  g1 = 2p^2 - 1, g2 = p^2 + (p-(1-p)q)^2 - 1   (max(g1,g2) > 0 BELL, < 0 no violation)
A cell is COUNTED only if the class holds with strict signs on the whole closed cell; otherwise UNDECIDED,
and then an exact witness is required (a point where a deciding polynomial is 0, or two points with opposite signs)."""
import sys, hashlib
from fractions import Fraction as Q
from math import comb
def P(d): return {k: Q(v) for k, v in d.items() if v}
def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), 0) + x * y
    return {k: v for k, v in r.items() if v}
def add(*ps):
    r = {}
    for a in ps:
        for k, v in a.items(): r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}
def sc(a, c): return {k: v * c for k, v in a.items()}
p_, q_, one = P({(1, 0): 1}), P({(0, 1): 1}), P({(0, 0): 1})
omp = add(one, sc(p_, -1))
f = add(mul(mul(omp, omp), mul(add(one, sc(q_, 3)), add(one, sc(q_, -1)))), sc(mul(p_, p_), -4))
g1 = add(sc(mul(p_, p_), 2), sc(one, -1))
t3 = add(p_, sc(mul(omp, q_), -1))
g2 = add(mul(p_, p_), mul(t3, t3), sc(one, -1))
def ev(a, x, y): return sum(v * x ** i * y ** j for (i, j), v in a.items())
def subst(a, x0, x1, y0, y1):  # p = x0 + (x1-x0) s, q = y0 + (y1-y0) t
    r = {}
    for (i, j), v in a.items():
        for k in range(i + 1):
            for l in range(j + 1):
                c = v * comb(i, k) * x0 ** (i - k) * (x1 - x0) ** k * comb(j, l) * y0 ** (j - l) * (y1 - y0) ** l
                r[(k, l)] = r.get((k, l), 0) + c
    return r
def bern(a, box):
    s = subst(a, *box); n = max((i for i, _ in s), default=0); m = max((j for _, j in s), default=0)
    return [sum(s.get((i, l), 0) * Q(comb(j, i), comb(n, i)) * Q(comb(k, l), comb(m, l)) for i in range(j + 1) for l in range(k + 1))
            for j in range(n + 1) for k in range(m + 1)]
def sgn(a, box):
    b = bern(a, box)
    return 1 if min(b) > 0 else -1 if max(b) < 0 else 0
def split(box):
    x0, x1, y0, y1 = box; xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    return [(x0, xm, y0, ym), (xm, x1, y0, ym), (x0, xm, ym, y1), (xm, x1, ym, y1)]
DEPTH = 6
def witness(box, N):
    """Exact evidence that the class is not constant with strict signs, from an (N+1)^2 grid of the closed cell."""
    x0, x1, y0, y1 = box
    pts = [(x0 + (x1 - x0) * Q(a, N), y0 + (y1 - y0) * Q(b, N)) for a in range(N + 1) for b in range(N + 1)]
    fv = [ev(f, x, y) for x, y in pts]
    if any(v == 0 for v in fv) or (max(fv) > 0 and min(fv) < 0): return "f"
    if max(fv) < 0:
        mv = [max(ev(g1, x, y), ev(g2, x, y)) for x, y in pts]
        if any(v == 0 for v in mv) or (max(mv) > 0 and min(mv) < 0): return "bell"
    return None
def cls_box(box, d=0):
    """Class certified on the whole closed box, or None."""
    s = sgn(f, box)
    if s == 1: return "SEP"
    if s == -1:
        b1, b2 = sgn(g1, box), sgn(g2, box)
        if b1 == -1 and b2 == -1: return "ENT"
        if b1 == 1 or b2 == 1: return "BELL"
    if d == DEPTH: return None
    parts = []
    for b in split(box):
        c = cls_box(b, d + 1)
        if c is None or (parts and c != parts[0]): return None
        parts.append(c)
    return parts[0]
def decide(box):
    c = cls_box(box, DEPTH)          # one Bernstein test on the whole cell first
    if c: return c, None
    w = witness(box, 8)              # cheap exact witness for the cells a boundary crosses
    if w: return None, w
    c = cls_box(box)                 # subdivide when no cheap witness exists
    if c: return c, None
    return None, witness(box, 64)
rows = ["i,j,status,class,reason"]; stop = []
for i in range(64):
    for j in range(64):
        box = (Q(i, 64), Q(i + 1, 64), Q(j, 64), Q(j + 1, 64))
        c, w = decide(box)
        if c: rows.append(f"{i},{j},COUNTED,{c},")
        else:
            if w is None: stop.append((i, j))
            rows.append(f"{i},{j},UNDECIDED,,{'BOUNDARY_ENT' if w == 'f' else 'BOUNDARY_BELL' if w == 'bell' else 'NO_WITNESS'}")
data = ("\n".join(rows) + "\n").encode()
open(sys.argv[1], "wb").write(data)
from collections import Counter
print("cells", len(rows) - 1, Counter(r.split(",")[2] + ":" + (r.split(",")[3] or r.split(",")[4]) for r in rows[1:]))
print("no-witness cells (must be empty):", stop)
print("sha256", hashlib.sha256(data).hexdigest())
