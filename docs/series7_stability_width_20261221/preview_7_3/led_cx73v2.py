# own reader: recompute congruence, eta, Krawczyk image and energy sign from the ledger numbers (exact rationals)
import json,sys
from fractions import Fraction as Q
def iv(p): return Q(p[0]),Q(p[1])
def mul(a,b):
    p=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]); return min(p),max(p)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def lin(c,v):
    s=(Q(0),Q(0))
    for a,b in zip(c,v): s=add(s,mul((a,a),b))
    return s
n=bad=0;mx=0;mb=None;wid=0
for l in open(sys.argv[1]):
    r=json.loads(l)
    if r['kind'] not in('main','anchor','edge') or not r.get('attempts'): continue
    a=r['attempts'][-1]; N=len(a['center']); S=[[Q(v) for v in w] for w in a['S']]; C=[[Q(v) for v in w] for w in a['C']]
    y=[iv(p) for p in a['y_box']]; ok=[]
    ok.append(all(S[i][j]==0 for i in range(N) for j in range(i)) and all(S[i][i]>0 for i in range(N)))
    # hull contains c+S y
    c=[Q(v) for v in a['center']]; box=[iv(p) for p in a['box']]
    for i in range(N):
        h=lin(S[i],y); ok.append(box[i][0]<=c[i]+h[0] and c[i]+h[1]<=box[i][1])
    H=[[iv(p) for p in w] for w in a['H_box']]; m=len(H)
    HS=[[lin([S[k][j] for k in range(m)],[H[i][k] for k in range(m)]) for j in range(m)] for i in range(m)]
    M=[[lin([S[k][i] for k in range(m)],[HS[k][j] for k in range(m)]) for j in range(m)] for i in range(m)]
    eta=max(sum(max(abs(M[i][j][0]-(i==j)),abs(M[i][j][1]-(i==j))) for j in range(m)) for i in range(m)); ok.append(eta<1)
    J=[[iv(p) for p in w] for w in a['jacobian_y']]; f=[iv(p) for p in a['gradient_center']]
    q=Q(0)
    for i in range(N):
        cf=lin(C[i],f); K=(-cf[1],-cf[0]); row=Q(0)
        for j in range(N):
            e=lin(C[i],[J[k][j] for k in range(N)]); e=(Q(i==j)-e[1],Q(i==j)-e[0]); row+=max(abs(e[0]),abs(e[1])); K=add(K,mul(e,y[j]))
        ok.append(y[i][0]<K[0] and K[1]<y[i][1]); q=max(q,row)
    ok.append(q<1); v=iv(a['v'])
    if r['kind']!='edge': ok.append((v[0]>0 and r['status']=='P') or (v[1]<0 and r['status']=='N')); mb=min(mb or 9,Q(a['b_coef'][0])); wid=max(wid,float(v[1]-v[0]))
    n+=1; bad+=not all(ok); mx=max(mx,float(q),float(eta))
print('certificates',n,'bad',bad,'max(q,eta) %.2e'%mx,'min b coef lower %.3e'%float(mb),'max V width %.1e'%wid)
