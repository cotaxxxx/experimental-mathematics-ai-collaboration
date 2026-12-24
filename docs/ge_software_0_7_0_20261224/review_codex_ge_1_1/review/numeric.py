"""Independent vertex oracle and rounding checks. All arithmetic in the oracles is exact."""

import sys
from collections import Counter
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random

from geoenclosure import enclose as en
from geoenclosure import matrix

if not __debug__:
    raise RuntimeError("Assertions required")
rnd = Random(121224)
n = Counter()


def is_pd(M):
    # fraction-free positive pivot test (positive scaling of the Schur complement).
    D = M
    while D:
        a = D[0][0]
        if a <= 0:
            return False
        D = [[a * x - u[0] * v for x, v in zip(u[1:], D[0][1:])] for u in D[1:]]
    return True


def check(H, S, tag):
    size = len(H)
    ix = range(size)
    pairs = [(i, j) for i in ix for j in range(i + 1)]
    L = lcm(*(x.denominator for i, j in pairs for x in H[i][j].bounds()))
    ends = [sorted(set(int(t * L) for t in H[i][j].bounds())) for i, j in pairs]
    setup = S if S is not None else [[int(i == j) for i in ix] for j in ix]
    Q = lcm(*(x.denominator for row in setup for x in row))
    T = [[int(Q * t) for t in row] for row in setup]
    B = list(zip(*T))
    r = matrix.definite(H, S)
    above = [0] * size
    pos = True
    for k, e in enumerate(product(*ends)):
        M = [[0] * size for _ in ix]
        for (i, j), v in zip(pairs, e):
            M[i][j] = M[j][i] = v
        # Two ordinary products on the entire point matrix, no grouping.
        MS = [[sum(a * b for a, b in zip(row, col)) for col in B] for row in M]
        C = [[sum(a * b for a, b in zip(row, col)) for col in zip(*MS)] for row in B]
        if k == 0:
            lo = [C[i][i] for i in ix]
            absmax = [[0] * size for _ in ix]
        for i in ix:
            lo[i] = min(lo[i], C[i][i])
            for j in ix:
                if i != j:
                    absmax[i][j] = max(absmax[i][j], abs(C[i][j]))
        good = is_pd(M)
        pos &= good
        assert good or not r, ("false positive", tag, k)
        n["matrix vertex evaluations"] += 1
    true = F(min(lo[i] - sum(absmax[i]) for i in ix), L * Q**2)
    assert (
        r.margin == true
        and type(r.margin) is F
        and r.positive is (true > 0)
        and bool(r) == r.positive
    )
    n["matrix tests"] += 1
    n[tag] += 1
    n["shown" if r else "not shown"] += 1
    if pos and not r:
        n["all vertices PD, not shown"] += 1


def matrix_tests():
    for d, N in ((1, 15), (2, 190), (3, 95), (4, 8)):
        for t in range(N):
            A = [[rnd.randrange(-5, 6) for j in range(d)] for i in range(d)]
            H = [[None] * d for _ in range(d)]
            for i in range(d):
                for j in range(i + 1):
                    a = sum(u[i] * u[j] for u in A)
                    if i == j:
                        a += [-7, 0, 3, 35][t % 4]
                    v = F(a, 3)
                    H[i][j] = H[j][i] = en.interval(
                        v - F(rnd.randrange(0, 4), 6), v + F(rnd.randrange(0, 4), 6)
                    )
            T = [
                [F(rnd.randrange(-4, 5), rnd.choice((1, 2, 3))) for j in range(d)]
                for i in range(d)
            ]
            check(H, None, "identity")
            check(H, T, "rational")
            singular = [r[:] for r in T]
            for row in singular:
                row[-1] = row[0] if d > 1 else 0
            check(H, singular, "singular")
            assert not matrix.definite(H, singular)
            s = matrix.suggest(H, bits=(1, 5, 64)[t % 3])
            if s is not None:
                check(H, s, "suggest")
    for d in (1, 2, 10, 32):
        H = [[en.point(2 if i == j else 0) for i in range(d)] for j in range(d)]
        assert matrix.definite(H).margin == 2
        n["identity size limits"] += 1
    for H in [
        [],
        [[en.point(0) for i in range(33)] for j in range(33)],
        [[en.point(0), en.point(1)], [en.interval(0, 2), en.point(0)]],
    ]:
        try:
            matrix.definite(H)
        except ValueError:
            n["shape or symmetry rejection"] += 1
        else:
            raise AssertionError("shape")
    print("matrix", dict(n), flush=True)


def check_sig(q, b):
    # Select the grid by repeated exact comparisons to powers of two.
    if q == 0:
        lo = hi = q
    else:
        left, right = -25000, 25001
        while right - left > 1:
            m = (left + right) // 2
            if F(2) ** m <= abs(q):
                left = m
            else:
                right = m
        step = F(2) ** (left - b + 1)
        low, rest = divmod(q, step)
        lo, hi = low * step, (low + int(bool(rest))) * step
    assert en.significant(q, b, "down") == lo and en.significant(q, b, "up") == hi
    assert en.coarsen(en.point(q), b).bounds() == (lo, hi)
    n["significant pairs + coarsen(point)"] += 1


def round_tests():
    for e in (
        -18000,
        -4097,
        -1074,
        -1024,
        -128,
        -64,
        -16,
        -2,
        -1,
        0,
        1,
        2,
        15,
        53,
        1024,
        4096,
        18000,
    ):
        for b, d, s in product([1, 2, 3, 17, 52, 53, 127, 128, 1024], [-1, 0, 1], [-1, 1]):
            check_sig(s * (F(2) ** e) * (1 + d * F(1, 2 ** (b + 8))), b)
    for i in range(-44, 45):
        for j in range(1, 27):
            for b in (1, 2, 7, 129):
                check_sig(F(i, j), b)
    for p in (0, 1, 2, 16, 350, 4096):
        for a in (0, 1, -1, 10**5000 + 51, -(10**5000) - 51, 10**p - 1, 1 - 10**p, 997, -997):
            for b in (1, 3, 17, 10**p, 10**5012):
                q = F(a, b)
                ans = []
                with localcontext() as c:
                    c.prec = 17000
                    for dr, rd in [("down", ROUND_FLOOR), ("up", ROUND_CEILING)]:
                        c.rounding = rd
                        v = (Decimal(a) / Decimal(b)).quantize(Decimal(1).scaleb(-p))
                        s = format(abs(v) if v == 0 else v, "f")
                        assert s == en.decimal(q, p, dr)
                        ans.append(s)
                assert tuple(ans) == en.decimals(en.point(q), p)
                n["decimal pairs + decimals(point)"] += 1
    for i in range(1200):
        a, b = sorted(
            F(rnd.randrange(-(10**18), 10**18), rnd.randrange(1, 10**25)) for k in range(2)
        )
        x = en.interval(a, b)
        L, H = en.coarsen(x, i % 130 + 1).bounds()
        assert L <= a <= b <= H
        u, v = map(F, en.decimals(x, i % 20))
        assert u <= a <= b <= v
        n["two-endpoint tests"] += 1
    print("all", dict(n))


print(sys.version)
with en.precision(128, backend="stdlib"):
    matrix_tests()
    round_tests()
