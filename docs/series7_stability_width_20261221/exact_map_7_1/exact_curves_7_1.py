"""Exact discriminants/resultants in (w,t), t=w*gamma, by rational interpolation. Weights: mass 1, x 1, w 2, t 3."""
from fractions import Fraction as F
import random
def trim(p):
    while p and p[-1]==0: p.pop()
    return p
def res(p,q):
    p,q=trim([F(a) for a in p]),trim([F(a) for a in q]); r=F(1)
    while True:
        if not p or not q: return F(0)
        m,n=len(p)-1,len(q)-1
        if n==0: return r*q[0]**m
        if m<n:
            if m*n%2: r=-r
            p,q=q,p; continue
        a=p[:]
        while len(a)-1>=n and a:
            c=a[-1]/q[-1]; k=len(a)-1-n
            for i in range(n+1): a[i+k]-=c*q[i]
            a.pop(); trim(a)
        if not a: return F(0)
        d=len(a)-1
        r*=(-1)**(m*n)*q[-1]**(m-d)
        p,q=q,a
def dx(p): return [k*a for k,a in enumerate(p)][1:]
def disc(p): n=len(p)-1; return (-1)**(n*(n-1)//2)*res(p,dx(p))/F(p[-1])
POL={'H':lambda w,t:[t,w,-2,1],'A':lambda w,t:[-2*t,-w,0,1],
 'P':lambda w,t:[t*t,2*w*t,w*w,2*t-w,2*w,-3,1],'M':lambda w,t:[-8*t*t,-9*w*t,-3*w*w,11*t+2*w,6*w,-6,1]}
def interp1(xs,ys):
    n=len(xs); c=list(ys)
    for j in range(1,n):
        for i in range(n-1,j-1,-1): c[i]=(c[i]-c[i-1])/(xs[i]-xs[i-j])
    p=[F(0)]
    for i in range(n-1,-1,-1):
        p=[F(0)]+p
        for k in range(len(p)-1): p[k]-=xs[i]*p[k+1]
        p[0]+=c[i]
    return p[:n]
def interp(fn,dw,dt):
    ws=[F(k+1) for k in range(dw+1)]; ts=[F(k+1) for k in range(dt+1)]
    rows=[interp1(ts,[fn(w,t) for t in ts]) for w in ws]
    out={}
    for b in range(dt+1):
        for a,c in enumerate(interp1(ws,[r[b] for r in rows])):
            if c: out[a,b]=c
    return out
def ev(p,w,t): return sum(c*w**a*t**b for (a,b),c in p.items())
def div(p,q):
    p=dict(p); lq=max(q); out={}
    while p:
        l=max(p); k=(l[0]-lq[0],l[1]-lq[1])
        if min(k)<0: return None
        c=p[l]/q[lq]; out[k]=c
        for m,v in q.items():
            e=(m[0]+k[0],m[1]+k[1]); p[e]=p.get(e,0)-c*v
            if not p[e]: del p[e]
    return out
def strip(p,facs):
    d={}
    for n,q in facs.items():
        while (r:=div(p,q)) is not None and p: p=r; d[n]=d.get(n,0)+1
    return p,d
def show(p): return ' + '.join(f'{c}*w^{a}*t^{b}' for (a,b),c in sorted(p.items(),reverse=True))
def build():
    E={}
    for n in 'HAPM':
        W={'H':6,'A':6,'P':30,'M':30}[n]; E['disc'+n]=interp(lambda w,t:disc(POL[n](w,t)),W//2,W//3)
    for a,b in ('HA','HP','HM','AP','AM','PM'):
        W=(len(POL[a](1,1))-1)*(len(POL[b](1,1))-1); E['res'+a+b]=interp(lambda w,t:res(POL[a](w,t),POL[b](w,t)),W//2,W//3)
    return E
if __name__=='__main__':
    # lemma check with random jets: sigma = p*(3f'/2+x f''/2) - (x f'/2) p'
    for _ in range(100):
        f,f1,f2,x=[F(random.randint(-99,99),7) for _ in range(4)]
        assert 3*f*f1-2*x*f1**2+x*f*f2==(2*f-x*f1)*(3*f1+x*f2)/2-(x*f1/2)*(f1-x*f2)
    print('lemma identity OK (100 random jets)')
    E=build(); random.seed(1)
    fac={'w':{(1,0):F(1)},'t':{(0,1):F(1)},'DH':E['discH'],'DA':E['discA']}
    for n,p in E.items():
        for _ in range(3):
            w,t=F(random.randint(1,99),7),F(random.randint(1,99),5)
            v=disc(POL[n[4]](w,t)) if n[:4]=='disc' else res(POL[n[3]](w,t),POL[n[4]](w,t)); assert v==ev(p,w,t)
        r,d=strip(p,fac) if n not in('discH','discA') else (p,{})
        print(n,'known factors',d,'| rest:',show(r))
