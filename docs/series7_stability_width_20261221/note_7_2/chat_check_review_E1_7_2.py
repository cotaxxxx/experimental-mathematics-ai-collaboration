# Audit's own check of review point E1/E2 (reviewer's scripts not run). Exact signs at points; outward intervals over rectangles; counts.
import csv,math
from fractions import Fraction as F
from collections import Counter
# --- exact: signs from the design definitions K,U,sigma (not the cleared polynomials). x+y*k with k=sqrt(K)
def sgn(x): return (x>0)-(x<0)
def sq(x,y,K): return sgn(x) if y==0 or sgn(x)==sgn(y) else sgn(y) if x==0 else sgn(x)*sgn(x*x-y*y*K)
def signs(r,w,a,g):
    S=r**3+w*(r+g); p=[S,3*r*r+w,6*r]; i0=1/S; i1=-p[1]*i0**2; i2=2*p[1]**2*i0**3-p[2]*i0**2
    m=r**3*i0; n0=r*r*i0; n1=2*r*i0+r*r*i1; n2=2*i0+4*r*i1+r*r*i2
    C1=n2+3*n1/r; C2=i2+3*i1/r; K=(m-r*(n0+r*n1))/r; D=r*r+a*a-2*m*r; X=C1-r*r*C2
    return D>0,K>0,sq(D-r*r*K-a*a,2*r*a,K),sq(-C1*D+(r*r*K+a*a)*X,-2*r*a*X,K)
for g,w,a,R in ((0,F(1,40),F(5,4),(F(1,5),F(2,5),1)),(0,F(1,40),F(1),(F(1,5),F(2,5),1)),(F(9,2),F(1,1000),F(5,4),(F(1,4),F(1,2),1)),(F(9,2),F(1,1000),F(1),(F(1,4),F(1,2),1))):
    v=[signs(F(r),w,a,F(g)) for r in R]; print("exact",g,w,a,v,"two bands:",[x[2:] for x in v]==[(1,1),(1,-1),(1,1)])
# --- intervals (own, nextafter) on rectangles
dn=lambda x:math.nextafter(x,-math.inf); up=lambda x:math.nextafter(x,math.inf)
class I:
    def __init__(s,l,h=None): s.l=float(l); s.h=float(l if h is None else h)
    def __add__(s,o): o=o if isinstance(o,I) else I(o); return I(dn(s.l+o.l),up(s.h+o.h))
    __radd__=__add__
    def __neg__(s): return I(-s.h,-s.l)
    def __sub__(s,o): return s+(-(o if isinstance(o,I) else I(o)))
    def __rsub__(s,o): return I(o)-s
    def __mul__(s,o):
        o=o if isinstance(o,I) else I(o); q=[s.l*o.l,s.l*o.h,s.h*o.l,s.h*o.h]; return I(dn(min(q)),up(max(q)))
    __rmul__=__mul__
def rt(x): return I(max(0,dn(math.sqrt(x.l))),up(math.sqrt(x.h)))
def UG(r,w,a,g):
    r=I(r); t=w*g; r2=r*r; r3=r2*r; S=r3+w*r+t; A=r3-w*r-2*t
    if A.l<=0: return None
    q=rt(A); P=(r3-2*r2+w*r+t)*S-r2*A; M=r3*(r3-6*r2+6*w*r+11*t+2*w)-3*w*w*r2-9*w*t*r-8*t*t; B=r2*(6*w*r+15*t-3*r3)+w*w*r+3*w*t
    return P+2*a*S*q, r*M+a*a*B+8*a*r*A*q
def proof(w0,w1,a0,a1,g,d=0):
    w,a=I(w0,w1),I(a0,a1); wc=(w0+w1)/2; s0=(2*g*wc)**(1/3) if g else math.sqrt(wc)
    rr=[s0*(1.02+.02*k) for k in range(120)]; st=[(x,UG(x,w,a,g)) for x in rr]; good=lambda z:z and z[0].l>0 and z[1].l>0
    i=next((k for k,(x,z) in enumerate(st) if good(z)),None); ok=False
    if i is not None:
        j=next((k for k in range(i,len(st)) if st[k][1] and st[k][1][1].h<0 and st[k][1][0].l>0),None)
        ok=j is not None and any(good(UG(x,w,a,g)) for x in (1.,1.3,1.6,2.))
    if ok: return 1,0
    if d>=22: return 0,1
    if (w1-w0)/w0>(a1-a0)*2: m=(w0+w1)/2; L=((w0,m,a0,a1),(m,w1,a0,a1))
    else: m=(a0+a1)/2; L=((w0,w1,a0,m),(w0,w1,m,a1))
    z=[proof(*x,g,d+1) for x in L]; return sum(x[0] for x in z),sum(x[1] for x in z)
print("gamma 0  w[.01,.025] a[1,1.25] boxes proved/failed",proof(.01,.025,1.,1.25,0.))
print("gamma 9/2 w[.0005,.001] a[1,1.25] boxes proved/failed",proof(.0005,.001,1.,1.25,4.5))
# --- data already in the material
R="../result_7_2/"
for m,g,lim in(("main","4.5",21),("check","0.0",19)):
    E={}
    for b in("primary","check"):
        for q in csv.DictReader(open(f"{R}{b}/cells_{m}.csv")):
            if q["status"]=="MEASURED": E[int(q["i"]),int(q["j"])]=(q["e_plus"],q["e_minus"])
    key={(int(q["i"]),int(q["j"])) for q in csv.DictReader(open(f"{R}key/key_{m}.csv")) if q["status"]=="MEASURED"}
    pv=[tuple(l.strip().split(",")) for l in open(f"{R}key/preview_g{g}.csv")]
    hi=[(int(x[0]),int(x[1])) for x in pv if "|" in x[3] and int(x[1])>=lim]
    print(m,"preview centres with two prograde bands above the measured range:",len(hi),"of which a>1:",sum((j+.5)*5/256>1 for _,j in hi),"decided by any:",sum(k in E or k in key for k in hi))
    for j in(0,10,20,40,63): print("  j",j,"retro two",sum(1 for i in range(64) if (i,j) in E and "|" in E[i,j][1]),"pro two",sum(1 for i in range(64) if (i,j) in E and "|" in E[i,j][0]))
