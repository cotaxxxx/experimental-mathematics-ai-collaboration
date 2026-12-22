"""Exact proof that the type of cell (1,0) is (I,inf), and exact brackets at gamma=9/2."""
from fractions import Fraction as F
import random, sys
from exact_curves_7_1 import build, strip, ev, POL, dx
E=build(); fac={'w':{(1,0):F(1)},'t':{(0,1):F(1)},'DH':E['discH'],'DA':E['discA']}
DP=strip(E['discP'],fac)[0]; DM=strip(E['discM'],fac)[0]; DH=E['discH']
class I:
    def __init__(s,a,b=None): s.a=F(a); s.b=F(a if b is None else b)
    def __add__(s,o): o=o if isinstance(o,I) else I(o); return I(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __mul__(s,o):
        o=o if isinstance(o,I) else I(o); v=[x*y for x in(s.a,s.b) for y in(o.a,o.b)]; return I(min(v),max(v))
    __rmul__=__mul__
    def __neg__(s): return I(-s.b,-s.a)
    def __sub__(s,o): return s+(-(o if isinstance(o,I) else I(o)))
    def __rsub__(s,o): return I(o)+(-s)
w,g=I(F(1,40),F(1,20)),I(0,F(1,8)); t=w*g
def rng(c,a,b):
    r=I(0); x=I(a,b)
    for k in reversed(c): r=r*x+k
    return r
def all_sign(c,a,b,s,n=400):
    d=(F(b)-F(a))/n
    return all((lambda r:(r.a>0) if s>0 else (r.b<0))(rng(c,a+k*d,a+(k+1)*d)) for k in range(n))
H=[t,w,-2,1]; A=[-2*t,-w,0,1]; P=[t*t,2*w*t,w*w,2*t-w,2*w,-3,1]; M=[-8*t*t,-9*w*t,-3*(w*w),11*t+2*w,6*w,-6,1]
print('H<0 at x=1:',rng(H,1,1).b<0,'| A>0 on [1,8]:',all_sign(A,1,8,1))
print('H<0 on [1,19/10]:',all_sign(H,1,F(19,10),-1),'| H\'>0 on [19/10,8]:',all_sign(dx(H),F(19,10),8,1))
print('P<0 on [1,14/5]:',all_sign(P,1,F(14,5),-1),'| P\'>0 on [14/5,8]:',all_sign(dx(P),F(14,5),8,1),'| P>0 at 8:',rng(P,8,8).a>0)
print('M<0 on [1,28/5]:',all_sign(M,1,F(28,5),-1),'| M\'>0 on [28/5,8]:',all_sign(dx(M),F(28,5),8,1),'| M>0 at 8:',rng(M,8,8).a>0)
# x>=8: leading term dominates
print('x>=8 bounds: H',1-F(2,8)>0,' P',1-F(3,8)-w.b/F(8)**3>0,' M',1-F(6,8)-3*w.b**2/F(8)**4-9*w.b*t.b/F(8)**5-8*t.b**2/F(8)**6>0)
print('P>0 at 28/5 (P root < M root):',rng(P,F(28,5),F(28,5)).a>0)
G=F(9,2)
for n,p,lo,hi in (('H',DH,F(1,5),F(21,100)),('P',DP,F(28,100),F(3,10)),('M',DM,F(43,100),F(46,100))):
    f=lambda z:ev(p,z,z*G); s=f(lo); assert s*f(hi)<0
    for _ in range(40):
        m=(lo+hi)/2
        if f(m)*s>0: lo=m
        else: hi=m
    print('gamma=9/2',n,float(lo),float(hi))
for _ in range(100):  # derivative: sigma' = -(x f'/2) p'' when p=p'=0
    x,f1,f3=[F(random.randint(1,99),7) for _ in range(3)]; f=x*f1/2; f2=f1/x
    s1=3*f1*f1+3*f*f2-2*f1*f1-4*x*f1*f2+f*f2+x*f1*f2+x*f*f3
    assert s1==-(x*f1/2)*(-x*f3)   # p''=-x f'''
print("sigma' identity OK")
