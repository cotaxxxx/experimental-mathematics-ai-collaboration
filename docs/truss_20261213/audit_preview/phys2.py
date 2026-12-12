import numpy as np, sys
h=float(sys.argv[1]); smax=float(sys.argv[2]); n=int(sys.argv[3])
A=np.array([[-1.0,0.0],[1.0,0.0]]); L0=np.sqrt(1+h*h)
y=np.linspace(-h,h,20001); L=np.sqrt(1+y*y); Fy=2*(L-L0)*y/L
crit=Fy[(y>-h)&(y<h)].max(); print("h",h,"snap load (vertical) ~",crit)
R=2.5*crit
def F(p):
    out=np.zeros_like(p); J=np.zeros(p.shape+(2,))
    for a in A:
        d=p-a; Ln=np.maximum(np.linalg.norm(d,axis=-1)[...,None],1e-12); u=d/Ln
        out+=(Ln-L0)*u; uu=u[...,:,None]*u[...,None,:]; J+=uu+(1-L0/Ln)[...,None]*(np.eye(2)-uu)
    return out,J
gx=np.linspace(-0.6,0.6,25); gy=np.linspace(-2*h,2*h,25); S=np.stack(np.meshgrid(gx,gy),-1).reshape(-1,2)
PX=np.linspace(-float(sys.argv[4]),float(sys.argv[4]),n); P1=np.linspace(-R,R,n); cnt=np.zeros((n,n),int)
for i,py in enumerate(P1):
  for j,px in enumerate(PX):
    P=np.array([px,py]); p=S.copy()
    for _ in range(80):
        f,J=F(p); r=f-P; det=J[:,0,0]*J[:,1,1]-J[:,0,1]*J[:,1,0]; det=np.where(abs(det)<1e-16,1e-16,det)
        dp=np.stack([(J[:,1,1]*r[:,0]-J[:,0,1]*r[:,1])/det,(-J[:,1,0]*r[:,0]+J[:,0,0]*r[:,1])/det],-1)
        p=p-np.clip(dp,-0.05,0.05)
    f,_=F(p); st=(np.linalg.norm(p[:,None,:]-A[None],axis=-1)-L0)/L0
    ok=(np.linalg.norm(f-P,axis=-1)<1e-12)&(np.abs(st).max(1)<=smax)
    cnt[i,j]=len(np.unique(np.round(p[ok],7),axis=0))
print(dict(zip(*np.unique(cnt,return_counts=True)))); np.save(f"phys_h{h}.npy",cnt); np.save(f"phys_h{h}_P.npy",P1); np.save(f"phys_h{h}_PX.npy",PX)
