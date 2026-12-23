"""Audit's float model for 7-4 (own code): reference potential of arXiv:2612.30255 at b=0, winding sum split by a theta transform. No interval claim."""
import numpy as np, math
q=(2*np.pi)**3; CAS=64*(2*np.pi)**8*math.gamma(5.5)/np.pi**5.5; L0=np.array([1682355.29,8276.3739,185.306608,122.617285,1243.52175,93.2368359,196.491773]); D0=2.58348126682962e-17
UN=8*(2*np.pi)**8*1e36; SC=200.; TAU=2.2
_u,_w=np.polynomial.legendre.leggauss(100); _u=(_u+1)/2; _w=_w/2
_erfc=np.vectorize(math.erfc)
class Lat:
    def __init__(s,x,cut=50.):
        U,V,F,W,Z=L0[2:]*np.exp(x[2:7])/SC; R2=cut/TAU*1.3; r=math.sqrt(R2)
        h=lambda L:np.arange(.5,r/L+1); f=lambda L:np.arange(-math.ceil(r/L)-.5,r/L+1)
        S=h(W); T=np.arange(-math.ceil(r/F+r/W)-1.5,r/F+r/W+2)
        u,v,t,S_,z=[a.ravel() for a in np.meshgrid(h(U),h(V),T,S,h(Z),indexing='ij')]; tt=t-5*S_/6
        m=(U*u)**2+(V*v)**2+(F*tt)**2+(W*S_)**2+(Z*z)**2<R2; s.d=np.array([u[m]**2,v[m]**2,tt[m],S_[m],z[m]**2])
        P2=cut*TAU/np.pi**2*1.3; p=math.sqrt(P2); g=lambda L:np.arange(0,p*L+1)
        kt=np.arange(-math.ceil(p*F),p*F+1); ks=np.arange(-math.ceil(p*W+p*F),p*W+p*F+1)
        a,b,c,d,e=[y.ravel() for y in np.meshgrid(g(U),g(V),kt,ks,g(Z),indexing='ij')]; m=(a/U)**2+(b/V)**2+(c/F)**2+((d+5*c/6)/W)**2+(e/Z)**2<P2; m&=(abs(a)+abs(b)+abs(c)+abs(d)+abs(e))>0
        mult=(1+(a>0))*(1+(b>0))*(1+(e>0)); s.k=np.array([a[m]**2,b[m]**2,c[m],d[m]+5*c[m]/6,e[m]**2]); s.sg=((1-2*((a+b+c+d+e)%2))*mult)[m]
def cas(x,L):
    U,V,F,W,Z=L0[2:]*np.exp(x[2:7])/SC; dw=x[9]; u2,v2,t,S,z2=L.d; w=W*S; f=F*t+dw*w; a,b,c=U*U*u2,V*V*v2,Z*Z*z2; r=a+b+c+f*f+w*w; X=TAU*r; sq=np.sqrt(X)
    Qg=_erfc(sq)+2/math.sqrt(math.pi)*np.exp(-X)*sq*(1+X*(2/3+X*(4/15+X*(8/105+X*16/945))))
    fr=16*Qg*r**-5.5; dr=-5.5*fr/r-16*TAU**5.5*np.exp(-X)/math.gamma(5.5)/r
    g=np.zeros(10); T=fr.sum(); g[2]=(dr*2*a).sum(); g[3]=(dr*2*b).sum(); g[4]=(dr*2*f*F*t).sum(); g[5]=(dr*2*(w*w+f*dw*w)).sum(); g[6]=(dr*2*c).sum(); g[9]=(dr*2*f*w).sum()
    k1,k2,kt,ks,k5=L.k; p3=kt/F; p4=(ks-dw*W*p3)/W; A,B,C=k1/U**2,k2/V**2,k5/Z**2; c0=np.pi**2/TAU; ww=c0*(A+B+C+p3**2+p4**2)
    M=np.exp(-ww[:,None]/_u)*_w; E4=M@(_u**2); E3=M@_u; pre=np.pi**2.5*TAU**3/(U*V*F*W*Z)/math.gamma(5.5)
    I=1/3+(L.sg*E4).sum(); h=-L.sg*E3*c0*pre
    T+=pre*I; g[2:7]-=pre*I; g[2]+=(h*-2*A).sum(); g[3]+=(h*-2*B).sum(); g[6]+=(h*-2*C).sum(); g[4]+=(h*(-2*p3**2+2*p4*dw*p3)).sum(); g[5]+=(h*(-2*p4*ks/W)).sum(); g[9]+=(h*(-2*p4*p3)).sum()
    return T*CAS/SC**11/D0,g*CAS/SC**11/D0
def tree(x,g,n1,n2):
    X,Y,U,V,F,W,Z=L0*np.exp(x[:7]); dx,dy,dw=x[7:10]; a=4*F/(X*Y); l=8*q/(U*V*F*Z); r1=q*n1/(X*V*W*Z); r2=q*n2/(Y*U*W*Z); r3=q*g/(X*Y*F*Z)
    return ((a-l)**2+l*l*(dx*dx+dy*dy+dw*dw)+(r1-l*dw*dx)**2+(r2+l*dw*dy)**2+(r3-l*dx*dy)**2+8*q/Z/(3*(X*U)**2))/4/D0
S=np.array([1.]*7+[1e-6,1e-4,1e-2])      # shear scales
EY=np.eye(10)
def G(y,g,n1,n2,L):
    x=y*S; c,gc=cas(x,L); f=lambda z:tree(z,g,n1,n2); t=f(x); gr=(np.array([f(x+1e-20j*S*e).imag/1e-20 for e in EY])-gc*S); return t-c,c,gr
def full(y,g,n1,n2,L):       # value v=T-D (units D0), D, gradient of V*prod, Hessian of the same in y
    v,c,gr=G(y,g,n1,n2,L); s7=np.array([1.]*7+[0]*3); F=lambda z:(lambda a:(a[2]-s7*a[0]))(G(z,g,n1,n2,L)); h=1e-5; H=np.array([(F(y+h*e)-F(y-h*e))/(2*h) for e in EY]); return v,c,gr-s7*v,(H+H.T)/2
def energy(y,v): return v*D0*UN/np.prod(L0*np.exp(y[:7]))
def valley(y,g,n1,n2=2/3,L=None,n=30):
    L=L or Lat(y*S)
    for _ in range(n):
        v,c,gr,H=full(y,g,n1,n2,L); d=np.linalg.solve(H,-gr); m=np.abs(d[:7]).max(); y=y+d*min(1,.05/max(m,1e-300))
        if m<1e-10: break
    else: return None
    v,c,gr,H=full(y,g,n1,n2,L); return y,energy(y,v),v/c,np.linalg.eigvalsh(H)[0]
def zero(y,g,n1,n2=2/3,n=40):
    L=Lat(y*S)
    for _ in range(n):
        v,c,gr,H=full(y,g,n1,n2,L); x=y*S; vg=tree(x,g+1e-20j,n1,n2).imag/1e-20; s7=np.array([1.]*7+[0]*3); ha=1e-3*max(1,abs(g)*1e-3); gg=(full_g(y,g+ha,n1,n2,L)-full_g(y,g-ha,n1,n2,L))/(2*ha)
        J=np.zeros((11,11)); J[:10,:10]=H; J[:10,10]=gg; J[10,:10]=G(y,g,n1,n2,L)[2]; J[10,10]=vg; d=np.linalg.solve(J,-np.append(gr,v)); m=np.abs(d[:7]).max(); a=min(1,.05/max(m,1e-300)); y=y+a*d[:10]; g=g+a*d[10]
        if m<1e-10: break
    else: return None
    v,c,gr,H=full(y,g,n1,n2,L); return y,g,np.linalg.eigvalsh(H)[0]
def full_g(y,g,n1,n2,L):
    v,c,gr=G(y,g,n1,n2,L); return gr-np.array([1.]*7+[0]*3)*v
Y0=np.zeros(10); Y0[7:]=np.array([8.83e-8,9.946e-6,-6.0395e-4])/S[7:]
if __name__=='__main__':
    import time; t=time.time(); L=Lat(Y0*S); print('pts',L.d.shape,L.k.shape)
    y=Y0; v,c,g=G(y,79966,2/3,2/3,L); h=1e-6; print('grad check',max(abs((cas(y*S+h*e,L)[0]-cas(y*S-h*e,L)[0])/(2*h)-cas(y*S,L)[1]@e) for e in EY))
    for gg,want in ((79966,70.187996349),(79862,4.422826405),(79854,-1.150949392)): print(gg,valley(Y0,gg,2/3)[1:],want)
    r=zero(Y0,79856.,2/3); print('g0',r[1:], 'want 79855.643246'); print(time.time()-t)
