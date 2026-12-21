# Claude's own independent check of the review's claims (not the reviewer's script).
import sys,csv,random,math
from fractions import Fraction as F
from collections import Counter
R=sys.argv[1]
# --- 1. algebraic identities of the proposition, exact at random rational (w,g,x) ---
ok=True
for _ in range(300):
    w=F(random.randint(1,400),250); g=F(random.randint(0,800),100); x=F(random.randint(1,600),100)
    a=w/x**2; b=w*g/x**3; S=1+a+b; T=3+a
    N=x**3+w*(x+g); Np=3*x**2+w; Npp=6*x
    P=N**2-x**3*Np
    A=1-a-2*b; B=1-2*a-5*b-a*a/3-a*b
    ok&= (x*S*S-T)*x**5==P                      # P=0 <=> xS^2=T
    ok&= 3*S*S-T==5*a+6*b+3*(a+b)**2
    ok&= A+B+3*S==5-4*b-a*a/3-a*b
    Fx=N**2/(x**3*Np); dlog=2*Np/N-3/x-Npp/Np   # F'/F
    ok&= x*dlog==3*B/(S*T)
    # f, D on the light ring only: use general formulas and check they reduce when xS^2=T
    f=1-2*x**2/N; K=5*w*x**3+9*g*w*x**2+w*w*x+2*g*w*w
    D=2-4*x**3*K/N**3
    ok&= D==2-4*(5*a+9*b+a*a+2*a*b)/(x*S**3)
print('identities exact at 300 random rational points:',ok)
# --- 2. float check of the proposition on the actual light ring ---
def bis(fn,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if fn(lo)*fn(m)<=0: hi=m
        else: lo=m
    return (lo+hi)/2
viol=0;n=0
for _ in range(20000):
    w=random.uniform(1e-4,5); g=random.uniform(0,20)
    P=lambda x:(x**3+w*(x+g))**2-x**3*(3*x*x+w)
    xs=[0.01*k for k in range(1,2001)]; rts=[bis(P,u,v) for u,v in zip(xs,xs[1:]) if P(u)*P(v)<0]
    if not rts: continue
    x=max(rts); N=x**3+w*(x+g); f=1-2*x*x/N
    if f<=0: continue
    K=5*w*x**3+9*g*w*x*x+w*w*x+2*g*w*w; D=2-4*x**3*K/N**3
    O2=f/x/x; L2=f*D/(2*x*x); n+=1
    if not(O2>1/27 and 0<L2<1/27): viol+=1
print('float: light-ring samples',n,'violations',viol)
# --- 3. own Sturm root counts at grid corners -> exact main key ---
def strip(p):
    while p and p[-1]==0: p.pop()
    return p
def rem(p,q):
    r=p[:]
    while len(r)>=len(q) and r:
        c=r[-1]/q[-1]; s=len(r)-len(q)
        for i,v in enumerate(q): r[i+s]-=c*v
        r.pop(); strip(r)
    return r
def npos(c):
    p=strip([F(v) for v in c])
    while p[0]==0: p.pop(0)
    if len(p)==1: return 0
    ch=[p,[i*p[i] for i in range(1,len(p))]]
    while True:
        r=rem(ch[-2],ch[-1])
        if not r: break
        ch.append([-v for v in r])
    if len(ch[-1])>1: return None   # repeated root -> degenerate
    def var(vals):
        v=[x for x in vals if x!=0]; return sum(1 for s,t in zip(v,v[1:]) if (s>0)!=(t>0))
    return var([q[0] for q in ch])-var([q[-1] for q in ch])
def corner(i,j):
    w=F(i,40); g=F(j,8)
    h=npos([w*g,w,-2,1]); p=npos([(g*w)**2,2*g*w*w,w*w,(2*g-1)*w,2*w,-3,1])
    if h is None or p is None or h==1 or p==1: return None
    return {(2,2):'2,1,0,+,-,+',(0,2):'0,1,1,+,-,+',(0,0):'0,0,0,none,none,none'}.get((h,p),'IMPOSSIBLE')
C={(i,j):corner(i,j) for i in range(1,65) for j in range(65)}
print('impossible corners',sum(v=='IMPOSSIBLE' for v in C.values()),'degenerate corners',sum(v is None for v in C.values()))
key={(i,j):(C[(i,j)] if i>0 and C[(i,j)] and C[(i,j)]==C[(i+1,j+1)] else None) for i in range(64) for j in range(64)}
print('exact main key:',Counter(key.values()))
def load(fn):
    d={}
    for m in csv.DictReader(open(R+fn)):
        d[(int(m['i']),int(m['j']))]=','.join(m[c] for c in ('h','L','t','s_Omega','s_lambda','s_Q')) if m['status']=='COUNTED' else None
    return d
U=set()
for s in ('primary','muse','gemini'):
    d=load(f'{s}_cells_main.csv'); cnt=[k for k,v in d.items() if v]; U|=set(cnt)
    print(s,'counted',len(cnt),'wrong vs exact key',sum(1 for k in cnt if d[k]!=key[k]))
print('union',len(U),'key decided',sum(v is not None for v in key.values()),'key-decided not in union',sum(1 for k,v in key.items() if v and k not in U))
miss=[k for k,v in key.items() if v and k not in U]
from collections import Counter as C2
print('159 by column i:',sorted(C2(k[0] for k in miss).items()))
print('159 by tuple:',C2(key[k] for k in miss))
