"""chat reference (non-rigorous) for the classical Roche problem, p = 0.
Equilibrium: (A1 - 3mu/2) a1^2 = A2 a2^2 = (A3 + mu/2) a3^2, mu = Omega^2/(pi G rho),
A_i = a1 a2 a3 * int_0^inf du / ((a_i^2+u) Delta), Delta = sqrt((a1^2+u)(a2^2+u)(a3^2+u))."""
import mpmath as mp
mp.mp.dps=30
def A(a):
    a1,a2,a3=a; D=lambda u: mp.sqrt((a1*a1+u)*(a2*a2+u)*(a3*a3+u))
    return [a1*a2*a3*mp.quad(lambda u:1/((x*x+u)*D(u)),[0,1,10,100,mp.inf]) for x in a]
def mu_pair(b,c):   # a1=1, a2=b, a3=c
    A1,A2,A3=A((1,b,c))
    return 2*(A1-c*c*A3)/(3+c*c), 2*(b*b*A2-c*c*A3)/(c*c)
def c_of_b(b):
    f=lambda c:(lambda m: m[0]-m[1])(mu_pair(b,c))
    return mp.findroot(f,(0.5*b,0.999*b),solver='anderson')
def mu_of_b(b):
    c=c_of_b(b); return mu_pair(b,c)[0],c
if __name__=="__main__":
    for b in (0.9,0.7,0.6,0.5113,0.45,0.3):
        m,c=mu_of_b(mp.mpf(b)); print("a2/a1=%.4f a3/a1=%.6f mu=%.8f"%(b,c,m))
    g=lambda b: mu_of_b(b)[0]
    bs=mp.findroot(lambda b: mp.diff(g,b,h=mp.mpf(10)**-6),0.51)
    m,c=mu_of_b(bs)
    print("max: a2/a1=%.8f a3/a1=%.8f mu_max=%.10f  d/R'=(4/(3mu))^(1/3)=%.8f"%(bs,c,m,(4/(3*m))**(mp.mpf(1)/3)))
    A1,A2,A3=A((1,bs,c)); print("sum A_i =",mp.nstr(A1+A2+A3,12))
