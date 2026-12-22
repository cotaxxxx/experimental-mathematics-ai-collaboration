# 7-1 査読：本題の独立な点検。python3 -I check_main_points_7_1.py result_7_1   (要 python-flint)
# 各区画の 3x3 の有理点で、H,A,P,M の実根を認証つき（arb）で隔離し、組と幅を直接求める。
import sys,csv
from fractions import Fraction as F
from collections import Counter
from flint import fmpz_poly,fmpq,ctx
ctx.prec=200
R=sys.argv[1]+'/'
def rr(c):
    from math import lcm
    d=1
    for v in c: d=lcm(d,F(v).denominator)
    p=fmpz_poly([int(F(v)*d) for v in c]); out=[]
    for r,m in p.complex_roots():
        if r.imag==0 and r.real>0: out.append((r.real,m))
    return sorted(out,key=lambda t:float(t[0].mid()))
def ev(c,x):
    v=0
    for a in reversed(c): v=v*x+a
    return v
def polys(w,t):
    H=[t,w,-2,1]; A=[-2*t,-w,0,1]
    P=[t*t,2*w*t,w*w,2*t-w,2*w,-3,1]           # N^2-3x^5-w x^3
    M=[-8*t*t,-9*w*t,-3*w*w,11*t+2*w,6*w,-6,1]
    return H,A,P,M
def structure(w,t):
    H,A,P,M=polys(F(w),F(t)); h=rr(H)
    if any(m>1 for _,m in h): return ('deg',),{}
    xp=h[-1][0] if h else None
    pts=[]
    for n,c in(('A',A),('P',P),('M',M)):
        for r,m in rr(c):
            if xp is None or r>xp:
                if m>1: return ('deg',),{}
                pts.append((r,n))
    pts.sort(key=lambda u:float(u[0].mid()))
    for a,b in zip(pts,pts[1:]):
        if not a[0]<b[0]: return ('deg',),{}
    s={'A':ev(A,F(0)) ,}
    # signs outside: all +; flip inward
    sg={'A':1,'P':1,'M':1}; regs=[dict(sg)]
    for r,n in reversed(pts): sg=dict(sg); sg[n]*=-1; regs.append(sg)
    regs=regs[::-1]; ins=[all(v>0 for v in q.values()) for q in regs]
    bands=[];cur=None
    for k,b in enumerate(ins):
        if b and cur is None:
            cur=(None,'?') if k==0 else (pts[k-1][0],{'A':'S','P':'P','M':'I'}[pts[k-1][1]])
        if not b and cur is not None:
            bands.append((cur,(pts[k-1][0],{'A':'S','P':'P','M':'O'}[pts[k-1][1]])));cur=None
    if cur is not None: bands.append((cur,(None,'inf')))
    e='|'.join(a[1]+'-'+b[1] for a,b in bands); W={}
    if len(bands)>1: W={'l1':bands[0][1][0]-bands[0][0][0],'g1':bands[1][0][0]-bands[0][1][0]}
    return (len(h),sum(n=='A' for _,n in pts),len(bands),e),W
def cells(p): return {(int(r['i']),int(r['j'])):((int(r['h']),int(r['a']),int(r['b']),r['e']) if r['status']=='MEASURED' else None,r['reason']) for r in csv.DictReader(open(R+p))}
def widths(p): return {(int(r['i']),int(r['j']),r['name']):(F(r['lo']),F(r['hi'])) for r in csv.DictReader(open(R+p))}
if __name__=='__main__':
    n=64; G={}
    for a in range(1,2*n+1):
        for b in range(2*n+1):
            w=F(a,80); g=F(b,16); G[a,b]=structure(w,w*g)
    pc,cc=cells('primary_cells_main.csv'),cells('checker_cells_main.csv')
    pw,cw=widths('primary_widths_main.csv'),widths('checker_widths_main.csv')
    print('types at grid points',Counter(v[0] for v in G.values()))
    for nm,c,wd in(('primary',pc,pw),('checker',cc,cw)):
        bad=[];pts=0;wo=0;wn=0
        for (i,j),(l,_) in c.items():
            if not l: continue
            for a in(0,1,2):
                for b in(0,1,2):
                    t,W=G[2*i+a,2*j+b]; pts+=1
                    if t!=l: bad.append((i,j,l,t))
                    for k in W:
                        lo,hi=wd[i,j,k]; wn+=1
                        if not (W[k]>=fmpq(lo.numerator,lo.denominator) and W[k]<=fmpq(hi.numerator,hi.denominator)): wo+=1
        print(nm,'points',pts,'mismatch',len(bad),bad[:3],'width points',wn,'outside',wo)
    und=[k for k in cc if not cc[k][0] and k[0]>0]; same=[]
    for i,j in und:
        ts={G[2*i+a,2*j+b][0] for a in(0,1,2) for b in(0,1,2)}
        if len(ts)==1: same.append((i,j,next(iter(ts))))
    print('undecided i>0',len(und),'of which 9 points agree',len(same),Counter(s[2] for s in same))
    rank={'I-inf':0,'S-P|I-inf':1,'S-O|I-inf':2,'S-inf':3}
    U={k:(pc[k][0] or cc[k][0]) for k in pc}
    br=lambda seq:sum(x>y for x,y in zip(seq,seq[1:]))
    print('row reversals',sum(br([rank[U[i,j][3]] for i in range(64) if U[i,j]])>0 for j in range(64)),'col',sum(br([rank[U[i,j][3]] for j in range(64) if U[i,j]])>0 for i in range(64)))
    for e in rank: print(e,'cells',sum(bool(u) and u[3]==e for u in U.values()),'both',sum(bool(pc[k][0]) and bool(cc[k][0]) and U[k][3]==e for k in U),'checker only',sum(not pc[k][0] and bool(cc[k][0]) and U[k][3]==e for k in U),'rows missing',[j for j in range(64) if not any(U[i,j] and U[i,j][3]==e for i in range(64))])
    print('primary reasons vs checker',Counter((pc[k][1],cc[k][0][3] if cc[k][0] else cc[k][1]) for k in pc if not pc[k][0]))
    rows=[j for j in range(64) if len({U[i,j][3] for i in range(64) if U[i,j]})==4]; print('rows with all four',len(rows))
    print('checker inner-band max/min width interval',max(float(v[1]-v[0]) for k,v in cw.items()),min(float(v[0]) for k,v in cw.items() if k[2]=='l1'))
    for f in('primary','checker'):
        d=widths(f+'_widths_check.csv'); print(f,'gamma0 widths independent of j',all(len({d[i,j,m] for j in range(64)})==1 for i,m in {(k[0],k[2]) for k in d}))
