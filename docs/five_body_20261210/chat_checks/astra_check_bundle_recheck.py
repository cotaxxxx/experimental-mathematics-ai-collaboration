"""chat audit of the five-body check bundle (Astra, GeoEnclosure astra/five-body-check-20261210 @ c081990).
Imports nothing from the bundle and runs none of its code. Not a proof.

 1. symbolic identities of DERIVATION.md: the v-chart (t, q, z), the boundaries, the reader's P, Q, S
 2. the axis equation beta*D = A - c t against the gradient of the effective potential (finite differences)
 3. the off-axis lemma: the sign of dOmega/dtheta is -sin(3 theta) * (positive), sampled, including rho near 1
 4. the end heights of B on the four open intervals
 5. the four entry points: the auditor's own roots of B(t) = beta per interval, compared with the bundle's
    counts and with its raw v intervals (both solver and reader)
usage: python3 -I astra_check_bundle_recheck.py <path to examples/five-body>"""
import json, sys
from fractions import Fraction
from pathlib import Path
import sympy as sp
import mpmath as mp

B_DIR = Path(sys.argv[1]); mp.mp.dps = 40; out = []; bad = 0
def say(s): out.append(s)
# ---------- 1. identities ----------
v, n, d, h, e, s = sp.symbols("v n d h e s", real=True)
t_v = (4*v-3)/(4*v*(1-v)); q_v = (4*v**2-6*v+3)/(4*v*(1-v))
ok1 = sp.simplify(q_v**2-(t_v**2+t_v+1)) == 0
z_v = 2*(t_v+q_v)+1; ok2 = sp.simplify(z_v - v/(1-v)) == 0
ok3 = sp.simplify(sp.diff(t_v, v)).factor()
bnds = [sp.nsimplify(t_v.subs(v, b)) for b in (sp.Rational(1, 2), sp.Rational(3, 4), sp.sqrt(3)/2)]
say(f"[1] q^2 = t^2+t+1 in v: {ok1};  z = v/(1-v): {ok2};  dt/dv = {ok3};  t at v = 1/2, 3/4, sqrt3/2: {[sp.simplify(b) for b in bnds]}")
bad += (not ok1) + (not ok2) + (bnds != [-1, 0, 1])
w = sp.symbols("w")
okw = sp.simplify(t_v.subs(v, 1-w) - (1-4*w)/(4*w*(1-w))) == 0 and sp.simplify(q_v.subs(v, 1-w) - (4*w**2-2*w+1)/(4*w*(1-w))) == 0
say(f"[1] reader chart w = 1 - v gives the written t, q: {okw}"); bad += (not okw)
c = 1/sp.sqrt(3); t = n/d; q = h/d
A = e/(t-1)**2 + (2*t+1)/q**3; D = t - s/t**2; Bf = (A - c*t)/D
P = 3*d**3*n**2*(e*h**3 + (2*n+d)*(n-d)**2); Q = -n**3*(n-d)**2*h**3; S = 3*(n-d)**2*h**3*(n**3 - s*d**3)
okPQS = all(sp.simplify((Bf - (P + sp.sqrt(3)*Q)/S).subs({e: ee, s: ss})) == 0 for ee in (1, -1) for ss in (1, -1))
tt = sp.symbols("tt"); U = (A/D).subs({n: tt, d: 1}); V = (-t/(3*D)).subs({n: tt, d: 1})
okUV = sp.simplify((U + sp.sqrt(3)*V) - Bf.subs({n: tt, d: 1})) == 0
say(f"[1] reader B = (P + sqrt3 Q)/S for all signs: {okPQS};  solver B = U + sqrt3 V: {okUV}"); bad += (not okPQS) + (not okUV)
# ---------- 2. axis equation from the potential ----------
cN = 1/mp.sqrt(3)
def Omega(x, y, beta):
    om2 = beta + cN
    val = om2*(x*x+y*y)/2 + beta/mp.sqrt(x*x+y*y)
    for k in range(3):
        a = 2*mp.pi*k/3; val += 1/mp.sqrt((x-mp.cos(a))**2+(y-mp.sin(a))**2)
    return val
def Bt(t):
    q = mp.sqrt(t*t+t+1); e = mp.sign(t-1); s = mp.sign(t)
    A = e/(t-1)**2 + (2*t+1)/q**3; D = t - s/t**2
    return (A - cN*t)/D
worst = 0
for t0 in (-3.1, -1.7, -0.6, -0.2, 0.3, 0.8, 1.4, 2.6):
    t0 = mp.mpf(str(t0)); beta = mp.mpf("0.37")
    gx = mp.diff(lambda x: Omega(x, 0, beta), t0)
    q = mp.sqrt(t0*t0+t0+1); e = mp.sign(t0-1); s = mp.sign(t0)
    A = e/(t0-1)**2 + (2*t0+1)/q**3; D = t0 - s/t0**2
    worst = max(worst, abs(gx - (beta*D - (A - cN*t0))))
say(f"[2] d Omega/dx on the axis equals beta*D - (A - c t): max difference {mp.nstr(worst, 3)}"); bad += worst > 1e-25
# ---------- 3. off-axis lemma ----------
import random
random.seed(20261211); viol = 0; cnt = 0
for _ in range(4000):
    rho = random.choice([random.uniform(0.01, 3), random.uniform(0.98, 1.02)])
    th = random.uniform(0, 2*mp.pi)
    if abs(mp.sin(3*th)) < 1e-6: continue
    g = mp.diff(lambda a: Omega(rho*mp.cos(a), rho*mp.sin(a), mp.mpf("0.7")), th)
    cnt += 1; viol += (g*(-mp.sin(3*th)) <= 0)
say(f"[3] sign of dOmega/dtheta = sign(-sin 3 theta): violations {viol} of {cnt} samples"); bad += viol
# ---------- 4. end heights ----------
eps = mp.mpf("1e-12")
ends = [(Bt(mp.mpf(-1e12)), Bt(-1-eps)), (Bt(-1+eps), Bt(-eps)), (Bt(eps), Bt(1-eps)), (Bt(1+eps), Bt(mp.mpf(1e12)))]
say("[4] B near the ends of J0..J3: " + "; ".join(f"({mp.nstr(a, 6)}, {mp.nstr(b, 6)})" for a, b in ends) + f"  (-c = {mp.nstr(-cN, 6)})")
# ---------- 5. entry points ----------
J = [(-60, -1), (-1, 0), (0, 1), (1, 60)]
def roots_in(beta, lo, hi, N=20000):
    f = lambda t: Bt(t) - beta
    # dense grid in v (the bundle's own chart is monotone in t); sign changes then refine
    import math
    def t_of(vv): return (4*vv-3)/(4*vv*(1-vv))
    v_lo = {-60: 1e-9, -1: 0.5, 0: 0.75, 1: math.sqrt(3)/2}[lo]; v_hi = {-1: 0.5, 0: 0.75, 1: math.sqrt(3)/2, 60: 1-1e-9}[hi]
    pts = [v_lo + (v_hi-v_lo)*(k+0.5)/N for k in range(N)]
    vals = [f(mp.mpf(t_of(p))) for p in pts]
    rts = []
    for k in range(N-1):
        if vals[k] == 0 or vals[k]*vals[k+1] < 0:
            r = mp.findroot(lambda vv: f(t_of(vv)), (pts[k], pts[k+1]), solver="anderson")
            rts.append(r)
    return rts
for k, mu in enumerate(["1/3", "31/32", "127/128", "1"]):
    rec = json.loads((B_DIR/"entry_results"/f"point_{k}.json").read_text())
    beta = (1-Fraction(mu))/Fraction(mu)
    mine = [roots_in(mp.mpf(beta.numerator)/beta.denominator, lo, hi) for lo, hi in J]
    counts = [len(r) for r in mine]; total = 3*sum(counts) + (1 if beta == 0 else 0)
    line = f"[5] mu = {mu}: auditor per interval {counts}, total {total}"
    for side in ("solver", "reader"):
        ans = rec[side]["answer"]; their = [len(x) for x in ans["roots"]]
        inside = 0; m = 0
        for piece, rl in enumerate(ans["roots"]):
            for i, r in enumerate(rl):
                lo_, hi_ = (Fraction(x) for x in r["v"]); m += 1
                if i < len(mine[piece]) and lo_ <= Fraction(str(mp.nstr(mine[piece][i], 30))) <= hi_: inside += 1
        line += f" | {side}: per interval {their}, total {ans['total']}, auditor's root inside its v interval {inside}/{m}"
        bad += (their != counts) + (ans["total"] != total) + (inside != m)
    say(line)
say(f"\nproblems: {bad}")
print("\n".join(out))
