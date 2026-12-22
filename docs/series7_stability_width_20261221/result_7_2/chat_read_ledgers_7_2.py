# Audit's own reading of the 8,192 production ledgers of the primary bundle. No GeoEnclosure, no maker code.
# usage: chat_read_ledgers_7_2.py RESULT72P main|check
import json,sys,csv,hashlib,numpy as np
from fractions import Fraction as F
from collections import Counter
R,m=sys.argv[1:3]; G={"main":4.5,"check":0.}[m]; N=Counter(); bad=[]
def fail(tag,c): N["FAIL "+tag]+=1; bad.append((tag,c)) if len(bad)<30 else None
cells={(int(r["i"]),int(r["j"])):r for r in csv.DictReader(open(f"{R}/cells_{m}.csv"))}
wid={}
for r in csv.DictReader(open(f"{R}/widths_{m}.csv")): wid.setdefault((int(r["i"]),int(r["j"])),{})[r["dir"],r["name"]]=(F(r["lo"]),F(r["hi"]))
SL={"H":(0,1),"K":(2,),"KH":(),"Up":(3,4,5),"Um":(6,7,8),"Zp":(9,10),"Zm":(11,12)}
Q={k:[] for k in("H","A","U","Z","T")}     # rows: r(or t), w, a(signed), claimed sign
flip={"POS":"NEG","NEG":"POS"}; HDR=set()
def cover(sc,p,wt,c,box):
    """contiguity, windows=witnesses, sign alternation; returns roots; queues float sign tests"""
    nm=sc["name"]; base=nm.rstrip("02") if nm not in("H","K","KH") else nm; roots=[]; pos=None; sg=None
    if nm in("H","K"): first,last="NEAR_ZERO","TAIL"
    elif nm=="KH": first,last=None,"TAIL"
    else: first=last=None
    st={"H":F(0),"K":F(0),"KH":wt[1] and wt[1][1]}.get(nm)
    if base[0] in"UZ": st=(F(0) if base[0]=="U" else wt[2][1]) if nm.endswith("0") else wt[1][1]
    en=None if last=="TAIL" else F(4) if nm in("Up0","Um0") else F(16)
    if (p[0][0]=="NEAR_ZERO")!=(first=="NEAR_ZERO") or (p[-1][0]=="TAIL")!=(last=="TAIL"): fail("cover ends "+nm,c)
    pos=st; q0=[]
    for x in p:
        k=x[0]
        if k=="NEAR_ZERO": l,h,s=F(0),F(x[1]),x[2]
        elif k=="TAIL": l,h,s=F(x[1]),None,x[2]
        elif k in("SIGN","MONO"): l,h,s=F(x[1]),F(x[2]),x[3]
        elif k=="ROOT":
            l,h,s=F(x[1]),F(x[2]),None
            if wt[x[3]]!=(l,h) or x[3]!=SL[base][len(roots)]: fail("root window != witness "+nm,c)
            roots.append(x[3])
        else: fail("unknown piece "+k,c); return roots
        if l!=pos: fail("gap in cover "+nm,c)
        if s is None: sg=flip[sg]
        else:
            if sg is not None and s!=sg: fail("sign order "+nm,c)
            sg=s; q0+=[(float(y),s) for y in ((l,(l+h)/2,h) if h is not None else (l,l*2,l*50)) if y>0 or nm in("Up0","Um0")]
        pos=h; N["pieces"]+=1
    if last!="TAIL" and pos!=en: fail("cover end "+nm,c)
    kind="H" if nm=="H" else "A" if nm in("K","KH") else ("T" if nm in("Up0","Um0") else base[0]); s_=-1 if base.endswith("m") else 1
    (w0,w1),(a0,a1)=[tuple(map(float,b)) for b in box]
    for (w,a) in((w0,a0),(w0,a1),(w1,a0),(w1,a1),((w0+w1)/2,(a0+a1)/2)):
        for y,s in q0: Q[kind].append((y,w,s_*a,1 if s=="POS" else -1))
    return roots
def bands(h,rt,wt,c):
    n=0; out=[]
    for d in"pm":
        tr=lambda k:(wt[k][0]**2+wt[2][0],wt[k][1]**2+wt[2][1]) if (h==0 and k in SL["U"+d]) else wt[k]
        ev=sorted([(tr(k),"U") for k in rt["U"+d]]+[(tr(k),"Z") for k in rt["Z"+d]])
        for x,y in zip(ev,ev[1:]):
            if not x[0][1]<y[0][0]: fail("event windows overlap",c)
        nu,nz=sum(e[1]=="U" for e in ev),sum(e[1]=="Z" for e in ev); u=nu%2==0; z=nz%2==0; b=[]   # signs just above the start, from + at infinity
        if h==0 and d=="p": n=int(u)
        cur=("S",wt[2]) if h==0 and u and z else None
        if h and u: fail("U>0 at horizon",c)
        for w,k in ev:
            was=u and z
            if k=="U": u=not u
            else: z=not z
            now=u and z
            if now and not was: cur=("P" if k=="U" else "I",w)
            if was and not now: b.append((cur,("P" if k=="U" else "O",w))); cur=None
        if not(u and z): fail("not + at infinity",c)
        b.append((cur,("inf",None))); out.append(b)
    return n,out
for (i,j),row in cells.items():
    L=open(f"{R}/{m}/{i:02d}_{j:02d}/ledger.jsonl").read().splitlines(); hd=json.loads(L[0]); c=(i,j)
    HDR.add(hashlib.sha256(json.dumps(hd["problem"],sort_keys=True).encode()).hexdigest()); D=[[F(i,40),F(i+1,40)],[F(5*j,256),F(5*j+5,256)]]
    if [[F(x) for x in y] for y in hd["domain"]]!=D: fail("domain",c)
    vol=F(0); leaves=[json.loads(l) for l in L[1:]]; und=False; cl=[]; bx=[]
    for lf in leaves:
        b=[[F(x) for x in y] for y in lf["box"]]; bx.append(b); vol+=(b[0][1]-b[0][0])*(b[1][1]-b[1][0]); N["leaves"]+=1
        if not all(D[k][0]<=b[k][0]<b[k][1]<=D[k][1] for k in(0,1)): fail("leaf outside cell",c)
        if lf["decision"]!="DECIDED": und=True; N["undecided leaves"]+=1; continue
        N["decided leaves"]+=1; wt=[tuple(map(F,x)) if x else None for x in lf["witness"]]
        P={s["name"]:(s,p) for s,p in zip(hd["problem"]["scans"],lf["cover"]) if p}; rt={}
        h=2 if "KH" in P else 0
        if set(P)!=({"H","KH","Up2","Um2","Zp2","Zm2"} if h else {"H","K","Up0","Um0","Zp0","Zm0"}): fail("scan set",c)
        for nm,(s,p) in P.items(): rt[nm if nm in("H","K","KH") else nm[:-1]]=cover(s,p,wt,c,b)
        if len(rt["H"])!=h or (h==0 and len(rt["K"])!=1): fail("h/K count",c)
        n,o=bands(h,rt,wt,c); cl.append((str(h),str(n),*["|".join(x[0][0]+"-"+x[1][0] for x in q) for q in o],o))
    if vol!=F(1,8960)*0+(D[0][1]-D[0][0])*(D[1][1]-D[1][0]): fail("volume",c)
    for x in range(len(bx)):
        for y in range(x): 
            if all(max(bx[x][k][0],bx[y][k][0])<min(bx[x][k][1],bx[y][k][1]) for k in(0,1)): fail("leaves overlap",c)
    if row["status"]=="MEASURED":
        N["measured cells"]+=1
        if und: fail("measured with undecided leaf",c); continue
        T={x[:4] for x in cl}
        if T!={(row["h"],row["n"],row["e_plus"],row["e_minus"])}: fail("tuple != csv",c); continue
        W={}
        for x in cl:
            for d,q in zip("+-",x[4]):
                E=[e for b in q for e in b if e[1]]
                for k in range(len(E)-1):
                    nm=("l" if k%2==0 else "g")+str(k//2+1); v=(E[k+1][1][0]-E[k][1][1],E[k+1][1][1]-E[k][1][0]); u=W.get((d,nm)); W[d,nm]=v if u is None else (min(u[0],v[0]),max(u[1],v[1]))
        C=wid.get(c,{})
        if set(W)!=set(C): fail("width rows",c)
        else:
            for k in W:
                N["width rows"]+=1
                if not(C[k][0]<=W[k][0] and W[k][1]<=C[k][1]): fail("csv width not outward",c)
                if W[k][0]-C[k][0]>F(1,10**11) or C[k][1]-W[k][1]>F(1,10**11): fail("csv width loose",c)
    elif not und and len({x[:4] for x in cl})==1: N["undecided by join only"]+=1
print(m,"problem declarations:",len(HDR)); print(dict(N)); print(bad)
# float sign test of every piece at its ends and middle, 5 parameter points
def poly(r,w,a):
    t=G*w; S=r**3+w*r+t; A=r**3-w*r-2*t; q=np.sqrt(np.maximum(A,0)); P=(r**3-2*r*r+w*r+t)*S-r*r*A
    M=r**3*(r**3-6*r*r+6*w*r+11*t+2*w)-3*w*w*r*r-9*w*t*r-8*t*t; B=r*r*(-3*r**3+6*w*r+15*t)+w*w*r+3*w*t
    c=1+r**7; return (r*r*(S-2*r*r)+a*a*S)/(1+r**5),A/(1+r**3),(P+2*a*S*q)/(1+r**6),(r*M+a*a*B+8*a*r*A*q)/c
for k,ix in(("H",0),("A",1),("U",2),("Z",3),("T",2)):
    X=np.array(Q[k],float).reshape(-1,4)
    if not len(X): continue
    r=X[:,0]
    if k=="T":
        w=X[:,1]; lo=np.zeros(len(w)); hi=np.full(len(w),20.)
        for _ in range(60):
            q=(lo+hi)/2; s=q**3-w*q-2*G*w>0; hi=np.where(s,q,hi); lo=np.where(s,lo,q)
        r=hi+r*r
    v=poly(r,X[:,1],X[:,2])[ix]; o=v*X[:,3]
    print(m,"sign tests",k,len(X),"opposite:",int((o<-1e-13).sum()),"within rounding of 0:",int((np.abs(o)<=1e-13).sum()),"worst",float(o.min()))
