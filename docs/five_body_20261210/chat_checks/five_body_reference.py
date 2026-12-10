"""chat (audit) numerical reference for the restricted five-body problem (Ollongren model, as in Zotos & Suraj 2018).
NOT a proof: floating-point Newton (scipy fsolve) from a grid of starting points, duplicates merged.
Primaries: central mass beta at (0,0); unit masses at (1/sqrt3,0), (-1/(2sqrt3), +-1/2) (equilateral triangle, side 1).
Omega = k * sum m_i/r_i + (x^2+y^2)/2, k = 1/(3(1+beta sqrt3)), mu = 1/(1+beta)."""
import numpy as np
from scipy.optimize import fsolve
def setup(mu):
    beta = (1-mu)/mu
    k = 1/(3*(1+beta*np.sqrt(3)))
    P = [(0,0,beta),(1/np.sqrt(3),0,1),(-1/(2*np.sqrt(3)),0.5,1),(-1/(2*np.sqrt(3)),-0.5,1)]
    return k, P
def grad(z,k,P):
    x,y = z; gx, gy = x, y
    for (xi,yi,m) in P:
        if m == 0: continue
        dx,dy = x-xi, y-yi; r3 = (dx*dx+dy*dy)**1.5
        gx -= k*m*dx/r3; gy -= k*m*dy/r3
    return [gx, gy]
def count(mu, n=260, R=1.8):
    k,P = setup(mu); sols = []
    for x in np.linspace(-R,R,n):
        for y in np.linspace(-R,R,n):
            s,info,ier,_ = fsolve(grad,[x,y],args=(k,P),full_output=1,xtol=1e-13)
            if ier != 1 or max(abs(np.array(grad(s,k,P)))) > 1e-10: continue
            if min(np.hypot(s[0]-xi,s[1]-yi) for xi,yi,m in P if m>0) < 1e-6: continue
            if all(np.hypot(*(s-t)) > 1e-7 for t in sols): sols.append(s)
    return sols
if __name__ == "__main__":
    for mu in (0.001,0.01,0.05,0.5,0.98,0.9861,0.9863,0.995,0.9999,1.0):
        s = count(mu)
        print(mu, len(s), "radii:", sorted(round(float(np.hypot(*p)),5) for p in s))
