"""chat audit: recheck of the primary bundle's one-shot entrance (78bb497), reading ENTRANCE_CHECK.json as data.
For each point: exact root counts of R on the open (r+,inf) and closed [r+,inf) intervals (SymPy),
the rim value m(a,alpha) = min_{r>r+} g^2/Delta - w^2 (mpmath, 60 digits), and whether m lies in the
column's [L,U]; leaf kinds against the side of the point."""
import json, sys, pathlib
import sympy as sp, mpmath as mp
mp.mp.dps = 60
d = json.loads((pathlib.Path(sys.argv[1]) / "ENTRANCE_CHECK.json").read_text())
r = sp.symbols('r', real=True)

def m_value(a, al):
    a = mp.mpf(a); al = mp.mpf(al); rp = 1 + mp.sqrt(1 - a**2); w = a + al
    s = rp**2 + a*w
    if s <= 0: return -w**2
    P = lambda x: x**3 - 3*x**2 + 2*a**2*x - a*w*(x - 1)
    lo, hi = rp, mp.mpf(10)
    while P(hi) <= 0: hi *= 2
    for _ in range(400):
        mid = (lo + hi)/2
        if P(mid) < 0: lo = mid
        else: hi = mid
    x = (lo + hi)/2; D = x**2 - 2*x + a**2
    return (x**2 + a*w)**2/D - w**2

out = {}
for k, p in d["points"].items():
    a, al, be = (sp.Rational(x) for x in p["point"])
    H = 1 + sp.sqrt(1 - a**2)
    R = sp.Poly(sp.expand((r**2 + a**2 + a*al)**2 - (r**2 - 2*r + a**2)*(be**2 + (al + a)**2)), r)
    roots = sp.real_roots(R)
    open_n = len({x for x in roots if sp.N(x - H, 50) > 0 and sp.simplify(x - H) != 0})
    closed_n = len({x for x in roots if sp.simplify(x - H) == 0 or sp.N(x - H, 50) > 0})
    m = m_value(a, al); side = 'inside' if be**2 < m else ('outside' if be**2 > m else 'rim')
    g = p["ge"]; L, U = g["L"], g["U"]
    in_LU = (L is None or mp.mpf(L) <= m) and (U is None or m <= mp.mpf(U))
    kind = None
    for lk, b1, b2 in (g["leaves"] or []):
        if float(b1) <= float(be) <= float(b2): kind = lk
    expect = {"inside": "I", "outside": "O"}[side]
    out[k] = {"point": p["point"], "open": open_n, "closed": closed_n, "m": float(m), "side": side,
              "L": L, "U": U, "m_in_[L,U]": bool(in_LU), "ge_leaf_at_point": kind,
              "ge_leaf_ok": kind in (None, "B", expect),
              "naive_kind": p["naive"]["kind"], "naive_ok": p["naive"]["kind"] in (None, expect[0])}
print(json.dumps(out, indent=1))
