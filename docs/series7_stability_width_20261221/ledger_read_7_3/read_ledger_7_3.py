"""Audit's own reader of the production ledger of the primary bundle (7-3). Exact integer arithmetic; no bundle code.
For every certificate, from the numbers in the ledger only: S upper triangular, invertible; box contains center+S*y_box;
S^T H S - I has row sums < 1 (Hessian positive definite on the box); Krawczyk image strictly inside y_box, ||I-CJ|| < 1;
sign of V matches the label; b coefficient > 0; J contains S^T H_box S. Usage: reader ledger csvdir part nparts"""
import json,sys,csv,time
from fractions import Fraction as Q
from math import lcm
def den(v): return int(v.split('/')[1]) if isinstance(v,str) and '/' in v else 1
def num(v,D):
    if isinstance(v,str) and '/' in v: a,b=v.split('/'); return int(a)*(D//int(b))
    return int(v)*D
def flat(o): 
    if isinstance(o,list):
        for x in o: yield from flat(x)
    else: yield o
def sc(o):
    D=1
    for v in flat(o): D=lcm(D,den(v))
    f=lambda o:[f(x) for x in o] if isinstance(o,list) else num(o,D)
    return f(o),D
def mul(c,a): return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])
def imul(a,b):
    p=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]); return min(p),max(p)
def lin(c,v):
    lo=hi=0
    for a,b in zip(c,v):
        if a:
            p=mul(a,b); lo+=p[0]; hi+=p[1]
    return lo,hi
def ab(p): return max(abs(p[0]),abs(p[1]))
L,D,part,np_=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); t0=time.time()
C0={k:{(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(f'{D}/cells_{k}.csv'))} for k in('main','check')}; E0={int(r['i']):r for r in csv.DictReader(open(D+'/edges_main.csv'))}
st={}; bad=[]; mx={}
for ln,l in enumerate(open(L,encoding='utf-8')):
    if ln%np_!=part: continue
    r=json.loads(l); k=r['kind']; s=r.get('status','-'); 
    if k=='header': continue
    row=C0[k][r['i'],r['j']] if k in C0 else E0[r['i']] if k=='edge' else None
    if k in C0 and row['status']!=s: bad.append((ln,'csv label'))
    if s in('X','U') : st[k,s]=st.get((k,s),0)+1; continue
    a=r['attempts'][-1]; N=len(a['center']); ok={}
    S,ds=sc(a['S']); C,dc=sc(a['C']); y,dy=sc(a['y_box']); H,dh=sc(a['H_box']); J,dj=sc(a['jacobian_y']); f,df=sc(a['gradient_center'])
    ok['S']=all(S[i][j]==0 for i in range(N) for j in range(i)) and all(S[i][i]!=0 for i in range(N))
    for i in range(N):
        h=lin(S[i],y); c=Q(a['center'][i]); ok['box']=ok.get('box',True) and Q(a['box'][i][0])<=c+Q(h[0],ds*dy) and c+Q(h[1],ds*dy)<=Q(a['box'][i][1])
    m=len(H); ST=[[S[p][q] for p in range(m)] for q in range(m)]
    HS=[[lin(ST[j],H[i]) for j in range(m)] for i in range(m)]
    U=ds*ds*dh; eta=0; rel=True
    for i in range(m):
        t=0
        for j in range(m):
            p=lin(ST[i],[HS[q][j] for q in range(m)]); rel=rel and J[i][j][0]*U<=p[0]*dj and p[1]*dj<=J[i][j][1]*U; e=U if i==j else 0; t+=max(abs(p[0]-e),abs(p[1]-e))
        eta=max(eta,t)
    ok['pd']=eta<U; qn=0; T=dc*dj; F=dc*df*1
    for i in range(N):
        g=lin(C[i],f); lo,hi=Q(-g[1],dc*df),Q(-g[0],dc*df); A=B=0; rs=0
        for j in range(N):
            e=lin(C[i],[J[q][j] for q in range(N)]); u=T if i==j else 0; e=(u-e[1],u-e[0]); rs+=ab(e); p=imul(e,y[j]); A+=p[0]; B+=p[1]
        lo+=Q(A,T*dy); hi+=Q(B,T*dy); ok['krawczyk']=ok.get('krawczyk',True) and Q(y[i][0],dy)<lo and hi<Q(y[i][1],dy); qn=max(qn,Q(rs,T))
    ok['q']=qn<1; v=[Q(x) for x in a['v']]
    if k!='edge': ok['sign']=(s=='P' and v[0]>0) or (s=='N' and v[1]<0)
    if k in C0: ok['csv v']=Q(row['v_lo'])<=v[0] and v[1]<=Q(row['v_hi']) and v[0]-Q(row['v_lo'])<Q(1,10**9) and Q(row['v_hi'])-v[1]<Q(1,10**9)
    if k=='edge':
        gb=a['box'][10]; ok['V=0 inside']=v[0]<=0<=v[1]; st.setdefault('edge_g',[]).append((r['i'],float(Q(gb[0])),float(Q(gb[1])),row['zero_lo'],row['zero_hi']))
    if a['b_coef']: ok['b']=Q(a['b_coef'][0])>0; mx['min b']=min(mx.get('min b',9e99),float(Q(a['b_coef'][0])))
    if k!='edge': ok['J covers S^T H S']=rel
    else: st['edge J covers',rel]=st.get(('edge J covers',rel),0)+1
    st[k,s]=st.get((k,s),0)+1; mx[k,'q']=max(mx.get((k,'q'),0),float(qn)); mx[k,'eta']=max(mx.get((k,'eta'),0),float(Q(eta,U)))
    if not all(ok.values()): bad.append((ln,k,r.get('i'),r.get('j'),[x for x in ok if not ok[x]]))
print(json.dumps(dict(counts={str(k):v for k,v in st.items() if k!='edge_g'},max={str(k):v for k,v in mx.items()},bad=bad[:20],nbad=len(bad),edges=st.get('edge_g',[]),sec=round(time.time()-t0)),ensure_ascii=False,indent=1))
