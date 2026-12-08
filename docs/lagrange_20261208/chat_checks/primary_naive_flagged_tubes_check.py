"""chat audit: the bundle's re-reader could not confirm condition (3.1) for some naive L3 tube segments.
Re-derive (3.1) for exactly those segments with mpmath interval arithmetic (60 digits), natural interval
extension of the Hessian (0.2), Y = inverse of the centre Hessian. DIAGNOSTIC_ONLY.
usage: python3 -I primary_naive_flagged_tubes_check.py OUTPUT_DIR INDEPENDENT_CHECK.json"""
import json, re, sys
from fractions import Fraction as F
from mpmath import iv, mp
iv.dps = 60
OUT, IC = sys.argv[1:3]
plan = json.load(open(f"{OUT}/PLAN_INPUTS.json")); E = [F(s) for s in plan["mu_slab_edges"]]
flag = set()
for s in json.load(open(IC))["versions"]["naive"]["slabs"]:
    for p in s.get("problems", []):
        m = re.match(r"tube (\d) segment \((\d+),(\d+)\): condition \(3\.1\)", p); assert m, p
        flag.add((s["slab"], int(m[1]), int(m[2]), int(m[3])))
print("flagged segments:", len(flag), "tubes:", sorted({f[1] for f in flag}))
I = lambda a, b: iv.mpf([iv.mpf(a.numerator) / a.denominator, iv.mpf(b.numerator) / b.denominator])
def hess(x, y, m):
    u = x + m; v = u - 1; s1 = u**2 + y**2; s2 = v**2 + y**2; r1 = iv.sqrt(s1); r2 = iv.sqrt(s2)
    i13, i23, i15, i25 = 1/(s1*r1), 1/(s2*r2), 1/(s1**2*r1), 1/(s2**2*r2)
    xx = 1 - (1-m)*(i13 - 3*u**2*i15) - m*(i23 - 3*v**2*i25)
    yy = 1 - (1-m)*(i13 - 3*y**2*i15) - m*(i23 - 3*y**2*i25)
    xy = 3*(1-m)*u*y*i15 + 3*m*v*y*i25
    return xx, xy, yy
def grad(x, y, m):
    u = x + m; v = u - 1; s1 = u**2 + y**2; s2 = v**2 + y**2; i13 = 1/(s1*iv.sqrt(s1)); i23 = 1/(s2*iv.sqrt(s2))
    return x - (1-m)*u*i13 - m*v*i23, y - (1-m)*y*i13 - m*y*i23
mag = lambda t: max(abs(t.a), abs(t.b)) if hasattr(t, 'a') else abs(t)
done = ok = 0; worst = 0
for line in open(f"{OUT}/TUBES_naive.jsonl"):
    if '"t": "seg"' not in line or '"i": 3,' not in line: continue
    r = json.loads(line)
    if (r["j"], r["i"], r["km"], r["im"]) not in flag: continue
    j, km, im = r["j"], r["km"], r["im"]
    m0 = E[j] + (E[j+1]-E[j])*im/2**km; m1 = E[j] + (E[j+1]-E[j])*(im+1)/2**km
    cx = F(r["cx"], 2**r["g"]); w = F(1, 2**r["k"]); assert r["cy"] == 0
    M = I(m0, m1); X = I(cx - w, cx + w); Yb = I(-w, w); c = I(cx, cx); z = I(F(0), F(0)); mm = I((m0+m1)/2, (m0+m1)/2)
    hc = hess(c, z, mm); a11, a12, a22 = hc[0].mid, hc[1].mid, hc[2].mid; det = a11*a22 - a12*a12
    Y = [[a22/det, -a12/det], [-a12/det, a11/det]]
    Phi = grad(c, z, M); A = hess(X, Yb, M); A = [[A[0], A[1]], [A[1], A[2]]]; wv = iv.mpf(w.numerator) / w.denominator
    good = True
    for a in range(2):
        e = mag(Y[a][0]*Phi[0] + Y[a][1]*Phi[1]); th = 0
        for s in range(2):
            th += mag((1 if a == s else 0) - Y[a][0]*A[0][s] - Y[a][1]*A[1][s])
        lhs = e + wv*th; lim = (wv/2).a; top = (lhs if not hasattr(lhs, 'b') else lhs.b); good = good and top <= lim; worst = max(worst, float(mp.mpf(top)/mp.mpf(wv.mid)))
    done += 1; ok += good
print("re-derived:", done, "| (3.1) holds with the natural extension at 60 digits:", ok, "| largest (e + w theta)/w:", round(worst, 5), "(limit 0.5)")
