"""Audit (chat) of Muse's N=7 check bundle, prereg stage.
Own code; does not import or run any bundle code. Reads PLAN_INPUTS.json as data only.
Usage: python3 -I muse_n7_bundle_recheck.py <path to PLAN_INPUTS.json>
"""
import json, sys, itertools
from mpmath import mp, mpf, sin, cos, pi, matrix, det, findroot, nstr
mp.dps = 40

def f(t):
    s = sin(t/2)
    return sin(t)*(1 - 1/(8*abs(s)**3))

def fp(t):  # derivative, own formula from f = sin t - cos(t/2)/(4 sin^2(t/2)) for t in (0,2pi)
    s = sin(t/2)
    return cos(t) + 1/(4*s**3) - 1/(8*s)

def check_fp():
    # compare analytic fp with numerical derivative of f
    for t in [mpf('0.5'), mpf('1.2'), mpf('2.5'), mpf('4.0'), mpf('5.5')]:
        num = (f(t+mpf('1e-15'))-f(t-mpf('1e-15')))/mpf('2e-15')
        assert abs(num-fp(t)) < mpf('1e-10'), (t, num, fp(t))

def angles(g):
    a=[mpf(0)]
    for x in g[:-1]: a.append(a[-1]+x)
    return a

def F_all(a):
    N=len(a)
    return [sum(f((a[j]-a[i]) % (2*pi)) for j in range(N) if j!=i) for i in range(N)]

def jac_reduced(a):
    N=len(a); m=N-1; J=matrix(m,m)
    for i in range(1,N):
        for j in range(N):
            if j==i: continue
            d=(a[j]-a[i]) % (2*pi)
            if j>=1: J[i-1,j-1]+=fp(d)
            J[i-1,i-1]-=fp(d)
    return J

def canon(gdeg):
    n=len(gdeg); best=None
    for seq in (gdeg, gdeg[::-1]):
        for k in range(n):
            c=tuple(round(float(x),4) for x in seq[k:]+seq[:k])
            best = c if best is None or c<best else best
    return best

def axis_types(g):
    """reflection axes of the gap cycle: through a satellite (between gaps k-1,k) or through a gap midpoint"""
    n=len(g); out=[]
    gd=[float(x) for x in g]
    for k in range(n):  # axis through satellite k: gaps k.. and k-1 backwards equal
        if all(abs(gd[(k+i)%n]-gd[(k-1-i)%n])<1e-9 for i in range(n)): out.append(("sat",k))
    for k in range(n):  # axis through midpoint of gap k
        if all(abs(gd[(k+i)%n]-gd[(k-i)%n])<1e-9 for i in range(n)): out.append(("gap",k))
    return out

def main(path):
    check_fp()
    P=json.load(open(path))
    cands=P["candidates_rad"]["7"]
    print("theta_a check: fp(1.88)=%s fp(1.90)=%s" % (nstr(fp(mpf('1.88')),6), nstr(fp(mpf('1.90')),6)))
    th_a=findroot(fp, mpf('1.89')); print("theta_a =", nstr(th_a,12))
    keys=set(); bound=2*pi/21
    for c in cands:
        g=[mpf(x) for x in c["gaps"]]
        s=sum(g)-2*pi
        a=angles(g)
        r=max(abs(x) for x in F_all(a))
        d=abs(det(jac_reduced(a)))
        # polish with own Newton from the given point (free angles 1..6)
        def sys_(*x):
            aa=[mpf(0)]+list(x); return F_all(aa)[1:]
        root=findroot(sys_, a[1:], tol=mpf('1e-30'))
        aa=[mpf(0)]+[root[i] for i in range(6)]
        gg=[(aa[(i+1)%7]-aa[i]) % (2*pi) for i in range(7)]
        dmax=max(abs(gg[i]-g[i]) for i in range(7))
        gdeg=[x*180/pi for x in g]
        k=canon(gdeg); keys.add(k)
        print(f"{c['label']:12s} sum-2pi={nstr(s,3):>9s} max|F|={nstr(r,3):>9s} |detJ|={nstr(d,6):>10s} "
              f"polish shift={nstr(dmax,3):>9s} min gap={nstr(min(gdeg),8)} deg (>= {nstr(bound*180/pi,8)}: {min(g)>=bound}) "
              f"max gap={nstr(max(gdeg),8)} axes={axis_types(g)}")
    print("distinct classes among candidates:", len(keys), "of", len(cands))
    # ledger size estimate from N=6 v5 solver run: 72,572,066 bytes for 258,505 decisions
    bpd=72572066/258505
    print("ledger bytes per decision (N=6 v5 solver): %.1f" % bpd)
    for dec in (2e6, 8e6, 20e6):
        print("  %.0e decisions -> ledger ~ %.2f GB (x7/6 for one more coordinate: %.2f GB)" % (dec, dec*bpd/1e9, dec*bpd*7/6/1e9))

if __name__=="__main__":
    main(sys.argv[1])
