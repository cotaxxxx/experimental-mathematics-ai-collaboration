import sys,math; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
y0=np.zeros(10); y0[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
# (1) effect of the search cutoff: ellipsoid lattice in my code uses a template; use a slightly larger set then cut by true Q
def cutcas(R):
    P.J=P.lattice(R*1.12); J=P.J
    def cas(x):
        U_,V_,F,W,Z=P.L0[2:]*np.exp(x[2:7]); u2,v2,t,s,z2=J; w=W*s; f=F*t+x[9]*w
        a,b,c=U_*U_*u2,V_*V_*v2,Z*Z*z2; r=a+b+c+f*f+w*w; m=r<=R*R
        T=np.where(m,16*P.CAS/P.D0*r**-5.5,0); k=-11*T/r; g=np.zeros(10)
        g[2]=(k*a).sum(); g[3]=(k*b).sum(); g[4]=(k*f*F*t).sum(); g[5]=(k*(w*w+f*x[9]*w)).sum(); g[6]=(k*c).sum(); g[9]=(k*f*w).sum()
        return T.sum(),g
    P.cas=cas
res={}
for R in (750.,1300.,2160.):
    cutcas(R); s=ok(y0,79966,2/3,2/3)
    # zero and fold in continuous g, n1=2/3
    y,g=s[0],79966.; h=64.
    while h>.05:
        q=ok(y,g+h,2/3,2/3)
        if q: y,g=q[0],g+h
        else: h/=2
    fold=g
    a,b=79840.,79870.; ya=ok(ok(s[0],79900,2/3,2/3)[0],a,2/3,2/3)[0]
    while b-a>.02:
        m=(a+b)/2; q=ok(ya,m,2/3,2/3)
        if q[1]<0:a=m
        else:b=m
    res[R]=(s[1],a,fold); print('R',R,'V(ref) %.4f'%s[1],'zero %.2f fold %.2f'%(a,fold),flush=True)
# (2) 1D comparison claimed in DESIGN sec.2 for u,v,s,z
print('counterexample: psi=1 on |x|<=W/2 -> lattice sum 2, integral/W = 1')
# (3) repaired tail constant: t: factor 2 (proof ok); other four by cell shift with half diagonal of (U,V,W,Z)
U_,V_,W,Z=185.3,122.6,93.24,196.5; dl=.5*math.sqrt(U_**2+V_**2+W**2+Z**2)
R=2160
import itertools
def I(Rr): # integral over R^5 of phi(max(|x|-dl,0) ) approx with shift in 4 dims bounded by full shift
    # phi flat to R: region |x|<R+dl value R^-11, beyond (r-dl)^-11
    v=8*math.pi**2/15*(R+dl)**5*R**-11; r=np.linspace(R+dl,60*R,2000001); f=8*math.pi**2/3*r**4*(r-dl)**-11.
    return v+((f[1:]+f[:-1])/2*np.diff(r)).sum()
base=44*math.pi**2/45*R**-6
print('half diagonal %.0f, repaired/claimed tail = %.3f'%(dl,I(R)/base))
