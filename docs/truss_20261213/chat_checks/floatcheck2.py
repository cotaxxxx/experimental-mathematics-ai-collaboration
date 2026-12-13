import csv, numpy as np, json, time
L0=np.sqrt(26/25); A=np.array([[-1.0,0.0],[1.0,0.0]]); a,b=0.8*L0,1.2*L0
def counts(P,phys):  # P (nL,2)
    if phys:
        g1=np.linspace(-0.21,0.21,15); g2=np.linspace(-0.94,0.94,41)
    else:
        g1=g2=np.linspace(-1.8,1.8,33)
    S=np.stack(np.meshgrid(g1,g2),-1).reshape(-1,2)
    p=np.broadcast_to(S,(len(P),)+S.shape).copy(); Q=P[:,None,:]
    for _ in range(70):
        f=np.zeros_like(p); J=np.zeros(p.shape+(2,))
        for s in A:
            d=p-s; r=np.maximum(np.linalg.norm(d,axis=-1)[...,None],1e-300); u=d/r
            f+=(r-L0)*u; uu=u[...,:,None]*u[...,None,:]; J+=uu+(1-L0/r)[...,None]*(np.eye(2)-uu)
        rr=f-Q; det=J[...,0,0]*J[...,1,1]-J[...,0,1]*J[...,1,0]; det=np.where(abs(det)<1e-300,1e-300,det)
        dp=np.stack([(J[...,1,1]*rr[...,0]-J[...,0,1]*rr[...,1])/det,(-J[...,1,0]*rr[...,0]+J[...,0,0]*rr[...,1])/det],-1)
        p=p-np.clip(dp,-0.1,0.1)
    f=np.zeros_like(p)
    for s in A:
        d=p-s; r=np.linalg.norm(d,axis=-1)[...,None]; f+=(r-L0)*d/np.maximum(r,1e-300)
    rA=np.linalg.norm(p-A[0],axis=-1); rB=np.linalg.norm(p-A[1],axis=-1)
    ok=(np.linalg.norm(f-Q,axis=-1)<1e-11)&(np.minimum(rA,rB)>1e-9)
    if phys: ok&=(np.minimum(rA,rB)>=a)&(np.maximum(rA,rB)<=b)
    out=[]
    for n in range(len(P)):
        q=np.round(p[n][ok[n]],6); out.append(len(np.unique(q,axis=0)) if len(q) else 0)
    return out
res={}
for reg,M in [("physical",(0.3,0.0075)),("global",(1.5,1.5))]:
    t=time.time(); pts=[]; meta=[]
    for r in csv.DictReader(open(f"{reg}_geo.csv")):
        if r['state']!='C': continue
        i,j=int(r['i']),int(r['j']); k=int(r['k'])
        x0=M[0]*(2*i-64)/64; x1=M[0]*(2*i+2-64)/64; y0=M[1]*(2*j-64)/64; y1=M[1]*(2*j+2-64)/64
        for s,tt in [(.5,.5),(.1,.1),(.9,.1),(.1,.9),(.9,.9)]:
            pts.append((x0+(x1-x0)*s,y0+(y1-y0)*tt)); meta.append((i,j,k))
    pts=np.array(pts); c=[]
    for s in range(0,len(pts),100): c+=counts(pts[s:s+100],reg=="physical")
    bad=[(meta[n],tuple(pts[n]),c[n]) for n in range(len(pts)) if c[n]!=meta[n][2]]
    res[reg]={"samples":len(pts),"mismatch":len(bad),"examples":[str(x) for x in bad[:10]],"seconds":round(time.time()-t,1)}
    print(reg,res[reg],flush=True)
json.dump(res,open("floatcheck.json","w"),indent=1)
