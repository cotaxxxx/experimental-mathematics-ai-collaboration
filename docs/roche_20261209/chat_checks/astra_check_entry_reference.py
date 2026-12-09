# chat reference for Astra's Roche entry points: defining integrals in the original variable u, mpmath quadrature,
# numerical differentiation of the definitions (no use of Astra's moments or formulas beyond the stated definitions).
import mpmath as mp, json
from fractions import Fraction as F
mp.mp.dps=40
def IJ(x,y):
    D=lambda u: mp.sqrt((1+u)*(y+u)*(x+u))
    I=mp.quad(lambda u:u/((1+u)*(x+u)*D(u)),[0,x,1,10,100,mp.inf])
    J=mp.quad(lambda u:u/((y+u)*(x+u)*D(u)),[0,x,1,10,100,mp.inf])
    return I,J
k=lambda x: x*(1-x)/(3+x)
def R(x,h): I,J=IJ(x,x+k(x)*h); return I/J
def U(x,h): y=x+k(x)*h; I,J=IJ(x,y); return 2*mp.sqrt(x*y)*(1-x)*I/(3+x)
def fields(x,h):
    d=lambda f,nx,nh: mp.diff(f,(x,h),(nx,nh),h=mp.mpf(10)**-8)
    Rx,Rh,Rxx,Rxh,Rhh=d(R,1,0),d(R,0,1),d(R,2,0),d(R,1,1),d(R,0,2)
    Ux,Uh,Uxx,Uxh,Uhh=d(U,1,0),d(U,0,1),d(U,2,0),d(U,1,1),d(U,0,2)
    v=Rx/(1-Rh); w=(Rxx+2*Rxh*v+Rhh*v*v)/(1-Rh)
    return {"h-R":h-R(x,h),"mu":U(x,h),"tangent":Ux+Uh*v,"curvature":Uxx+2*Uxh*v+Uhh*v*v+Uh*w,"Rh":Rh}
ok=tot=0
for n,(x,h) in enumerate([(F(1,64),0),(F(1,4),1),(F(1,2),0),(F(7,8),1)]):
    ref=fields(mp.mpf(x.numerator)/x.denominator,mp.mpf(h))
    row=json.load(open(f'/tmp/rc/entry_results/point_{n}.json')); new=json.load(open(f'/tmp/rc/rerun/point_{n}.json'))
    for who in ("solver","reader"):
        same=row[who]["fields"]==new[who]["fields"]
        for key in ("h-R","mu","tangent","curvature"):
            lo,hi=[mp.mpf(F(z).numerator)/F(z).denominator for z in row[who]["fields"][key]]
            ins=lo-mp.mpf(10)**-18<=ref[key]<=hi+mp.mpf(10)**-18; ok+=ins; tot+=1
            if not ins: print("OUT",n,who,key,mp.nstr(ref[key],20),mp.nstr(lo,20),mp.nstr(hi,20))
        print("point",n,who,"rerun identical:",same)
    print("  x=%s h=%s  ref: h-R=%s mu=%s S=%s C=%s  R_h=%s"%(x,h,*[mp.nstr(ref[q],14) for q in("h-R","mu","tangent","curvature","Rh")]))
print("reference inside (to 1e-18):",ok,"/",tot)
