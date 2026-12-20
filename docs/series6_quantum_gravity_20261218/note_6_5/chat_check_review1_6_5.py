import sympy as sp, mpmath as mp
mp.mp.dps=50
r,w,a,g=sp.symbols('r w a g',positive=True)
def model(gv,wv,av):
    S=r**3+wv*(r+gv); m=r**3/S
    D=r**2+av**2-2*m*r; G=r*sp.diff(D,r)-4*D
    return S,m,D,G
# A1: w=9/80, a=515/512, gamma=9/2: F_- roots and photon angular velocity
wv,av,gv=sp.Rational(9,80),sp.Rational(515,512),sp.Rational(9,2)
S,m,D,G=model(gv,wv,av)
Fm=sp.lambdify(r,G+4*av*sp.sqrt(D),'mpmath'); fD=sp.lambdify(r,D,'mpmath')
gtp=-2*m*av/r; gpp=r**2+av**2+2*m*av**2/r
Om=sp.lambdify(r,(-gtp - sp.sqrt(D))/gpp,'mpmath')   # sigma=-1 branch: (-g_tphi - sqrt(Delta))/g_phiphi  (equatorial: sqrt(-det)=sqrt(Delta))
for lo,hi in ((1.057,1.058),(3.903,3.904)):
    x=mp.findroot(Fm,(mp.mpf(lo)+mp.mpf(hi))/2)
    print('A1 F- root',mp.nstr(x,10),'Delta',mp.nstr(fD(x),6),'Omega_ph(-)',mp.nstr(Om(x),8))
# A2 exact: gamma=0, w=3402/28561, a=189/169, r=63/169
wv,av=sp.Rational(3402,28561),sp.Rational(189,169); rv=sp.Rational(63,169)
S,m,D,G=model(0,wv,av)
K2=sp.simplify((m-r*sp.diff(m,r))/r)
Fm=G+4*av*sp.sqrt(D)
print('A2 k^2',sp.nsimplify(K2.subs(r,rv)),'sqrtD',sp.sqrt(D.subs(r,rv)),'F-',sp.simplify(Fm.subs(r,rv)),"F-'",sp.simplify(sp.diff(Fm,r).subs(r,rv)),'r-ak',sp.simplify(rv-av*sp.sqrt(K2.subs(r,rv))))
# A4: Kerr a>1 Delta>0; F-(1) at w=0
av=sp.Rational(11,10); S,m,D,G=model(0,0,av)
print('A4 F-(1) w=0:',sp.N((G+4*av*sp.sqrt(D)).subs(r,1)),' formula',sp.N(4*sp.sqrt(av**2-1)*(av-sp.sqrt(av**2-1))))
# A5: w=0, a=sqrt(32/27), r=2/3 plus branch: u, E, E', E''
av=sp.sqrt(sp.Rational(32,27)); S,m,D,G=model(0,0,av)
k=sp.sqrt((m-r*sp.diff(m,r))/r); Omg=k/(r+av*k)
gtt=-(1-2*m/r); gtp=-2*m*av/r; gpp=r**2+av**2+2*m*av**2/r
u=-(gtt+2*gtp*Omg+gpp*Omg**2); E=-(gtt+gtp*Omg)/sp.sqrt(u)
rv=sp.Rational(2,3)
print('A5 u',sp.nsimplify(sp.simplify(u.subs(r,rv))),'E',sp.simplify(E.subs(r,rv)),"E'",sp.simplify(sp.diff(E,r).subs(r,rv)),"E''",sp.nsimplify(sp.simplify(sp.diff(E,r,2).subs(r,rv))))
