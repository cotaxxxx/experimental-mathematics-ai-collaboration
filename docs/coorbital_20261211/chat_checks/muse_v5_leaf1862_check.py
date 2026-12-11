"""chat audit: the one N=4 solver-v5 excluded leaf (id 1862) that muse_v5_result_recheck.py could not confirm with
float margins. It lies 1.2e-9 from the 60-120 root (its sibling 1776 is the certified box). Own Krawczyk in mpmath
intervals (40 digits). Not a proof. usage: python3 -I muse_v5_leaf1862_check.py <examples/coorbital-check>"""
import sys, json
from mpmath import iv, mp, mpf, matrix
mp.dps = 40; iv.dps = 40
recs = {}
for l in open(sys.argv[1] + "/runs/v5/n4_solver/ledger.jsonl"):
    r = json.loads(l); recs[r["id"]] = r
r = recs[1862]; N = 4; m = 3; PI = iv.pi
lo = [mpf(v) for v in r["lo"]]; hi = [mpf(v) for v in r["hi"]]; PIm = mp.pi
print("sibling of 1862:", [(k, v["status"]) for k, v in recs.items() if v["parent"] == r["parent"]])
print("root (pi/3, 2pi/3, 2pi/3) inside leaf:", all(lo[k] <= v <= hi[k] for k, v in enumerate([PIm/3, 2*PIm/3, 2*PIm/3])), "; g3 lower end - 2pi/3 =", mp.nstr(lo[2]-2*PIm/3, 5))
def fI(t): s = iv.sin(t/2); return iv.sin(t) - iv.cos(t/2)/(4*s**2)
def fpI(t): s = iv.sin(t/2); return iv.cos(t) + 1/(4*s**3) - 1/(8*s)
def pos(g):
    a = [g[0]*0]
    for v in g: a.append(a[-1]+v)
    return a
X = [iv.mpf([lo[k], hi[k]]) for k in range(m)]; x = [iv.mpf((lo[k]+hi[k])/2) for k in range(m)]
gx = x + [2*PI - sum(x)]; gX = X + [2*PI - sum(X)]
ax = pos(gx[:-1]); aX = pos(gX[:-1])
def d(a, i, j): return a[j]-a[i] + (2*PI if j < i else 0)
Fx = [sum(fI(d(ax, i, j)) for j in range(N) if j != i) for i in range(1, N)]
J = [[sum(((1 if j > t else 0)-(1 if i > t else 0))*fpI(d(aX, i, j)) for j in range(N) if j != i) for t in range(m)] for i in range(1, N)]
Y = matrix([[J[i][t].mid for t in range(m)] for i in range(m)])**-1
Yi = [[iv.mpf(Y[i, k]) for k in range(m)] for i in range(m)]
K = []
for i in range(m):
    v = x[i] - sum(Yi[i][k]*Fx[k] for k in range(m))
    for t in range(m):
        e = (1 if i == t else 0) - sum(Yi[i][k]*J[k][t] for k in range(m)); v += e*(X[t]-x[t])
    K.append(v)
for i in range(m): print(f"K[{i}] = [{mp.nstr(K[i].a, 17)}, {mp.nstr(K[i].b, 17)}]   leaf [{mp.nstr(lo[i], 17)}, {mp.nstr(hi[i], 17)}]")
print("K disjoint from the leaf (exclusion confirmed):", any(K[i].b < lo[i] or K[i].a > hi[i] for i in range(m)))
