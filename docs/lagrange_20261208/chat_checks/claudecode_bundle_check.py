"""chat audit: independent checks of the Claude Code Lagrange bundle (DIAGNOSTIC_ONLY).
(1) point boxes: kernel enclosures of grad Omega, Q, phi contain chat's own high-precision values.
(2) attack: boxes that contain a true root must never be excluded by classify (FAR/N1/N2) or by either sign test.
(3) lemma N1/N2 inequality sampled (counterexample search, not a proof)."""
import sys, math, random
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext
getcontext().prec = 50
sys.path.insert(0, sys.argv[1])
import run_case as rc
K = rc.Kernel(sys.argv[1] + "/build/liblagrange_kernel.so")
plan = rc.Plan(sys.argv[1] + "/PLAN_INPUTS.json") if hasattr(rc.Plan, "__init__") else None
class E: pass
def cell(version, *a):
    e = E(); e.K = K; e.version = version
    return rc.Engine.cell_test(e, *a)
def gradD(x, y, m):
    x, y, m = D(x), D(y), D(m); u = x + m; v = u - 1
    r1 = (u*u + y*y).sqrt(); r2 = (v*v + y*y).sqrt()
    return x - (1-m)*u/r1**3 - m*v/r2**3, y - (1-m)*y/r1**3 - m*y/r2**3, u*u+y*y-1, v*v+y*y-1
def grad(x, y, m):
    a = math.hypot(x+m, y); b = math.hypot(x-1+m, y)
    return x-(1-m)*(x+m)/a**3-m*(x-1+m)/b**3, y*(1-(1-m)/a**3-m/b**3)
def bis(lo, hi, m):
    for _ in range(200):
        mid = (lo+hi)/2
        if grad(mid, 0.0, m)[0] > 0: hi = mid
        else: lo = mid
    return (lo+hi)/2
random.seed(20261208); bad = n = 0
for _ in range(20000):
    m = 10**random.uniform(-4, math.log10(.5)); x = random.uniform(-2, 2); y = random.uniform(0, 2)
    o = K.naive_F(x, x, y, y, m, m); q = K.ge_Q(x, x, y, y, m, m)
    if o is None or q is None: continue
    gx, gy, q1, q2 = gradD(x, y, m)
    bad += not (D(o[0]) <= gx <= D(o[1]) and D(o[2]) <= gy <= D(o[3]) and D(q[0]) <= q1 <= D(q[1]) and D(q[2]) <= q2 <= D(q[3]))
    if abs(x+m) > 1e-6 and abs(x+m-1) > 1e-6:
        p = K.ge_phi(x, x, m, m)
        if p is not None:
            bad += not (D(p[0]) <= gradD(x, 0, m)[0] <= D(p[1]))
    n += 1
print("point checks", n, "violations", bad)
ex = n2 = 0
for _ in range(20000):
    mf = 10**random.uniform(-4, math.log10(.5)); e = 1e-12
    roots = [(bis(-mf+e, 1-mf-e, mf), 0.0), (bis(1-mf+e, 3, mf), 0.0), (bis(-3, -mf-e, mf), 0.0), (.5-mf, math.sqrt(3)/2)]
    rx, ry = random.choice(roots); w = 10**random.uniform(-7, -0.5); a, b, c = (random.uniform(.05, .95) for _ in range(3))
    wm = min(w, (mf-1e-4), (.5-mf))
    if wm <= 0: continue
    xl, xh = rx-a*w, rx+(1-a)*w
    yl, yh = (0.0, random.uniform(.1, 1)*w) if ry == 0 else (ry-b*w, ry+(1-b)*w)
    if yl < 0: continue
    ml, mh = mf-c*wm, mf+(1-c)*wm
    r = rc.classify(plan, xl, xh, yl, yh, Fr(ml), Fr(mh))
    cn, cg = cell("naive", xl, xh, yl, yh, ml, mh), cell("ge", xl, xh, yl, yh, ml, mh)
    if r is not None or cn or cg:
        ex += 1; print("EXCLUDED ROOT BOX", r, cn, cg, (xl, xh, yl, yh, ml, mh))
    n2 += 1
print("root-box attacks", n2, "wrong exclusions", ex)
v = 0
for _ in range(400000):
    m = 10**random.uniform(-4, math.log10(.5)); t = random.uniform(0, 2*math.pi)
    r = random.uniform(1e-6, 1/3); G = grad(-m+r*math.cos(t), r*math.sin(t), m); v += not (math.cos(t)*G[0]+math.sin(t)*G[1] < 0)
    r = random.uniform(1e-3, 1)*min(.1, (m/4)**(1/3)); G = grad(1-m+r*math.cos(t), r*math.sin(t), m); v += not (math.cos(t)*G[0]+math.sin(t)*G[1] < 0)
print("lemma N samples 800000 violations", v)
