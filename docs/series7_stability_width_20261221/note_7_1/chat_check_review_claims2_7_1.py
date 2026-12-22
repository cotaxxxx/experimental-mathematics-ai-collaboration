import csv, json, sys, math
from fractions import Fraction as F
from collections import Counter
import numpy as np
R='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/result_7_1/'
LED='/mnt/user-data/uploads/dc1921e8-main_-_ledger.jsonl'
def cells(f): return {(int(r['i']),int(r['j'])):(r['e'] if r['status']=='MEASURED' else None,r['reason']) for r in csv.DictReader(open(R+f,encoding='utf-8'))}
def widths(f): return {(int(r['i']),int(r['j']),r['name']):(F(r['lo']),F(r['hi'])) for r in csv.DictReader(open(R+f,encoding='utf-8'))}
p,c=cells('primary_cells_main.csv'),cells('checker_cells_main.csv'); pw,cw=widths('primary_widths_main.csv'),widths('checker_widths_main.csv')
pcw,ccw=widths('primary_widths_check.csv'),widths('checker_widths_check.csv')
print('E5-1 U_ORDER vs checker',Counter(c[k][0] or c[k][1] for k in p if p[k][1]=='U_ORDER'))
print('E5-3 seconds',161.565+24.926+200.912+48.394,'recorded',(18*3600+48*60+51)-(18*3600+41*60+35))
nar=[k for k in pcw if pcw[k][1]-pcw[k][0]<ccw[k][1]-ccw[k][0]]
print('R2 check rows primary narrower',len(nar),sorted({(k[0],k[2]) for k in nar}))
for n,d in (('primary',pcw),('checker',ccw)): print('R1',n,'distinct (i,name)',len({(k[0],k[2]) for k in d}),'j-independent',all(d[k]==d[k[0],0,k[2]] for k in d))
# PAIR leaves of the primary ledger against the checker's cell
lab=Counter(); ok=out=0
with open(LED) as f:
    next(f)
    for row in map(json.loads,f):
        if row.get('label')!='PAIR': continue
        (u,v),(s,t)=[tuple(map(F,q)) for q in row['box']]; k=(int(40*u),int(8*s)); lab[c[k][0] or 'checker '+c[k][1]]+=1
        W={a:tuple(map(F,row['witness'][a])) for a in (2,3,5,4,6)}
        for nm,a,b in (('l1',3,2),('g1',6,3)):
            if (*k,nm) in cw:
                lo,hi=W[a][0]-W[b][1],W[a][1]-W[b][0]; L,H=cw[(*k,nm)]
                if hi<L or H<lo: out+=1
                else: ok+=1
print('E1 PAIR leaves: checker label of the parent cell',dict(lab),'width intervals meeting',ok,'disjoint',out)
# S2 horizon boundary: discriminant of x^3-2x^2+wx+wg
def disc3(b,c_,d): return 18*b*c_*d-4*b**3*d+b*b*c_*c_-4*c_**3-27*d*d
bad=0
for a in range(1,30):
    for b in range(0,30):
        w,g=F(a,17),F(b,5); q=4*w*w+(27*g*g+36*g-4)*w-32*g
        bad+= disc3(F(-2),w,w*g)!=-w*q
print('S2 disc H = -w*(4w^2+(27g^2+36g-4)w-32g): mismatches',bad)
q=lambda w,g:4*w*w+(27*g*g+36*g-4)*w-32*g
b1=b2=0
for (i,j) in c:
    l=p[i,j][0] or c[i,j][0]
    if not l: continue
    v=[q(F(a,40),F(b,8)) for a in (i,i+1) for b in (j,j+1)]
    if l=='I-inf': b1+=max(v)>=0
    else: b2+=min(v)<=0
print('S2 corners: horizon cells not all q<0:',b1,' no-horizon cells not all q>0:',b2)
# own float point check: corners and centres
def struct(w,g):
    t=w*g
    pol={'H':[1,-2,w,t],'A':[1,0,-w,-2*t],'P':[1,-3,2*w,2*t-w,w*w,2*w*t,t*t],'M':[1,-6,6*w,11*t+2*w,-3*w*w,-9*w*t,-8*t*t]}
    r={}
    for n,cf in pol.items():
        z=np.roots(cf); r[n]=sorted(x.real for x in z if abs(x.imag)<1e-9*max(1,abs(x)) and x.real>1e-7)
    x0=max(r['H']) if r['H'] else 0
    ev=sorted([(x,n) for n in 'APM' for x in r[n] if x>x0+1e-9]); pts=[x0]+[x for x,_ in ev]+[50.]
    good=[]
    for a,b in zip(pts,pts[1:]):
        m=(a+b)/2; good.append(all(np.polyval(pol[n],m)>0 for n in 'HAPM'))
    E=[];cur=None
    for k,b in enumerate(good):
        if b and not cur: cur=(ev[k-1][0],{'A':'S','P':'P','M':'I'}[ev[k-1][1]])
        if not b and cur: E.append((cur,(ev[k-1][0],{'A':'S','P':'P','M':'O'}[ev[k-1][1]])));cur=None
    if cur: E.append((cur,(None,'inf')))
    e='|'.join(a[1]+'-'+b[1] for a,b in E); w_={}
    if len(E)>1: w_={'l1':E[0][1][0]-E[0][0][0],'g1':E[1][0][0]-E[0][1][0]}
    return e,w_
mis=n=wo=wn=0; typ=Counter()
for (i,j) in c:
    l=p[i,j][0] or c[i,j][0]
    if not l: continue
    for a,b in ((.5,.5),(.1,.1),(.1,.9),(.9,.1),(.9,.9)):
        e,W=struct((i+a)/40,(j+b)/8); n+=1; mis+= e!=l
        for nm,x in W.items():
            for d in (pw,cw):
                if (i,j,nm) in d: wn+=1; wo+= not(float(d[i,j,nm][0])-1e-9<=x<=float(d[i,j,nm][1])+1e-9)
print('own float points',n,'type mismatch',mis,'width checks',wn,'outside',wo)
# R4 general gamma limits
for g in (0.125,1,4.5,8):
    w0=(-(27*g*g+36*g-4)+math.sqrt((27*g*g+36*g-4)**2+512*g))/8
    print('gamma',g,'w_H',round(w0,7),struct(w0*(1+1e-8),g))
print('S1 256w^2-288w-27 at 9/16+3sqrt3/8:',256*(9/16+3*3**.5/8)**2-288*(9/16+3*3**.5/8)-27,'l1',.75+3**.5/2-math.sqrt(9/16+3*3**.5/8))
