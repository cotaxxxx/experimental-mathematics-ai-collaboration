import sympy as sp, random
from fractions import Fraction as F
x,y,m=sp.symbols('x y mu',real=True)
r1=sp.sqrt((x+m)**2+y**2); r2=sp.sqrt((x-1+m)**2+y**2)
Om=(x**2+y**2)/2+(1-m)/r1+m/r2
gx,gy=sp.diff(Om,x),sp.diff(Om,y)
# gradient formulas
print('grad', sp.simplify(gx-(x-(1-m)*(x+m)/r1**3-m*(x-1+m)/r2**3)), sp.simplify(gy-y*(1-(1-m)/r1**3-m/r2**3)))
# (B),(C) constants
print('B', F(5,54)+F(1,8)-F(1,2), 'C', F(5,4)+F(16,9), F(109,576)-1, 'ratio6', F(3**6*9,2) < 4**6)
# (E1) Hessian at L4
s={x:sp.Rational(1,2)-m,y:sp.sqrt(3)/2}
H=sp.hessian(Om,(x,y)).subs(s)
print('E1', [sp.simplify(e) for e in H], sp.factor(sp.simplify(H.det())))
print('L4 grad', sp.simplify(gx.subs(s)), sp.simplify(gy.subs(s)))
# (E2) on-axis: Oxx=1+2S, Oyy=1-S
S=(1-m)/sp.Abs(x+m)**3+m/sp.Abs(x-1+m)**3
Hx=sp.hessian(Om,(x,y)).subs(y,0)
for mv,xv in ((sp.Rational(1,10),sp.Rational(1,3)),(sp.Rational(1,100),sp.Rational(3,2)),(sp.Rational(2,5),-sp.Rational(7,5))):
    d={m:mv,x:xv}; print('E2', sp.simplify(Hx[0,0].subs(d)-(1+2*S).subs(d)), sp.simplify(Hx[1,1].subs(d)-(1-S).subs(d)), Hx[0,1].subs(d))
# numeric attack on (A)(B)(C): radial dot products must keep the claimed sign
import math
random.seed(1); bad=0
def g(X,Y,M):
    a=math.hypot(X+M,Y); b=math.hypot(X-1+M,Y)
    return X-(1-M)*(X+M)/a**3-M*(X-1+M)/b**3, Y*(1-(1-M)/a**3-M/b**3)
for _ in range(400000):
    M=10**random.uniform(-4,math.log10(.5)); t=random.uniform(0,2*math.pi)
    R=2*10**random.uniform(0,2); X,Y=R*math.cos(t),R*math.sin(t); G=g(X,Y,M); bad+= not (X*G[0]+Y*G[1]>=R*(R-1)*(1-1e-12))
    r=random.uniform(1e-6,1/3); G=g(-M+r*math.cos(t),r*math.sin(t),M); bad+= not (r*(r*math.cos(t)*G[0]+r*math.sin(t)*G[1])<=-61/216+1e-12)
    r=random.uniform(1e-3,1)*math.sqrt(M)/4; G=g(1-M+r*math.cos(t),r*math.sin(t),M); bad+= not (r*(r*math.cos(t)*G[0]+r*math.sin(t)*G[1])<=-467*M/576+1e-15)
print('violations',bad)
