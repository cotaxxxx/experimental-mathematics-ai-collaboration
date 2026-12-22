# Audit: Codex's scan expressions (retyped from reading model.py) against the design definitions. Own code; 50-digit Decimal.
from decimal import Decimal as D, getcontext
import random
getcontext().prec=60
q=lambda x:x.sqrt()
def base(r,w,a,g,s):       # design: K,U,sigma from m(r) with exact Taylor coefficients
    S=[r**3+w*(r+g),3*r*r+w,3*r]; i0=1/S[0]; i1=-S[1]*i0*i0; i2=-(S[1]*i1+S[2]*i0)*i0
    c=[r*r*i0, 2*r*i0+r*r*i1, i0+2*r*i1+r*r*i2]; m=r*c[0]
    C1=2*c[2]+3*c[1]/r; C2=2*i2+3*i1/r; K=(m-r*(c[0]+r*c[1]))/r; De=r*r+a*a-2*m*r
    k=s*q(K); U=De-(r*k-a)**2; return S[0],De,K,U,-C1*De+(r*k-a)**2*(C1-r*r*C2)
def fld(r,w,g):
    x=w/r**2; y=g*x/r; return x,y,1+x+y,1-(x+2*y),-3+6*x+15*y+x*(x+3*y),1-(6*x+20*y)+x*(x+4*y)
def H(r,w,a,g): return (r-1)**2-1+a*a+w*(1+g/r)*(1+a*a/r**2)
def dH(r,w,a,g): return 2*(r-1)-w*(g+(2+3*g/r)*a*a/r)/r**2
def Q(r,w,a,g): return fld(r,w,g)[3]
def dQ(r,w,a,g): return w*(2+6*g/r)/r**3
def u(r,w,a,g,s):
    x,y,P,Qq,J,_=fld(r,w,g); return (r-3+2*w/r+(2*g-1)*x+r*(x+y)**2)*q(r)/(P*q(Qq))+2*s*a
def du(r,w,a,g,s):
    x,y,P,Qq,J,_=fld(r,w,g); return -q(r)*J*(1-(1+3*x+4*y)/(r*P**2))/(2*Qq*q(Qq))
def Z(r,w,a,g,s):
    x,y,P,Qq,J,_=fld(r,w,g); B=3+(g/r)*(9+8*g/r)
    return q(r)*(r-6+6*w/r+(11*g+2)*x-w**2/r**3*B+a*a/r*J)/(Qq*q(Qq))+8*s*a
def dZ(r,w,a,g,s):
    L=fld(r,w,g); return 3*H(r,w,a,g)*L[5]/(2*r*q(r)*L[3]**2*q(L[3]))
def tform(t,b,a,g,s):
    r=b+t*t; z0=1/(1+t*t/b); d=g/(b+2*g); c=1-2*d; x,y=c*z0**2,d*z0**3; P=1+x+y; z=1+z0+2*d*z0**2; J=-3+6*x+15*y+x*(x+3*y)
    return 1-(3+x)/(r*P**2)+2*s*a*t*q(z)/(r**2*P), 2*J*(s*a*P/q(z)-t)/(r**2*P**3)
rng=random.Random(72); E=D(0); n=0; h=D(10)**-18
def rel(a,b): 
    global E; E=max(E,abs(a-b)/(1+abs(a)+abs(b)))
Ed=D(0)
def dif(f,fp,x):
    global Ed; Ed=max(Ed,abs((f(x+h)-f(x-h))/(2*h)-fp)/(1+abs(fp)))
while n<2000:
    g=rng.choice([D(0),D("4.5")]); a=D(rng.randint(0,1280))/1024; b=D(rng.randint(40,2300))/1000; w=b**3/(b+2*g)
    if w>D("1.6"): continue
    r=b+D(rng.randint(1,12000))/1000; s=rng.choice([1,-1]); S,De,K,U,sg=base(r,w,a,g,s); x,y,P,Qq,J,L=fld(r,w,g); T=r**3-w*(r+2*g); F=K/r**2
    rel(H(r,w,a,g),P*De); rel(Qq,T/r**3); rel(K,r*r*T/S**2); rel(u(r,w,a,g,s),U/(r*r*q(F))); rel(Z(r,w,a,g,s),sg*S**3/(r*r*T*q(T)))
    t=q(r-b); p,dp=tform(t,b,a,g,s); rel(p,U/r**2); dif(lambda v:tform(v,b,a,g,s)[0],dp,t)
    dif(lambda v:H(v,w,a,g),dH(r,w,a,g),r); dif(lambda v:Q(v,w,a,g),dQ(r,w,a,g),r)
    dif(lambda v:u(v,w,a,g,s),du(r,w,a,g,s),r); dif(lambda v:Z(v,w,a,g,s),dZ(r,w,a,g,s),r); n+=1
print("points",n,"max relative error, values %.1e, derivatives %.1e"%(E,Ed))
