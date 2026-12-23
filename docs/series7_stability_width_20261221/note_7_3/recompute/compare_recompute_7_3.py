"""Audit: cell-by-cell comparison of the reviewer's float recomputation with both bundles, and check of the appendix table in draft 2."""
import csv,re
from fractions import Fraction as Q
R=lambda f:list(csv.DictReader(open(f,encoding='utf-8')))
D='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/'
p={(int(r['i']),int(r['j'])):r for r in R(D+'result_7_3/primary/cells_main.csv')}; c={(int(r['i']),int(r['j'])):r for r in R(D+'result_7_3/check/cells_main.csv')}
e={int(r['i']):r for r in R(D+'result_7_3/primary/edges_main.csv')}
q={}
for r in R(D+'note_7_3/recompute/recompute_7_3_cells.csv'):
    i=(Q(r['n1'])-Q(2,3))*3/4+11; assert i.denominator==1; i=int(i); j=Q(int(r['g_eff'])-78800-(6 if i%2 else 2),8); assert j.denominator==1; assert (i,int(j)) not in q; q[i,int(j)]=r
assert set(q)==set(p)==set(c) and len(q)==4048
print('labels = primary',sum(q[k]['label']==p[k]['status'] for k in q),' = check',sum(q[k]['label']==c[k]['status'] for k in q))
d=[]; inside=0; n=0
for k,r in q.items():
    if r['label']=='X': continue
    v=float(r['V_1e-36_M4^4']); lo,hi=float(p[k]['v_lo']),float(p[k]['v_hi']); d.append(max(lo-v,v-hi,0))
    if c[k]['status']!='U': n+=1; inside+=float(c[k]['v_lo'])<=v<=float(c[k]['v_hi'])
print('max distance from primary interval',max(d),' inside check interval',inside,'of',n)
s=[k for k in q if q[k]['label']=='P' and float(q[k]['V_1e-36_M4^4'])<279e-6*float(q[k]['D_1e-36_M4^4'])]; print('V<279ppm D:',len(s))
print('min hessian eig',min(float(r['min_hessian_eigenvalue']) for r in q.values() if r['label']!='X'))
rows=[l for l in open(D+'note_7_3/DRAFT2_7_3_JA_CLAUDE_CODE_20261223.md',encoding='utf-8') if re.match(r'\| −?\d+(/3)? \| \(',l)]; bad=[]; w=[]
for l in rows:
    a=[x.strip().replace('−','-') for x in l.strip().strip('|').split('|')]; n1=Q(a[0]); p1,q1=map(int,re.findall(r'-?\d+',a[1])); off=int(a[2].replace('g_eff','').replace(' ',''))
    lo,hi=map(int,a[3].split('〜')); i=int((n1-Q(2,3))*3/4+11); P=[int(q[i,j]['g_eff']) for j in range(184) if p[i,j]['status']=='P']; X=[int(q[i,j]['g_eff']) for j in range(184) if p[i,j]['status']=='X']; f=float(a[6]); z=(float(e[i]['zero_lo'])+float(e[i]['zero_hi']))/2
    alt=[y for y in range(-60,61) if y%8==4 and (n1-Q(5,6)*y).denominator==1 and (n1-Q(5,6)*y)%8==4]
    ok=[p1+Q(5,6)*q1==n1,p1%8==4,q1%8==4,Q(-4*q1,8)==off,(P[0]+off)%8==0,(min(P),max(P))==(lo,hi),len(P)==int(a[4]),abs(z-float(a[5]))<6e-4,max(P)<f<min(X),abs(q1)==min(map(abs,alt))]
    w.append(f-z); 
    if not all(ok): bad.append((a[0],ok))
print('appendix rows',len(rows),'bad',bad,' width',min(w),max(w))
