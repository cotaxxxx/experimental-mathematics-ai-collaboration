"""Check builder semantics, input normalization and immutability."""

import sys
from fractions import Fraction as F
from operator import add, mul, sub, truediv

from geoenclosure import enclose as en
from geoenclosure import expr as e
from geoenclosure import ledger, matrix

print(sys.version)
x = e.axis(0)
checks = 0
for fn, op in [(add, "add"), (sub, "sub"), (mul, "mul"), (truediv, "div")]:
    for val in ("4/9", F(-1, 5), 12, 0):
        c = ("q", str(val))
        assert fn(x, val).tree == (op, x.tree, c)
        assert fn(val, x).tree == (op, c, x.tree)
        checks += 2
    for val in (True, False, 1.5):
        for pair in [(x, val), (val, x)]:
            try:
                fn(*pair)
            except TypeError:
                checks += 1
            else:
                raise AssertionError(pair)
print("binary operator checks", checks)
for b in [0, 1, 1024]:
    assert (x**b).tree == ("powi", x.tree, b)
v = ["q", "1"]
raw = e.Expr(("add", ("axis", 0), v))
built = raw * 3
before = repr(built.tree)
pr = ledger.Problem("demo", ["x"], "(x+1)*3", e.trees(built))
v[1] = "9"
print("Expr", before, "->", built.tree)
print("Problem frozen earlier:", pr.probes)
print("Problem made later:", ledger.Problem("demo", ["x"], "(x+1)*3", e.trees(built)).probes)
try:
    hash(built)
except TypeError as ex:
    print("hash", repr(ex))
for fn in (en.decimal, en.significant):
    for d in [False, 1.5, None, "LEFT"]:
        try:
            fn(1, 2, d)
        except Exception as exc:
            print(fn.__name__, repr(d), type(exc).__name__, exc)
try:
    en.exact(F(10**5000, 3))
except ValueError as ex:
    print("legacy exact huge Fraction:", ex)
print("decimal huge Fraction OK", len(en.decimal(F(10**5000, 3), 2, "up")))
if "--numpy" in sys.argv:
    import numpy as np

    print("NumPy", np.__version__)
    z = F(np.int64(2**62), np.int64(1))
    y = F(1, 2)
    print("component types", type(z.numerator), type(z.denominator))
    with np.errstate(over="ignore"):
        for a, b in [(z, y), (y, z)]:
            try:
                t = e.rng(a, b)
            except Exception as ex:
                print("rng", a, b, "builder rejected", repr(ex))
                continue
            print("rng", a, b, "builder accepted", t.tree)
            try:
                ledger.Problem("test", ["x"], "x, constant", e.trees(x, t))
            except ValueError as ex:
                print("Problem rejected", repr(ex))
    for a, b in [(z, F(2**62)), (F(np.int64(2**62 + 1), np.int64(3)), F(2**62 + 1, 3))]:
        assert e.q(a) == e.q(b)
        assert en.point(a) == en.point(b)
        assert matrix.definite([[en.point(a)]], [[a]]).margin == b**3
        for d in ("down", "up"):
            assert en.decimal(a, 2, d) == en.decimal(b, 2, d)
            assert en.significant(a, 5, d) == en.significant(b, 5, d)
    print("fixed-width controls q, point, matrix, decimal, significant OK")
