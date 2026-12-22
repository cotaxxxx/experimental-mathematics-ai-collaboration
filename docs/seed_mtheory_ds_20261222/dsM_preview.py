"""Float preview of the reference potential of arXiv:2612.30255 (4.15)-(4.16). Own code. No interval claim."""
import numpy as np, math
q=(2*np.pi)**3; CAS=256*((2*np.pi)**8/2)*math.gamma(5.5)/(2*np.pi**5.5); D0=2.58348126682962e-17
L0=np.array([1682355.29,8276.3739,185.306608,122.617285,1243.52175,93.2368359,196.491773])
def lattice(cut):
    # half-integer (u,v,t,s,z): length^2=(Uu)^2+(Vv)^2+(F(t-5s/6)+dw W s)^2+(W s)^2+(Zz)^2 ; fold signs of u,v,z and overall sign
    U,V,F,W,Z=170,112,1180,86,182; out=[]
    ax=lambda L:np.arange(.5,cut/L,1.)
    u,v,z=[a.ravel() for a in np.meshgrid(ax(U),ax(V),ax(Z),indexing='ij')]; b=(U*u)**2+(V*v)**2+(Z*z)**2
    for s in ax(W):
        r=cut*cut-(s*W)**2
        for t in np.arange(-40.5,41):
            tt=t-5*s/6
            if abs(tt)*F<=math.sqrt(max(r,0)):
                m=b+(tt*F)**2<=r
                if m.any(): out.append(np.array([u[m]**2,v[m]**2,np.full(m.sum(),tt),np.full(m.sum(),s),z[m]**2]))
    return np.concatenate(out,1)
J=lattice(2600.)
def cas(x):
    U,V,F,W,Z=L0[2:]*np.exp(x[2:7]); u2,v2,t,s,z2=J; w=W*s; f=F*t+x[9]*w
    a,b,c=U*U*u2,V*V*v2,Z*Z*z2; r=a+b+c+f*f+w*w; T=16*CAS/D0*r**-5.5; k=-11*T/r; g=np.zeros(10)
    g[2]=(k*a).sum(); g[3]=(k*b).sum(); g[4]=(k*f*F*t).sum(); g[5]=(k*(w*w+f*x[9]*w)).sum(); g[6]=(k*c).sum(); g[9]=(k*f*w).sum()
    return T.sum(),g
def tree(x,ge,n1=2/3,n2=2/3):
    X,Y,U,V,F,W,Z=L0*np.exp(x[:7]); dx,dy,dw=x[7:10]
    a=4*F/(X*Y); l=8*q/(U*V*F*Z); r1=q*n1/(X*V*W*Z); r2=q*n2/(Y*U*W*Z); r3=q*ge/(X*Y*F*Z)
    return ((a-l)**2+l*l*(dx*dx+dy*dy+dw*dw)+(r1-l*dw*dx)**2+(r2+l*dw*dy)**2+(r3-l*dx*dy)**2+8*q/Z/(3*(X*U)**2))/4/D0
def E(x,ge):
    c,gc=cas(x); t=tree(x,ge); g=np.array([tree(x+1e-20j*e,ge).imag/1e-20 for e in np.eye(10)])-gc; v=t-c; g[:7]-=v; w=math.exp(-x[:7].sum()); return v*w,g*w
def Hs(x,ge):
    h=1e-6; M=np.array([(E(x+h*e,ge)[1]-E(x-h*e,ge)[1])/(2*h) for e in np.eye(10)]); return (M+M.T)/2
def solve(x,ge,n=12):
    for _ in range(n):
        v,g=E(x,ge); H=Hs(x,ge); d=np.linalg.solve(H,-g); m=np.abs(d).max()
        x=x+d*min(1,.05/m)
        if m<1e-11: break
    v,g=E(x,ge); return x,v,np.linalg.eigvalsh(Hs(x,ge)),np.abs(g).max()
if __name__=='__main__':
    x=np.zeros(10); x[7:]=[8.83e-8,9.946e-6,-6.0395e-4]; x,v,ev,res=solve(x,79966)
    print('lattice points (folded x16)',J.shape[1]); print('L',L0*np.exp(x[:7]),'shears',x[7:]); print('V',v,'res',res,'eig/V',ev/v)
    lam=v*D0/(np.prod(L0)/16*2/(2*np.pi)**8); print('V/M4^4',lam)
    base=x.copy(); print('scan of g_eff')
    for sgn in (1,-1):
        x=base.copy(); g=79966; step=sgn*8
        for k in range(400):
            g+=step
            try: y,v,ev,res=solve(x,g)
            except Exception as e: print(g,'fail',e); break
            if k%10==0 or ev[0]<=0 or v<0: print(g,'V',f'{v:.4e}','min eig',f'{ev[0]:.3e}','res',f'{res:.1e}')
            if ev[0]<=0 or res>1e-7 or v<0: break
            x=y
