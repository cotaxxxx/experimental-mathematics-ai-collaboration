# chat reference for the primary bundle's entrance points: index symbols from the defining integrals (variable u),
# mu1, mu2, N1, N2 = W(mu1, mu2), Psi, m, S = W(Psi, m) by numerical differentiation of the definitions (mpmath, 40 digits).
import mpmath as mp, json
from fractions import Fraction as F
mp.mp.dps=40
def A(b,c):
    D=lambda u: mp.sqrt((1+u)*(b*b+u)*(c*c+u)); pts=[0,c*c,b*b,1,10,100,mp.inf]
    return [b*c*mp.quad(lambda u:1/((x*x+u)*D(u)),pts) for x in (mp.mpf(1),b,c)]
def Bij(b,c,ai,aj):
    D=lambda u: mp.sqrt((1+u)*(b*b+u)*(c*c+u))
    return b*c*mp.quad(lambda u:u/((ai*ai+u)*(aj*aj+u)*D(u)),[0,c*c,b*b,1,10,100,mp.inf])
mu1=lambda b,c:(lambda a:2*(a[0]-c*c*a[2])/(3+c*c))(A(b,c))
mu2=lambda b,c:(lambda a:2*(b*b*a[1]-c*c*a[2])/(c*c))(A(b,c))
J13=lambda b,c:Bij(b,c,mp.mpf(1),c)/(2*b*c); J23=lambda b,c:Bij(b,c,b,c)/(2*b*c)
Psi=lambda b,c:c*c*(1-c*c)*J13(b,c)-(3+c*c)*(b*b-c*c)*J23(b,c)
m=lambda b,c:4*b*c*(1-c*c)*J13(b,c)/(3+c*c)
d=lambda f,b,c,nb,nc: mp.diff(f,(b,c),(nb,nc),h=mp.mpf(10)**-9)
E=json.load(open('/tmp/rp/examples/roche-limit/ENTRANCE_CHECK.json'))
ok=tot=0; worst=[]
def inside(name,val,o):
    global ok,tot
    if name not in o: return
    lo,hi=mp.mpf(o[name]["lo"]),mp.mpf(o[name]["hi"]); tot+=1
    # decimal strings are rounded prints of binary64 end points: allow 1e-15 relative slack
    s=mp.mpf(10)**-15*(1+abs(val)); ins=lo-s<=val<=hi+s; ok+=ins
    if not ins: worst.append((name,mp.nstr(val,18),o[name]["lo"],o[name]["hi"]))
for tag,P in E["points"].items():
    b=mp.mpf(F(P["b"]).numerator)/F(P["b"]).denominator; c=mp.mpf(F(P["c"]).numerator)/F(P["c"]).denominator
    a=A(b,c); v1,v2=mu1(b,c),mu2(b,c)
    n2=d(mu1,b,c,1,0)*d(mu2,b,c,0,1)-d(mu1,b,c,0,1)*d(mu2,b,c,1,0)
    ps=Psi(b,c); S=d(Psi,b,c,1,0)*d(m,b,c,0,1)-d(Psi,b,c,0,1)*d(m,b,c,1,0)
    ref={"A1":a[0],"A2":a[1],"A3":a[2],"mu1":v1,"mu2":v2,"N1":v1-v2,"N2":n2,"Psi":ps,"S":S,"m":m(b,c),
         "dN1/db":d(mu1,b,c,1,0)-d(mu2,b,c,1,0),"dN1/dc":d(mu1,b,c,0,1)-d(mu2,b,c,0,1),"Psi_b":d(Psi,b,c,1,0),"dPsi/db":d(Psi,b,c,1,0),"dPsi/dc":d(Psi,b,c,0,1)}
    for ver in P["versions"]:
        o=P["versions"][ver]["outputs"]
        for k,vv in ref.items(): inside(k,vv,o)
    print(tag,"b=%s c=%s"%(P["b"],P["c"]),"mu1=%s mu2=%s Psi=%s S=%s N2=%s sumA=%s"%tuple(mp.nstr(z,12) for z in (v1,v2,ps,S,n2,sum(a))), "| outputs:",sorted(set().union(*[set(P["versions"][v]["outputs"]) for v in P["versions"]]))[:14] if tag=="E1" else "")
print("reference inside:",ok,"/",tot); print(worst[:8])
