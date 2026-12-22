# Audit: (1) U=U'=0 <=> C2=0 at a light ring (independent of a); (2) sigma=-r^2 C2 (rk-a)^2 at U=0; (3) static ring outside ergoregion iff w>w_e; (4) no conflict with measured cells.
from decimal import Decimal as D, getcontext
import csv
getcontext().prec=50
def B(r,w,g): t=g*w; return -3*r**5+6*w*r**3+15*t*r*r+w*w*r+3*w*t
def parts(r,w,g):
    S=r**3+w*(r+g); A=r**3-w*r-2*g*w; H=r**3-2*r*r+w*r+g*w; return S,A,H*S-r*r*A
def U(r,w,g,a,s): S,A,P=parts(r,w,g); return r*r*(P+2*s*a*S*A.sqrt())/S**2
def root(f,lo,hi):
    p=f(lo)>0
    for _ in range(160):
        m=(lo+hi)/2
        if (f(m)>0)==p: lo=m
        else: hi=m
    return (lo+hi)/2
def rS(w,g): return root(lambda r:parts(r,w,g)[1],D("1e-3"),D(20))
def we(g): r=(2-3*g+(9*g*g+20*g+4).sqrt())/4; return r,r**3/(r+2*g)
def light_fold(w,g):
    r=root(lambda r:B(r,w,g),D("1e-3"),D(20)); S,A,P=parts(r,w,g); a=-P/(2*S*A.sqrt()) if A>0 else None; return r,a   # signed a
h=D(10)**-15; worst=D(0); vals=[]
for g in (D("4.5"),D(0)):
    for q in range(1,33):
        w=D(q)/20; r,a=light_fold(w,g)
        if a is None or abs(a)>D("1.25"): continue
        d=(U(r+h,w,g,a,1)-U(r-h,w,g,a,1))/(2*h); worst=max(worst,abs(U(r,w,g,a,1)),abs(d)); vals.append((str(g),str(w),f"{r:.4f}",f"{a:.4f}"))
print("double light ring: max |U|,|U'| = %.1e"%worst, len(vals)); print(vals[:4],vals[-3:])
import random; rng=random.Random(5); e=D(0)
for _ in range(500):   # (2)
    g=rng.choice([D("4.5"),D(0)]); w=D(rng.randint(1,1600))/1000; r=rS(w,g)+D(rng.randint(1,4000))/1000; S,A,P=parts(r,w,g); a=-P/(2*S*A.sqrt())
    m=r**3/S; k=r*A.sqrt()/S; De=r*r+a*a-2*m*r; M=r**6-6*r**5+6*w*r**4+(11*g*w+2*w)*r**3-3*w*w*r*r-9*w*w*g*r-8*(g*w)**2
    sg=r*(r*M+a*a*B(r,w,g)+8*a*r*A*A.sqrt())/S**3; C2=-B(r,w,g)/(r*S**3); x=-r*r*C2*(r*k-a)**2; e=max(e,abs(sg-x)/(1+abs(x)))
print("sigma at light ring: max rel err %.1e"%e)
for g in (D("4.5"),D(0)):
    r,w=we(g); print("w_e",g,f"r={r:.6f} w={w:.10f}","U=0 there:",f"{parts(r,w,g)[2]:.1e}", "below/above:",parts(rS(w*D('.99'),g),w*D('.99'),g)[2]>0,parts(rS(w*D('1.01'),g),w*D('1.01'),g)[2]>0)
for m,g in(("main",D("4.5")),("check",D(0))):
    w0=float(we(g)[1]); bad=0;c={0:0,1:0}; lf=0
    for b in("primary","check"):
        for x in csv.DictReader(open(f"../result_7_2/{b}/cells_{m}.csv")):
            if x["status"]=="MEASURED":
                i=int(x["i"]); n=int(x["n"]); bad+= (n==1 and not i/40>w0) or (n==0 and not (i+1)/40<w0)
    print(m,"cells contradicting n=1 iff w>w_e:",bad)
