# chat reference for the two leaves of Astra's check result on which the reader did not confirm the producer:
# true tangent (leaf 10, RISING) and curvature (leaf 44, CONCAVE) along the equilibrium curve h = R(x, h),
# from the defining integrals (mpmath), sampled across each leaf.  A sample is not a proof.
import mpmath as mp
mp.mp.dps=20
def IJ(x,y):
    D=lambda u: mp.sqrt((1+u)*(y+u)*(x+u))
    I=mp.quad(lambda u:u/((1+u)*(x+u)*D(u)),[0,x,1,10,100,mp.inf])
    J=mp.quad(lambda u:u/((y+u)*(x+u)*D(u)),[0,x,1,10,100,mp.inf])
    return I,J
k=lambda x: x*(1-x)/(3+x)
def R(x,h): I,J=IJ(x,x+k(x)*h); return I/J
def hstar(x):
    h=mp.mpf(1)/2
    for _ in range(45): h=R(x,h)
    return h
def M(x): h=hstar(x); y=x+k(x)*h; I,J=IJ(x,y); return 2*mp.sqrt(x*y)*(1-x)*I/(3+x)
def scan(a,b,order,n=5):
    vals=[mp.diff(M,a+(b-a)*mp.mpf(i)/(n-1),order,h=mp.mpf(10)**-4) for i in range(n)]
    return min(vals),max(vals)
print("leaf 10 RISING  x in [897/8192,127/1024]: true tangent min/max",*[mp.nstr(v,8) for v in scan(mp.mpf(897)/8192,mp.mpf(127)/1024,1)])
print("leaf 44 CONCAVE x in [2325/8192,611/2048]: true curvature min/max",*[mp.nstr(v,8) for v in scan(mp.mpf(2325)/8192,mp.mpf(611)/2048,2)])
xs=mp.findroot(lambda x: mp.diff(M,x,1,h=mp.mpf(10)**-5),mp.mpf('0.2329'))
mu=M(xs); h=hstar(xs); y=xs+k(xs)*h
print("maximum: x=%s mu=%s a2/a1=%s a3/a1=%s d/R'=%s"%tuple(mp.nstr(v,12) for v in (xs,mu,mp.sqrt(y),mp.sqrt(xs),(4/(3*mu))**(mp.mpf(1)/3))))
