# 7-4: comparison and unsealing. usage: python3 -I compare_7_4.py   (from the folder that holds result_7_4/ and result_7_3/)
import csv,hashlib
from decimal import Decimal as D
from fractions import Fraction as Q
sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest(); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'))); R='result_7_4/'
for f,h in (('primary/points.csv','9a47b6e981656c09'),('primary/cells_primary.csv','ab51bcde2e677a8d'),('check/cells_check.csv','18c3ed53634e2c64'),('key/key_7_4_float.csv','f672122d8b218ed5')): assert sha(R+f).startswith(h),f
P=rd(R+'primary/cells_primary.csv'); C=rd(R+'check/cells_check.csv'); K={int(r['k']):r for r in rd(R+'key/key_7_4_float.csv')}; pts=rd(R+'primary/points.csv')
assert len(P)==len(C)==400 and [int(r['k']) for r in pts]==list(range(-100,100))
A={}
for a,b in zip(P,C):
    assert (a['k'],a['i'],a['j'],a['g_eff'])==(b['k'],b['i'],b['j'],b['g_eff']); k=int(a['k']); g=int(a['g_eff']); c=6 if int(a['i'])%2 else 2; assert int(a['i'])==k+11 and g==78800+8*int(a['j'])+c
    for r in (a,b): lo,hi=D(r['v_lo']),D(r['v_hi']); assert lo<=hi and (r['status']=='P' and lo>0 or r['status']=='N' and hi<0)
    A.setdefault(k,[]).append((g,a,b))
same=sum(a['status']==b['status'] for a,b in zip(P,C)); inside=sum(D(b['v_lo'])<=D(a['v_lo']) and D(a['v_hi'])<=D(b['v_hi']) for a,b in zip(P,C))
ok=all(len(v)==2 and v[1][0]==v[0][0]+8 and (v[0][1]['status'],v[1][1]['status'])==('N','P') for v in A.values())
print('labels equal',same,'of 400; primary interval inside checker interval',inside,'; every column N then P at neighbours',ok)
kp=sum(int(K[k]['g_neg'])==v[0][0] and int(K[k]['g_pos'])==v[1][0] for k,v in A.items()); d=max(max(abs(D(v[0][1]['v_lo'])-D(K[k]['v_neg'])),abs(D(v[1][1]['v_lo'])-D(K[k]['v_pos']))) for k,v in A.items()); print('sealed float key: same points in',kp,'of 200 columns; largest |V difference|',d)
p3={(int(r['i']),int(r['j'])):r for r in rd('result_7_3/primary/cells_main.csv')}; n=0; w=0
for a in P:
    q=p3.get((int(a['i']),int(a['j'])))
    if q: n+=1; assert q['status']==a['status'] and max(D(q['v_lo']),D(a['v_lo']))<=min(D(q['v_hi']),D(a['v_hi'])); w=max(w,abs(D(q['v_lo'])-D(a['v_lo'])))
print('points shared with 7-3',n,'same label and overlapping intervals; largest difference of lower ends',w)
pos=sorted(((D(v[1][1]['v_hi']),k,v) for k,v in A.items())); print('smallest positive V per column:')
for h,k,v in pos[:8]: a,b=v[1][1],v[1][2]; print(' k=%d n1=%s g=%d  primary [%s, %s]  checker [%s, %s] stage %s'%(k,Q(2,3)+Q(4*k,3),v[1][0],a['v_lo'],a['v_hi'],b['v_lo'],b['v_hi'],b['stage']))
assert pos[0][0]<min(D(v[1][1]['v_lo']) for h,k,v in pos[1:]); print('the smallest is below all others in the primary bundle:',True,'; in the checker bundle:',D(pos[0][2][1][2]['v_hi'])<min(D(v[1][2]['v_lo']) for h,k,v in pos[1:]))
neg=max((D(v[0][1]['v_lo']),k,v[0][0]) for k,v in A.items()); print('negative value nearest 0:',neg)
wd=lambda L:sorted(D(r['v_hi'])-D(r['v_lo']) for r in L)[200]; print('median width primary %.3g checker %.3g'%(wd(P),wd(C)))
# spread of the gap, from the certified values: u = V_pos/(V_pos-V_neg)  (linear in g)
u=sorted(float(D(v[1][1]['v_lo'])/(D(v[1][1]['v_lo'])-D(v[0][1]['v_hi']))) for v in A.values()); N=len(u); ks=max(max((i+1)/N-x,x-i/N) for i,x in enumerate(u)); s=[float(D(v[1][1]['v_lo'])-D(v[0][1]['v_hi'])) for v in A.values()]; m=float(pos[0][0]); q=1
for x in s: q*=1-min(1,m/x)
print('u: KS %.4f limit %.4f; step of V per 8 in g: %.2f to %.2f; expected size of the smallest 1/sum(1/s)=%.4f; chance of one as small or smaller %.3f'%(ks,1.36/N**.5,min(s),max(s),1/sum(1/x for x in s),1-q))
for L in (11,25,50,100): B=[v for k,v in A.items() if -L<=k<L]; print(' columns',len(B),'smallest V %.4f'%min(float(v[1][1]['v_lo']) for v in B),'expected size %.4f'%(1/sum(1/float(D(v[1][1]['v_lo'])-D(v[0][1]['v_hi'])) for v in B)))
