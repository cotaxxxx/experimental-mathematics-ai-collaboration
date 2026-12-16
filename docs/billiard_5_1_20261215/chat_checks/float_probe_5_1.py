import numpy as np, sys
from scipy.optimize import brentq
def orbits(a,b,c):
    def r(p,cc): return 1+a*np.cos(2*p)+b*np.cos(4*p)+cc*np.cos(3*p)
    def rp(p,cc): return -2*a*np.sin(2*p)-4*b*np.sin(4*p)-3*cc*np.sin(3*p)
    def rpp(p,cc): return -4*a*np.cos(2*p)-16*b*np.cos(4*p)-9*cc*np.cos(3*p)
    def A(p,cc): return p-np.arctan(rp(p,cc)/r(p,cc))
    def sup(t,cc): return brentq(lambda p:A(p,cc)-t,t-0.6,t+0.6,xtol=1e-15)
    def geo(t,cc):
        p=sup(t,cc); R,Rp,Rpp=r(p,cc),rp(p,cc),rpp(p,cc); S=R*R+Rp*Rp; N=R*R+2*Rp*Rp-R*Rpp
        return R*R/np.sqrt(S), R*Rp/np.sqrt(S), S**1.5/N
    def F(t): return geo(t,c)[1]+geo(t,-c)[1]
    ts=np.linspace(0,np.pi/2,4001); fs=[F(t) for t in ts]
    roots=[0.0,np.pi/2]
    for k in range(len(ts)-1):
        if k>0 and fs[k]==0: pass
        if fs[k]*fs[k+1]<0 and 0<k<len(ts)-2: roots.append(brentq(F,ts[k],ts[k+1],xtol=1e-14))
    out=[]
    for t in sorted(roots):
        h1,_,R1=geo(t,c); h2,_,R2=geo(t,-c); L=h1+h2
        g1,g2=1-L/R1,1-L/R2; w=1 if t in (0.0,np.pi/2) else 2
        kind='h' if g1*g2>1 else ('i' if g1*g2<0 else 'e')
        out.append((round(t,4),w,kind,round(g1,4),round(g2,4)))
    return out
if __name__ == "__main__":
    # Floating-point probe (chat), not evidence. Prints every case quoted in the note (section 6).
    cases = [(0.09, -0.02, 0.0), (0.09, -0.02, 0.02), (0.09, -0.024, 0.02), (0.07, -0.02, 0.02), (0.08, -0.016, 0.02),
             (0.095, -0.01, 0.02), (1/1280, -1/2560, 0.02), (0.015, 0.024, 0.02), (0.005, -0.0235, 0.02)]
    for a, b, c in cases:
        print(a, b, c, orbits(a, b, c))
