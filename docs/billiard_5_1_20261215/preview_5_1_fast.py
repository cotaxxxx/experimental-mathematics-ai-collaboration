"""Fast numerical preview for 5-1 (chat; not evidence). Polar curve r = 1 + a cos2φ + b cos4φ + c cos3φ.
Double normal: chord z(φ1)z(φ2) along the normal at both ends; found as sign changes of the cross product of the chord
with the normal at φ1, where φ2 is the point whose normal is opposite. Classes from g1 g2 = (1 - L/R1)(1 - L/R2)."""
import numpy as np, sys
N=8192
ph=np.linspace(0,2*np.pi,N,endpoint=False)
c2,c3,c4=np.cos(2*ph),np.cos(3*ph),np.cos(4*ph); s2,s3,s4=np.sin(2*ph),np.sin(3*ph),np.sin(4*ph)
cp,sp=np.cos(ph),np.sin(ph)
def classify(a,b,c):
    r=1+a*c2+b*c4+c*c3; r1=-2*a*s2-4*b*s4-3*c*s3; r2=-4*a*c2-16*b*c4-9*c*c3
    kn=r*r+2*r1*r1-r*r2
    if kn.min()<=0: return None
    x,y=r*cp,r*sp; tx,ty=r1*cp-r*sp,r1*sp+r*cp
    nu=np.unwrap(np.arctan2(-tx,ty))      # outward normal angle (tangent rotated by -90 deg), increasing
    R=(r*r+r1*r1)**1.5/kn
    # extend for interpolation
    nu_ext=np.concatenate([nu,nu+2*np.pi]); ph_ext=np.concatenate([ph,ph+2*np.pi])
    p2=np.interp(nu+np.pi,nu_ext,ph_ext)%(2*np.pi)
    rr=lambda q:1+a*np.cos(2*q)+b*np.cos(4*q)+c*np.cos(3*q)
    x2,y2=rr(p2)*np.cos(p2),rr(p2)*np.sin(p2)
    nx,ny=np.cos(nu),np.sin(nu)
    m=(x2-x)*ny-(y2-y)*nx
    idx=np.where(np.sign(m)!=np.sign(np.roll(m,-1)))[0]
    out=[]
    for k in idx:
        L=np.hypot(x2[k]-x[k],y2[k]-y[k]); R2=np.interp(p2[k],ph,R,period=2*np.pi)
        g=(1-L/R[k])*(1-L/R2); out.append(g)
    e=sum(1 for g in out if 0<g<1)//2; h=sum(1 for g in out if g>1)//2; i=sum(1 for g in out if g<0)//2
    return e,h,i
if __name__=='__main__':
    c=float(sys.argv[1]); n=int(sys.argv[2])
    A=np.zeros((n,n,3),int)
    for j in range(n):
        for i in range(n):
            a=(i+0.5)/n/10; b=-1/40+(j+0.5)/n/20
            A[j,i]=classify(a,b,c)
    np.save(sys.argv[3],A)
    from collections import Counter
    print(Counter(tuple(v) for v in A.reshape(-1,3)).most_common(12))
