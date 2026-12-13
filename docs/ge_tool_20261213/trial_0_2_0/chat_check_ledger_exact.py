import json,sys
from fractions import Fraction as F
def iv(op,a,b=None):
    if op=='add': return (a[0]+b[0],a[1]+b[1])
    if op=='sub': return (a[0]-b[1],a[1]-b[0])
    if op=='mul':
        v=[x*y for x in a for y in b]; return (min(v),max(v))
    if op=='sq':
        lo,hi=a; m=[abs(lo),abs(hi)]; l=0 if lo<=0<=hi else min(m)**2; return (l,max(m)**2)
    if op=='clip':
        l,h=max(a[0],b[0]),min(a[1],b[1]); return 'EMPTY' if l>h else (l,h)
def ev(e,box):
    op=e[0]
    if op=='axis': return box[e[1]]
    if op=='q': q=F(e[1]); return (q,q)
    args=[ev(c,box) for c in e[1:]]
    for x in args:
        if isinstance(x,str): return x
    return iv(op,*args)
lines=open(sys.argv[1],'rb').read().split(b'\n')
h=json.loads(lines[0]); dom=[tuple(map(F,d)) for d in h['domain']]
tot=0; vol=F(0); bad=0; dec={}
def dombox(path):
    b=[list(x) for x in dom]
    for ax,side in path:
        lo,hi=b[ax]; m=(lo+hi)/2; b[ax]=[lo,m] if side==0 else [m,hi]
    return b
for ln in lines[1:]:
    if not ln.strip(): continue
    L=json.loads(ln); box=[tuple(map(F,x)) for x in L['box']]
    assert [list(x) for x in box]==dombox(L['path']),'path/box'
    v=1
    for lo,hi in box: v*=hi-lo
    vol+=v; tot+=1; dec[(L['decision'],L['label'])]=dec.get((L['decision'],L['label']),0)+1
    if L['observed'] is not None:
        for e,o in zip(h['problem']['probes'],L['observed']):
            r=ev(e,box)
            exp= r if isinstance(r,str) else [str(r[0]) if r[0].denominator>1 else str(r[0].numerator), str(r[1]) if r[1].denominator>1 else str(r[1].numerator)]
            if exp!=o: bad+=1; print('MISMATCH',L['path'],e,o,exp)
dv=1
for lo,hi in dom: dv*=hi-lo
print(sys.argv[1],'leaves',tot,'vol',vol,'domvol',dv,'probe mismatches',bad,dec)
