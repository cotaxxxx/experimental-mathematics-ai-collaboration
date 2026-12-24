"""Probe behaviors shared by the two versions."""

from fractions import Fraction as F

from geoenclosure import __version__ as version
from geoenclosure import enclose as en

print(version)
with en.precision(64, backend="stdlib"):
    for v in [F(10**5000, 3), F(1, 10**5000)]:
        try:
            print("huge rational roundtrip", en.exact(v) == v)
        except ValueError as exc:
            print("huge Fraction", exc)
    for d in [False, "bad"]:
        try:
            print(en.dyadic(F(1, 3), 3, d))
        except Exception as exc:
            print("dyadic", repr(d), type(exc).__name__)
