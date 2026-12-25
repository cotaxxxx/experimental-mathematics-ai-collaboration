"""Floating-point check (30 digits, no guarantee): thin-disc expansion of C_z(lambda) and its leading root."""
import mpmath as mp
mp.mp.dps=30
def C(l):
    # split off the flat part pi^2/4*(1/3-t), whose integral is exactly 0
    def h(x):
        t=x*x;d=1-t+l*l*t;e=t+l*l*(1-t);g=l/mp.sqrt(d*e);g=min(g,mp.mpf(1));a=mp.acos(g);f=a*a
        b=2*g*a/mp.sqrt(1-g*g) if g<1 else mp.mpf(2)
        return t*(b-f-b*l*l/d)+f/3-mp.pi**2/4*(mp.mpf(1)/3-t)
    p=[mp.mpf(0)]+[l*mp.mpf(4)**k for k in range(-1,40) if l*mp.mpf(4)**k<.5]+[mp.mpf('.7')]+[1-l*l*mp.mpf(4)**k for k in range(39,-3,-1) if l*l*mp.mpf(4)**k<.25]+[mp.mpf(1)]
    return mp.quad(h,sorted(p),maxdegree=7)
print('lambda, C_z/lambda, (pi/3)(5-ln(1/lambda)), difference/lambda')
for k in range(2,9):
    l=mp.mpf(10)**-k;a=C(l)/l;b=mp.pi/3*(5-mp.log(1/l));print(mp.nstr(l,3),mp.nstr(a,14),mp.nstr(b,14),mp.nstr((a-b)/l,10))
r=mp.findroot(C,(mp.mpf('.0079'),mp.mpf('.00794')),solver='anderson',tol=1e-24)
print('root',mp.nstr(r,16),'e^-5',mp.nstr(mp.exp(-5),12),'ratio',mp.nstr(r/mp.exp(-5),8))
# next order: difference/lambda ~ A L^2 + B L + D
L=[mp.log(10)*k for k in(5,6,7)];y=[(C(mp.exp(-x))/mp.exp(-x)-mp.pi/3*(5-x))/mp.exp(-x) for x in L]
s=mp.lu_solve(mp.matrix([[x*x,x,1] for x in L]),mp.matrix(y));print('fit L^2,L,1:',[mp.nstr(v,10) for v in s])
q=mp.findroot(lambda l:mp.pi/3*(5-mp.log(1/l))+l*(s[0]*mp.log(1/l)**2+s[1]*mp.log(1/l)+s[2]),mp.mpf('.0079'));print('second-order root',mp.nstr(q,10))
# scale invariance: the integrand uses only ratios of the half axes
