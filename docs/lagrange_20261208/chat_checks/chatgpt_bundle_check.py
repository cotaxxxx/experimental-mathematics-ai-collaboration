"""chat audit: independent checks of the ChatGPT Lagrange bundle formulas (DIAGNOSTIC_ONLY).
(1) point boxes: interval gradient / f contain chat's own float values.
(2) attack: boxes that contain a true root must never be excluded (FAR/NEAR/SIGN) by either variant."""
import sys, math, random
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
from src.problem import classify_box, natural_gradient, axis_value
from src.intervals import UndefinedInterval
def grad(x,y,m):
    a=math.hypot(x+m,y); b=math.hypot(x-1+m,y)
    return x-(1-m)*(x+m)/a**3-m*(x-1+m)/b**3, y*(1-(1-m)/a**3-m/b**3)
def fax(x,m): return grad(x,0.0,m)[0]
def bis(lo,hi,m):
    for _ in range(200):
        mid=(lo+hi)/2
        if fax(mid,m)>0: hi=mid
        else: lo=mid
    return (lo+hi)/2
random.seed(20261208); R=lambda v:F(v).limit_denominator(10**9)
bad=0; n1=0
for _ in range(3000):
    m=R(10**random.uniform(-4,math.log10(.5))); x=R(random.uniform(-2,2)); y=R(random.uniform(-2,2))
    box=((x,x),(y,y),(m,m))
    try: (fx,fy),_=natural_gradient(box)
    except UndefinedInterval: continue
    gx,gy=grad(float(x),float(y),float(m)); tol=1e-9*(1+abs(gx)+abs(gy))
    bad+= not (float(fx.lo)-tol<=gx<=float(fx.hi)+tol and float(fy.lo)-tol<=gy<=float(fy.hi)+tol)
    if abs(float(x+m))>1e-3 and abs(float(x+m-1))>1e-3:
        f=axis_value(x,m); g=fax(float(x),float(m)); bad+= not (float(f.lo)-1e-9*(1+abs(g))<=g<=float(f.hi)+1e-9*(1+abs(g)))
    n1+=1
print('point checks',n1,'violations',bad)
ex=0; n2=0
for _ in range(4000):
    mf=10**random.uniform(-4,math.log10(.5)); e=1e-12
    roots=[(bis(-mf+e,1-mf-e,mf),0.0),(bis(1-mf+e,3,mf),0.0),(bis(-3,-mf-e,mf),0.0),(.5-mf,math.sqrt(3)/2),(.5-mf,-math.sqrt(3)/2)]
    rx,ry=random.choice(roots); w=10**random.uniform(-6,-0.5)
    a=random.uniform(0.05,0.95); b=random.uniform(0.05,0.95); c=random.uniform(0.05,0.95); wm=min(w,mf-1e-4,0.5-mf)
    if wm<=0: continue
    box=((R(rx-a*w),R(rx+(1-a)*w)),(R(ry-b*w),R(ry+(1-b)*w)),(R(max(1e-4,mf-c*wm)),R(min(.5,mf+(1-c)*wm))))
    if not (box[2][0]>=F(1,10000) and box[2][1]<=F(1,2)): continue
    for v in ('common','naive','geo'):
        try: r=classify_box(box,v)
        except UndefinedInterval: r=None
        if r is not None: ex+=1; print('EXCLUDED ROOT BOX',v,r['kind'],[[float(p) for p in q] for q in box])
    n2+=1
print('root-box attacks',n2,'wrong exclusions',ex)
