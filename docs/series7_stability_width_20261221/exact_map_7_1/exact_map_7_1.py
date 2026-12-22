"""Exact answer for the main model of 7-1 (after unsealing). Pure rational arithmetic."""
import csv, sys
from fractions import Fraction as F
from math import comb
from collections import Counter
from exact_curves_7_1 import build, strip, ev, POL, disc, dx
R=sys.argv[1]+'/'; OUT=sys.argv[2]
E=build(); fac={'w':{(1,0):F(1)},'t':{(0,1):F(1)},'DH':E['discH'],'DA':E['discA']}
DP=strip(E['discP'],fac)[0]; DM=strip(E['discM'],fac)[0]
def wg(p):
    q={(a+b,b):c for (a,b),c in p.items()}; m=min(a for a,b in q); return {(a-m,b):c for (a,b),c in q.items()}
C={'H':wg(E['discH']),'P':wg(DP),'M':wg(DM)}
def tosub(p,w0,dw,g0,dg):   # coefficients on unit square
    n=max(a for a,b in p); m=max(b for a,b in p); c=[[F(0)]*(m+1) for _ in range(n+1)]
    for (a,b),v in p.items():
        for i in range(a+1):
            ci=v*comb(a,i)*w0**(a-i)*dw**i
            for j in range(b+1): c[i][j]+=ci*comb(b,j)*g0**(b-j)*dg**j
    return c
def bern(p,w0,dw,g0,dg):
    c=tosub(p,w0,dw,g0,dg); n,m=len(c)-1,len(c[0])-1
    d=[[sum(F(comb(k,i),comb(n,i))*c[i][j] for i in range(k+1)) for j in range(m+1)] for k in range(n+1)]
    v=[sum(F(comb(l,j),comb(m,j))*d[k][j] for j in range(l+1)) for k in range(n+1) for l in range(m+1)]
    return min(v),max(v)
def sign(p,w0,dw,g0,dg,dep=0):
    """1/-1 if of constant sign on the closed box, 0 if a zero/sign change is certified, None if unresolved"""
    lo,hi=bern(p,w0,dw,g0,dg)
    if lo>0: return 1
    if hi<0: return -1
    s={(v>0)-(v<0) for v in (ev(p,w0+a*dw,g0+b*dg) for a in(0,1) for b in(0,1))}
    if 0 in s or len(s)>1: return 0
    if dep==7: return None
    if dep%2==0: q=[sign(p,w0+k*dw/2,dw/2,g0,dg,dep+1) for k in(0,1)]
    else: q=[sign(p,w0,dw,g0+k*dg/2,dg/2,dep+1) for k in(0,1)]
    if 0 in q or {1,-1}<=set(q): return 0
    return None if None in q else q[0]
def h_(p,x):
    r=F(0)
    for a in reversed(p): r=r*x+a
    return r
def sturm(p):
    s=[p,dx(p)]
    while len(s[-1])>1:
        a,b=s[-2][:],s[-1]
        while len(a)>=len(b):
            c=a[-1]/b[-1]; k=len(a)-len(b)
            for i in range(len(b)): a[i+k]-=c*b[i]
            a.pop()
            while a and a[-1]==0: a.pop()
        if not a: raise ValueError('multiple root')
        m=max(abs(v) for v in a); s.append([-v/m for v in a])
    return s
def var(s,x):
    v=[y for y in (h_(q,x) for q in s) if y]; return sum((a>0)!=(b>0) for a,b in zip(v,v[1:]))
def tup(w,g):
    pol={n:[F(a) for a in POL[n](w,w*g)] for n in 'HAPM'}; W=[]
    for n,p in pol.items():
        assert p[0]!=0
        s=sturm(p); st=[(F(0),F(64))]
        while st:
            a,b=st.pop(); k=var(s,a)-var(s,b)
            if k==0: continue
            if k==1 and h_(p,a)*h_(p,b)<0: W.append([a,b,n]); continue
            m=(a+b)/2
            if h_(p,m)==0: m=(a*3+b*4)/7
            st+=[(a,m),(m,b)]
    while True:
        W.sort(key=lambda z:(z[0]+z[1])); bad=set()
        for k in range(len(W)-1):
            if W[k][1]>=W[k+1][0]: bad|={k,k+1}
        if not bad: break
        for k in bad:
            a,b,n=W[k]; p=pol[n]; m=(a+b)/2; v=h_(p,m)
            if v==0: W[k][:2]=[m,m]; continue
            if v*h_(p,b)<0 : W[k][0]=m
            else: W[k][1]=m
    hs=[k for k,z in enumerate(W) if z[2]=='H']; st=hs[-1]+1 if hs else 0; S=W[st:]
    pts=[ (W[st-1][1]+(S[0][0] if S else 99))/2 if hs else S[0][0]/2 ]
    pts+=[(a[1]+b[0])/2 for a,b in zip(S,S[1:])]+[F(100)]
    good=[all(h_(pol[n],x)>0 for n in 'HAPM') for x in pts]; B=[]; cur=None
    for k,ok in enumerate(good):
        if ok and cur is None: assert k; cur={'A':'S','P':'P','M':'I'}[S[k-1][2]]
        if not ok and cur: B.append(cur+'-'+{'A':'S','P':'P','M':'O'}[S[k-1][2]]); cur=None
    if cur: B.append(cur+'-inf')
    return f"h={len(hs)},a={sum(z[2]=='A' for z in S)},b={len(B)},e={'|'.join(B)}"
def cells(f): return {(int(r['i']),int(r['j'])):(f"h={r['h']},a={r['a']},b={r['b']},e={r['e']}" if r['status']=='MEASURED' else None) for r in csv.DictReader(open(R+f,encoding='utf-8'))}
if __name__=='__main__':
    p,c=cells('primary_cells_main.csv'),cells('checker_cells_main.csv'); rows=[]; S=Counter(); bad=[]; odd=[]
    for i in range(64):
        for j in range(64):
            if i==0: ans='UNDECIDED:w=0'
            else:
                b=(F(i,40),F(1,40),F(j,8),F(1,8)); sg={k:sign(q,*b) for k,q in C.items()}
                if all(sg.values()): ans=tup(b[0]+b[1]/2,b[2]+b[3]/2)
                else:
                    T=set()
                    for u in (1,8,15):
                        for v in (1,8,15):
                            try: T.add(tup(b[0]+b[1]*u/16,b[2]+b[3]*v/16))
                            except (ValueError,AssertionError): pass
                    cr=''.join(k for k in 'HPM' if not sg[k])
                    if len(T)>1: ans='MIXED:'+cr
                    else: ans='CROSSED:'+cr; odd.append((i,j,cr,sorted(T)))
            rows.append((i,j,ans)); k=ans.split(':')[0]; k=k if k in('UNDECIDED','MIXED','CROSSED') else 'DECIDED'
            for nm,d in (('P',p),('C',c)):
                l=d[i,j]; S[nm,k,'none' if l is None else 'agree' if l==ans else 'DIFFER' if k=='DECIDED' else 'measured']+=1
                if l and k=='DECIDED' and l!=ans: bad.append((nm,i,j,l,ans))
            S['all',k]+=1
            if k=='DECIDED': S['type',ans]+=1
            if k=='DECIDED' and not c[i,j]: S['missed by both',ans]+=1
    with open(OUT,'w',encoding='utf-8',newline='') as f:
        f.write('i;j;answer\n'); f.writelines(f'{i};{j};{a}\n' for i,j,a in rows)
    for k,v in sorted(S.items(),key=str): print(k,v)
    print('bad',bad[:5]); print('crossed but one type seen',len(odd),odd[:80])
