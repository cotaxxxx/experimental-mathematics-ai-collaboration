# Audit's own float preview for 7-2. Not a proof; never given to makers.
import numpy as np, hashlib, sys
from collections import Counter
def parts(r,w,g):
    S=r**3+w*(r+g); S1=3*r*r+w; S2=6*r
    m=r**3/S
    K=r*r*(r**3-w*r-2*g*w)/S**2
    # C1=(m/r)''+3(m/r)'/r , m/r=r^2/S ; C2 same for 1/S
    q=1/S; q1=-S1/S**2; q2=2*S1**2/S**3-S2/S**2
    n1=2*r*q+r*r*q1; n2=2*q+4*r*q1+r*r*q2
    return m,K,n2+3*n1/r,q2+3*q1/r
def U_sig(r,w,g,a,s):
    m,K,C1,C2=parts(r,w,g); k=s*np.sqrt(np.maximum(K,0))
    D=r*r+a*a-2*m*r; t=(r*k-a)**2
    return D,K,D-t,-C1*D+t*(C1-r*r*C2)
def tup(w,a,g,R):
    out=[];h=None
    for s in (1,-1):
        D,K,U,sg=U_sig(R,w,g,a,s)
        neg=np.where(D<=0)[0]; i0=neg[-1]+1 if len(neg) else 0
        if h is None: h=int((np.diff(np.sign(D))!=0).sum()); st=int((np.diff(np.sign(K[i0:]))!=0).sum())
        ok=(K>=0)&(U>0)&(sg>0); ok[:i0]=False
        d=np.diff(ok.astype(int)); a0=np.where(d==1)[0]; b0=np.where(d==-1)[0]
        def typ(i,up):
            j,l=(i,i+1)
            if not up: j,l=l,j
            c=[]
            if K[j]<0: c.append('S')
            elif U[j]<=0: c.append('P')
            elif sg[j]<=0: c.append('I' if up else 'O')
            return c[0] if c else '?'
        e=[]
        if ok[0]: a0=np.r_[-1,a0]
        for n,i in enumerate(a0):
            L='0' if i<0 else typ(i,True)
            e.append(L+'-'+(typ(b0[n],False) if n<len(b0) else 'inf'))
        out.append('|'.join(e))
    return (h,)+tuple(out)
if __name__=="__main__":
    # check 1: sigma against finite-difference V'' and Kerr
    rng=np.random.default_rng(1);bad=0
    for _ in range(300):
        w,a,g,r=rng.uniform(0,1.6),rng.uniform(0,1.25),4.5,rng.uniform(1.5,12);s=rng.choice([1,-1])
        D,K,U,sg=U_sig(np.array([r]),w,g,a,s)
        if K[0]<=0 or U[0]<=1e-3 : continue
        k=s*np.sqrt(K[0]);N=1/np.sqrt(U[0]);m=r**3/(r**3+w*(r+g))
        E=(r+a*k-2*m)*N;P=r*(r*k-a)*N;L=P+a*E
        def V(x):
            mm=x**3/(x**3+w*(x+g)); return E*E-1+2*mm/x-(L*L-a*a*(E*E-1))/x**2+2*mm*P*P/x**3
        h=1e-3*r; v0=V(r);v1=(V(r+h)-V(r-h))/2/h;v2=(V(r+h)-2*v0+V(r-h))/h/h
        pred=-2*sg[0]/U[0]
        if abs(v0)>1e-9 or abs(v1)>1e-5 or abs(v2-pred)>1e-4*(1+abs(pred)): bad+=1
    print("formula check failures",bad)
    R=np.concatenate([np.geomspace(1e-3,.05,300)[:-1],np.linspace(.05,12,48000),np.geomspace(12.001,400,500)])
    for g in (4.5,0.0):
        T={}
        for i in range(64):
            for j in range(64): T[i,j]=tup((i+.5)/40,5*(j+.5)/256,g,R)
        c=Counter(T.values()); print("gamma",g,len(c))
        for t,n in c.most_common(): print(n,t, next(k for k in T if T[k]==t))
        open(f"preview_g{g}.csv","w").write("".join(f"{i},{j},{t[0]},{t[1]},{t[2]}\n" for (i,j),t in sorted(T.items())))
        print(hashlib.sha256(open(f"preview_g{g}.csv","rb").read()).hexdigest())
