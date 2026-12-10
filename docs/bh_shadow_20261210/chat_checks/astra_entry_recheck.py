"""chat audit: independent recheck of the shadow check bundle's one-shot entry (a3846b5).
Reads the bundle directory given as argv[1] (data only, never imports its code).
Exact root counts in the open interval (H, inf) with SymPy; inside/outside from the
Bardeen edge with mpmath (60 digits), independent of the root count."""
import json, sys, pathlib
from fractions import Fraction as Fr
import sympy as sp, mpmath as mp
mp.mp.dps = 60
B = pathlib.Path(sys.argv[1])
cfg = json.loads((B/"PLAN_INPUTS.json").read_text())
r = sp.symbols('r', real=True)

def spin(j):
    j = sp.Rational(j); return 2*j/(1+j**2), 2/(1+j**2)

def count(a, H, al, be):
    p = al + a; K = p**2 + be**2; D = (r-1)**2 - (1 - a**2)
    R = sp.Poly(sp.expand((r**2 + a*p)**2 - K*D), r)
    roots = [x for x in sp.real_roots(R)]
    n_open = len({x for x in roots if sp.simplify(x - H) > 0})
    on_h = any(sp.simplify(x - H) == 0 for x in roots)
    return n_open, on_h

def edge_side(a, al, be):
    a = mp.mpf(a); al = mp.mpf(al); be = mp.mpf(be)
    if a == 0:
        v = al**2 + be**2 - 27
        return 'inside' if v < 0 else ('outside' if v > 0 else 'rim')
    xi = lambda x: (x**2*(3-x) - a**2*(x+1))/(a*(x-1))
    eta = lambda x: x**3*(4*a**2 - x*(x-3)**2)/(a**2*(x-1)**2)
    rp = 2*(1+mp.cos(mp.mpf(2)/3*mp.acos(-a))); rr = 2*(1+mp.cos(mp.mpf(2)/3*mp.acos(a)))
    amin, amax = -xi(rp), -xi(rr)   # alpha = -xi, increasing in r
    if not (min(amin, amax) < al < max(amin, amax)):
        return 'outside'
    x = mp.findroot(lambda x: -xi(x) - al, (rp, rr), solver='anderson')
    v = be**2 - eta(x)
    return 'inside' if v < 0 else ('outside' if v > 0 else 'rim')

out = {"entry": [], "grid": []}
for j, al, be, cls, n in cfg["entry"]:
    a, H = spin(j); al_, be_ = sp.Rational(al), sp.Rational(be)
    n_open, on_h = count(a, H, al_, be_)
    side = edge_side(a, al_, be_)
    mine = 'horizon' if on_h else side
    rec = json.loads((B/f"entry_results/point_{len(out['entry'])}.json").read_text())
    out["entry"].append({"j": j, "alpha": al, "beta": be, "planned": [cls, n], "chat": [mine, n_open],
                         "agree": [mine, n_open] == [cls, n], "status": rec["status"],
                         "cpu_ns": {k: rec[k]["cpu_ns"] for k in ("solver", "reader")}, "wall_ns": rec["wall_ns"]})
mx = {k: max(e["cpu_ns"][k] for e in out["entry"]) for k in ("solver", "reader")}
lim = cfg["entry_limits"]
fc = lim["forecast_base_s"]*10**9 + cfg["calls"]["solver"]*mx["solver"] + cfg["calls"]["reader"]*mx["reader"]
out["entry_verdict"] = {"all_agree": all(e["agree"] for e in out["entry"]),
    "cpu_ok": all(e["cpu_ns"][k] <= lim["each_cpu_s"]*10**9 for e in out["entry"] for k in mx),
    "wall_ok": all(e["wall_ns"] <= lim["wall_s"]*10**9 for e in out["entry"]),
    "forecast_ns": fc, "forecast_ok": fc <= lim["forecast_s"]*10**9}
js, als, bes = cfg["grid"]
for j in js:
    a, H = spin(j)
    for al in als:
        for be in bes:
            n_open, on_h = count(a, H, sp.Rational(al), sp.Rational(be))
            out["grid"].append({"j": j, "a": str(a), "alpha": al, "beta": be, "count": n_open,
                                "horizon": on_h, "side": edge_side(a, sp.Rational(al), sp.Rational(be))})
bad = [g for g in out["grid"] if not g["horizon"] and {"inside": 0, "outside": 2}.get(g["side"]) != g["count"]]
out["grid_summary"] = {"points": len(out["grid"]), "horizon": sum(g["horizon"] for g in out["grid"]),
                       "inside": sum(g["side"] == "inside" for g in out["grid"]),
                       "rim": sum(g["side"] == "rim" for g in out["grid"]), "claim_violations_off_line": len(bad)}
print(json.dumps(out, ensure_ascii=False, indent=1))
