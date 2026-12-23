import csv,sys
from fractions import Fraction as Q
S='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/'
R=lambda f:list(csv.DictReader(open(f,encoding='utf-8')))
new=R(sys.argv[1]+'/recompute/recompute_7_3_cells.csv'); old=R(S+'note_7_3/recompute/recompute_7_3_cells.csv'); print(list(new[0]),len(new))
p={(int(r['i']),int(r['j'])):r for r in R(S+'result_7_3/primary/cells_main.csv')}
kk=[k for k in new[0]]; f=lambda r,*n:next(r[k] for k in n if k in r)
o={(Q(r['n1']),int(r['g_eff'])):r for r in old}; m=0; same=0; rep=0
for r in new:
    n1=Q(r['n1']); g=int(r['g_eff']); i=int((n1-Q(2,3))*3/4+11); j=(g-78800-(6 if i%2 else 2))//8
    m+=r['label']==p[i,j]['status']; same+=o[n1,g]['label']==r['label']
    a=[int(r[k]) for k in kk if k.lower() in('p1','p1prime','p2','p2prime')]
    G=int(r['g_of_ref1']) if 'g_of_ref1' in r else None
    if len(a)==4:
        p1,q1,p2,q2=(a if a[1]%8==4 else a); rep+= any(P1+Q(5,6)*Q1==n1 and P2+Q(5,6)*Q2==Q(2,3) and G-Q(Q1*Q2,8)==g and G%8==0 for P1,Q1,P2,Q2 in ((a[0],a[1],a[2],a[3]),(a[0],a[2],a[1],a[3])))
print('primary match',m,'same labels as first table',same,'representatives ok',rep)
