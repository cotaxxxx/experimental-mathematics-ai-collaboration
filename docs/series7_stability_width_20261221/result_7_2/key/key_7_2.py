# Audit's sealed key for 7-2. Own code (numpy). Boundary curves are enclosed by interval branch and bound in (r,w,a);
# signed a: a>0 prograde, a<0 retrograde.  Cells no relevant curve touches get the tuple certified at their centre.
import numpy as np, sys, hashlib
INF=np.inf
dn=lambda x: np.nextafter(x,-INF); up=lambda x: np.nextafter(x,INF)
class I:
    __slots__=("l","h")
    def __init__(s,l,h): s.l=l; s.h=h
    def __add__(s,o):
        o=c(o); return I(dn(s.l+o.l),up(s.h+o.h))
    __radd__=__add__
    def __neg__(s): return I(-s.h,-s.l)
    def __sub__(s,o): return s+(-c(o))
    def __rsub__(s,o): return c(o)+(-s)
    def __mul__(s,o):
        o=c(o); p=[s.l*o.l,s.l*o.h,s.h*o.l,s.h*o.h]
        return I(dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def sq(s):
        a=np.maximum(np.maximum(s.l,-s.h),0); b=np.maximum(np.abs(s.l),np.abs(s.h)); return I(np.maximum(dn(a*a),0),up(b*b))
    def rt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.l,0))),0),up(np.sqrt(np.maximum(s.h,0))))
    def z(s): return (s.l<=0)&(s.h>=0)
    def p32(s):
        q=s.rt(); return I(np.maximum(dn(q.l*q.l*q.l*(1-1e-15)),0),up(q.h*q.h*q.h*(1+1e-15)))
def c(x): return x if isinstance(x,I) else I(np.float64(x),np.float64(x))   # only exact constants are used
class J:  # value + partials (r,w,a)
    __slots__=("v","d")
    def __init__(s,v,d): s.v=v; s.d=d
    def __add__(s,o):
        if isinstance(o,J): return J(s.v+o.v,[x+y for x,y in zip(s.d,o.d)])
        return J(s.v+o,s.d)
    __radd__=__add__
    def __neg__(s): return J(-s.v,[-x for x in s.d])
    def __sub__(s,o): return s+(-o if isinstance(o,J) else -c(o))
    def __mul__(s,o):
        if isinstance(o,J): return J(s.v*o.v,[x*o.v+s.v*y for x,y in zip(s.d,o.d)])
        return J(s.v*o,[x*o for x in s.d])
    __rmul__=__mul__
    def sq(s): return J(s.v.sq(),[2.0*s.v*x for x in s.d])
    def p32(s):
        q=s.v.rt(); return J(I(np.maximum(dn(q.l*q.l*q.l*(1-1e-15)),0),up(q.h*q.h*q.h*(1+1e-15))),[1.5*q*x for x in s.d])
    def rt(s):
        q=s.v.rt()
        with np.errstate(divide='ignore',invalid='ignore'):
            g=I(np.where(q.h>0,dn(.5/q.h),0),np.where(q.l>0,up(.5/q.l),INF))
        return J(q,[g*x for x in s.d])
G=4.5
def F(name,r,w,a):
    t=w*G; r2=r.sq(); r3=r2*r
    if name=="A": return r3-w*r-2.0*t
    if name=="Ar": return 3.0*r2-w
    if name=="H": return r3-2.0*r2+w*r+t
    S=r3+w*r+t
    if name=="D": return r2*(S-2.0*r2)+a.sq()*S
    if name=="Dr": return 5.0*r2.sq()-8.0*r3+3.0*(w+a.sq())*r2+2.0*t*r+a.sq()*w
    if name in("U","Ur"):
        A=r3-w*r-2.0*t; H=r3-2.0*r2+w*r+t; 
        if name=="U": return H*S-r2*A+2.0*a*(S*A.rt())
    B=r2*(-3.0*r3+6.0*w*r+15.0*t)+w.sq()*r+3.0*(w*t)
    if name=="B": return B
    M=r3*(r3-6.0*r2+6.0*w*r+11.0*t+2.0*w)-3.0*(w.sq()*r2)-9.0*(w*t*r)-8.0*t.sq()
    if name=="G0": return r*M+a.sq()*B
    A=r3-w*r-2.0*t
    if name=="G": return r*M+a.sq()*B+8.0*(a*r*A.p32())
    if name=="Gr":
        Mr=r2*(6.0*r3-30.0*r2+24.0*w*r+33.0*t+6.0*w)-6.0*(w.sq()*r)-9.0*(w*t)
        Br=-15.0*r2.sq()+18.0*w*r2+30.0*t*r+w.sq()
        return M+r*Mr+a.sq()*Br+8.0*(a*(A.p32()+1.5*(r*A.rt()*(3.0*r2-w))))
    if name=="PU": return (r3-2.0*r2+w*r+t)*S-r2*A
    raise KeyError(name)
def enc(name,X):
    n=len(X[0].l); o,e=I(np.zeros(n),np.zeros(n)),I(np.ones(n),np.ones(n))
    j=lambda Y:[J(Y[k],[e if m==k else o for m in range(3)]) for k in range(3)]
    f=F(name,*j(X)); C=[I((x.l+x.h)/2,(x.l+x.h)/2) for x in X]
    g=F(name,*C); 
    with np.errstate(all='ignore'):
        for k in range(3): g=g+f.d[k]*(X[k]-C[k])
        gl=np.where(np.isnan(g.l),-INF,g.l); gh=np.where(np.isnan(g.h),INF,g.h)
    return I(np.maximum(f.v.l,gl),np.minimum(f.v.h,gh))
def inhor(X):   # certainly inside the outer horizon: Delta<0 at some r'>=r over the (w,a) box
    out=np.zeros(len(X[0].l),bool)
    for rp in np.arange(4,128)/64.0:
        m=~out&(X[0].h<=rp)
        if m.any():
            Y=[I(np.full(m.sum(),rp),np.full(m.sum(),rp)),I(X[1].l[m],X[1].h[m]),I(X[2].l[m],X[2].h[m])]
            q=enc("D",Y).h<0; idx=np.where(m)[0]; out[idx[q]]=True
    return out
TOL=(4e-3,1/640,5/2048)
def bnb(eqs,pos,box,tol=TOL,horizon=True):
    # returns boxes possibly containing a solution of eqs=0 with pos>=0 (and outside the horizon)
    r0,r1,w0,w1,a0,a1=box
    gr=[np.linspace(r0,r1,33) if r0>.05 else np.geomspace(r0,r1,60),np.linspace(w0,w1,9),np.linspace(a0,a1,9)]
    m=np.meshgrid(*[np.arange(len(g)-1) for g in gr],indexing='ij'); X=np.stack([np.stack([gr[k][m[k].ravel()],gr[k][m[k].ravel()+1]]) for k in range(3)])
    done=[]
    while X.shape[2]:
        keep=[]
        for s in range(0,X.shape[2],200000):
            Y=X[:,:,s:s+200000]
            for nm,kind in [(e,0) for e in eqs]+[(p,1) for p in pos]:
                if Y.shape[2]==0: break
                e=enc(nm,[I(Y[k,0],Y[k,1]) for k in range(3)])
                Y=Y[:,:,e.z() if kind==0 else e.h>=0]
            keep.append(Y)
        X=np.concatenate(keep,2)
        if not X.shape[2]: break
        rel=np.stack([(X[k,1]-X[k,0])/tol[k] for k in range(3)]); ax=rel.argmax(0); fin=rel.max(0)<=1
        done.append(X[:,:,fin]); X=X[:,:,~fin]; ax=ax[~fin]
        if X.shape[2]>4e6: raise SystemExit("too many")
        L,R=X.copy(),X.copy(); i=np.arange(X.shape[2]); mid=(X[ax,0,i]+X[ax,1,i])/2
        L[ax,1,i]=mid; R[ax,0,i]=mid; X=np.concatenate([L,R],2)
    X=np.concatenate(done,2) if done else X
    if horizon and X.shape[2]: X=X[:,:,~inhor([I(X[k,0],X[k,1]) for k in range(3)])]
    return X
def cells_of(X,hit,tag):
    for r0r1,(wl,wh),(al,ah) in [(None,X[1,:,k],X[2,:,k]) for k in range(X.shape[2])]:
        if al<=0<=ah: lo,hi=0,max(-al,ah)
        else: lo,hi=min(abs(al),abs(ah)),max(abs(al),abs(ah))
        for i in range(max(0,int(np.floor(wl*40-1e-9))-1),min(63,int(np.floor(wh*40+1e-9)))+1):
            if (i+1)/40<wl-1e-12 or i/40>wh+1e-12: continue
            for j in range(max(0,int(np.floor(lo*51.2-1e-9))-1),min(63,int(np.floor(hi*51.2+1e-9)))+1):
                if 5*(j+1)/256<lo or 5*j/256>hi: continue
                hit.setdefault((i,j),set()).add(tag)
def curves():
    hit={}; info={}
    for tag,eqs,pos,sg in [("H",["D","Dr"],[],0),("P",["B","U"],["A"],1),("SI",["A","G0"],["PU"],0),("F",["G","Gr"],["A","U"],1),("SP",["A","H"],[],0)]:
        for w0,w1,rm in ((1/40,1.6,0.0117),(0.0,1/40,0.9 if tag!="H" else 1e-4)):
            a0=-1.25 if sg else 0.0
            if tag=="H" and w0==0: a0=5/256
            X=bnb(eqs,pos,(rm,16.0,w0,w1,a0,1.25),horizon=(tag!="H"))
            info[tag,w0]=X.shape[2]; print(tag,w0,X.shape[2],flush=True); cells_of(X,hit,tag)
    return hit,info
def ftuple(w,a,R):
    """float tuple + refined ends at a point"""
    val=lambda r,s:(lambda S,A:(r*r*(S-2*r*r)+a*a*S, A,(r**3-2*r*r+w*r+G*w)*S-r*r*A+2*s*a*S*np.sqrt(np.maximum(A,0)),
        r*(r**3*(r**3-6*r*r+6*w*r+11*G*w+2*w)-3*w*w*r*r-9*w*w*G*r-8*(G*w)**2)+a*a*(-3*r**5+6*w*r**3+15*G*w*r*r+w*w*r+3*G*w*w)+8*s*a*r*np.maximum(A,0)**1.5))(r**3+w*r+G*w,r**3-w*r-2*G*w)
    def roots(q,s,r0):
        v=val(R,s)[q]; k=np.where((v[1:]>0)!=(v[:-1]>0))[0]; o=[]
        lo,hi=R[k].copy(),R[k+1].copy(); p=v[k]>0
        for _ in range(55):
            m=(lo+hi)/2; c_=(val(m,s)[q]>0)==p; lo=np.where(c_,m,lo); hi=np.where(c_,hi,m)
        x=(lo+hi)/2; return x[x>r0]
    hz=roots(0,1,0); h=len(hz); r0=hz[-1] if h else 0
    aS=roots(1,1,r0); n=sum(1 for x in aS if val(np.array([x]),1)[2][0]>0); es=[];wd={}; cnt={"D":h,"A":len(aS)}
    for s,d in((1,"+"),(-1,"-")):
        u,g=roots(2,s,r0),roots(3,s,r0); lim=aS[-1] if len(aS) else r0
        u,g=u[u>lim],g[g>lim]; cnt["U"+d],cnt["G"+d]=len(u),len(g)
        cr=sorted([(x,"A") for x in aS]+[(x,"U") for x in u]+[(x,"G") for x in g]); b=[]
        for q in range(len(cr)):
            x=cr[q][0]; y=cr[q+1][0] if q+1<len(cr) else 20.; v=val(np.array([(x+y)/2]),s)
            if v[1][0]>0 and v[2][0]>0 and v[3][0]>0:
                b.append(({"A":"S","U":"P","G":"I"}[cr[q][1]],{"A":"S","U":"P","G":"O"}[cr[q+1][1]] if q+1<len(cr) else "inf",x,y))
        es.append("|".join(p+"-"+q for p,q,_,_ in b) or "none")
        for k,(p,q,x,y) in enumerate(b,1):
            if q!="inf": wd[d,"l%d"%k]=y-x
            if k<len(b): wd[d,"g%d"%k]=b[k][2]-y
    return (h,n,es[0],es[1]),wd,cnt,(r0,aS)
def certify_counts(pts,cn,dom):
    """interval check at centres that each function has exactly the float number of (simple) roots in its domain"""
    N=len(pts); ok=np.ones(N,bool); w=np.array([p[0] for p in pts]); a=np.array([p[1] for p in pts])
    for nm,fn,dfn,sg in(("D","D","Dr",1),("A","A","Ar",1),("U+","U",None,1),("U-","U",None,-1),("G+","G","Gr",1),("G-","G","Gr",-1)):
        g=np.geomspace(.0117,16,401); lo=np.tile(g[:-1],N); hi=np.tile(g[1:],N); id_=np.repeat(np.arange(N),400)
        if nm!="D": m=hi>dom[id_]; lo,hi,id_=np.maximum(lo[m],dom[id_[m]]),hi[m],id_[m]
        res=[]
        while len(lo):
            X=[I(lo,hi),I(w[id_],w[id_]),I(sg*a[id_],sg*a[id_])]
            m=enc(fn,X).z()
            if nm[0] in"UG": m&=enc("A",X).h>0
            lo,hi,id_=lo[m],hi[m],id_[m]; f=hi-lo<=2e-5*np.maximum(hi,.05); res.append((lo[f],hi[f],id_[f])); lo,hi,id_=lo[~f],hi[~f],id_[~f]
            q=(lo+hi)/2; lo,hi,id_=np.r_[lo,q],np.r_[q,hi],np.r_[id_,id_]
        lo,hi,id_=[np.concatenate([x[k] for x in res]) for k in range(3)]; o=np.lexsort((lo,id_)); lo,hi,id_=lo[o],hi[o],id_[o]
        X=[I(lo,hi),I(w[id_],w[id_]),I(sg*a[id_],sg*a[id_])]
        if dfn: e=enc(dfn,X)
        else:
            z=np.zeros(len(lo));on=np.ones(len(lo)); e=F("U",J(X[0],[I(on,on)]),J(X[1],[I(z,z)]),J(X[2],[I(z,z)])).d[0]
        sgn=np.where(e.l>0,1,np.where(e.h<0,-1,0)); new=np.r_[True,(id_[1:]!=id_[:-1])|(lo[1:]>hi[:-1])] if len(lo) else np.array([],bool)
        bad=np.zeros(N,bool); bad[id_[~(sgn!=0)]]=True; same=~new; same[:1]=False
        kk=np.where(same)[0]; bad[id_[kk[sgn[kk]!=sgn[kk-1]]]]=True
        ncl=np.bincount(id_[new],minlength=N); bad|=ncl!=np.array([c_[nm] for c_ in cn]); ok&=~bad
        print("  centre roots",nm,"not certified:",bad.sum(),flush=True)
    return ok
if __name__=="__main__":
    model=sys.argv[1]; G=4.5 if model=="main" else 0.0
    hit,info=curves(); R=np.concatenate([np.geomspace(.0117,.1,1500)[:-1],np.linspace(.1,16,24000)])
    rows={};wrow=[];C=[(i,j) for i in range(64) for j in range(64)]; pts=[];cn=[];dom=[];T={}
    from fractions import Fraction as Q
    for i,j in C:
        ts={}
        for x in(0,1,2,3,4,5,6,7,8):
            u,v=((.5,.5),(0,0),(0,1),(1,0),(1,1),(.5,0),(.5,1),(0,.5),(1,.5))[x]
            if i==0 and u==0: continue
            ts[u,v]=ftuple((i+u)/40,5*(j+v)/256,R)
        T[i,j]=ts; t0=ts[.5,.5]; pts.append(((i+.5)/40,5*(j+.5)/256)); cn.append(t0[2]); dom.append(max(t0[3][0]+1e-6,t0[3][1][-1]*(1-1e-4) if len(t0[3][1]) else 0))
    dom=np.array(dom); ok=certify_counts(pts,cn,dom)
    out=[];wo=[];stat={}
    for q,(i,j) in enumerate(C):
        ts=T[i,j]; st={v[0] for v in ts.values()}; tags=hit.get((i,j),set()); t0=ts[.5,.5][0]
        if i==0 and (j==0 or t0[0]!=2 or 5*(j+1)/256>=1): s,why="UNDECIDED","KEY_W0"
        elif len(st)>1: s,why="UNDECIDED","KEY_TUPLES" if tags else "KEY_CONFLICT"
        elif tags: s,why="UNDECIDED","KEY_NEAR:"+"+".join(sorted(tags))
        elif not ok[q]: s,why="UNDECIDED","KEY_POINT"
        else: s,why="MEASURED",""
        stat[s+why.split(":")[0]]=stat.get(s+why.split(":")[0],0)+1
        out.append(",".join(map(str,(i,j,s)+(t0 if s=="MEASURED" else ("","","",""))+(why,))))
        if s=="MEASURED":
            for (d,nm) in ts[.5,.5][1]:
                for (u,v),tt in sorted(ts.items()): wo.append(f"{i},{j},{d},{nm},{u},{v},{tt[1][d,nm]:.12f}")
    open(f"key_{model}.csv","w").write("i,j,status,h,n,e_plus,e_minus,reason\n"+"\n".join(out)+"\n")
    open(f"keywidth_{model}.csv","w").write("i,j,dir,name,u,v,width\n"+"\n".join(wo)+"\n")
    print(stat)
    for f in(f"key_{model}.csv",f"keywidth_{model}.csv"): print(hashlib.sha256(open(f,"rb").read()).hexdigest(),f)
