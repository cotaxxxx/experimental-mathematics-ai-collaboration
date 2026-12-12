import numpy as np, sys
h=float(sys.argv[1]); R=float(sys.argv[2]); n=int(sys.argv[3])
A=np.array([[-1.0,0.0],[1.0,0.0]]); L0=np.sqrt(1+h*h)
def F(p):  # p (...,2)
    out=np.zeros_like(p); J=np.zeros(p.shape+(2,))
    for a in A:
        d=p-a; L=np.linalg.norm(d,axis=-1)[...,None]; u=d/L
        out+= (L-L0)*u
        I=np.eye(2); uu=u[...,:,None]*u[...,None,:]
        J+= uu + (1-L0/L)[...,None]*(I-uu)
    return out,J
# seeds
g=np.linspace(-3,3,25); S=np.stack(np.meshgrid(g,g),-1).reshape(-1,2)
P1=np.linspace(-R,R,n); cnt=np.zeros((n,n),int)
for i,py in enumerate(P1):
  for j,px in enumerate(P1):
    P=np.array([px,py]); p=S.copy()
    for _ in range(60):
        f,J=F(p); r=f-P
        try: dp=np.linalg.solve(J,r[...,None])[...,0]
        except: break
        p=p-np.clip(dp,-0.5,0.5)
    f,J=F(p); ok=(np.linalg.norm(f-P,axis=-1)<1e-10)&(np.min(np.linalg.norm(p[:,None,:]-A[None],axis=-1),axis=1)>1e-6)
    q=np.round(p[ok],6); cnt[i,j]=len(np.unique(q,axis=0))
vals,c=np.unique(cnt,return_counts=True); print("h",h,"counts",dict(zip(vals.tolist(),c.tolist())))
np.save(f"cnt_h{h}_R{R}.npy",cnt)
