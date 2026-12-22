# 7-1 査読：RN の対応と、一般の gamma での w->w_c+, w->w_m- の極限。 python3 -I check_limits_7_1.py（要 mpmath、python-flint）
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=[sys.argv[0],"x"]
import mpmath as mp
from check_main_points_7_1 import structure
from fractions import Fraction as F
mp.mp.dps=30
print('RN: static r=q, sigma: r^3-6r^2+9qr-4q^2, photon r^2-3r+2q')
for q in (1.05,1.12,1.13,1.2,1.249,1.251):
    s=[mp.nstr(r.real,6) for r in mp.polyroots([1,-6,9*q,-4*q*q],maxsteps=500,extraprec=200) if abs(mp.im(r))<1e-12]; d=9-8*q
    print(q,'Q/M=%.4f'%q**.5,'sigma roots',s,'photon',[round((3-d**.5)/2,4),round((3+d**.5)/2,4)] if d>0 else None)
def typ(w,g): return structure(w,w*g)
def bis(g,lo,hi,test):
    for _ in range(50):
        m=(lo+hi)/2
        if test(typ(m,g)[0]): lo=m
        else: hi=m
        lo,hi=F(lo).limit_denominator(10**18),F(hi).limit_denominator(10**18)
    return lo,hi
R={'I-inf':0,'S-P|I-inf':1,'S-O|I-inf':2,'S-inf':3}
for g in (F(1,16),F(1,8),F(1),F(9,2),F(8)):
    out=[]
    for k in (0,1,2):
        lo,hi=bis(g,F(1,1000),F(8,5),lambda t:(len(t)>1 and R[t[3]]<=k))
        eps=F(1,10**9)
        l=typ(lo-eps,g)[1]; h=typ(hi+eps,g)[1]
        f=lambda W:{a:round(float(b.mid()),5) for a,b in W.items()}
        out.append((round(float(lo),7),f(l),f(h)))
    print('gamma',float(g),out)
