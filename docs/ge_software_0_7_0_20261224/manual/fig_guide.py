# Figure 1 of the guide. Recomputes the example's leaves with exact Fractions, without the package. usage: python3 fig_guide.py ja|en
import sys; from fractions import Fraction as F
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
J=sys.argv[1]=='ja'; plt.rcParams['font.family']='Noto Sans CJK JP' if J else 'DejaVu Sans'; plt.rcParams['axes.unicode_minus']=False
L=[]
def go(a,b):
    lo,hi=a*a-4,b*b-4
    if hi<0: L.append((a,b,lo,hi,0))
    elif lo>0: L.append((a,b,lo,hi,2))
    elif b-a<=F(1,4): L.append((a,b,lo,hi,None))
    else: m=(a+b)/2; go(a,m); go(m,b)
go(F(0),F(4)); print(len(L),sum(x[4] is None for x in L),sum(x[1]-x[0] for x in L if x[4] is None)/4)
C={0:'#2a78d6',2:'#1a9a6c',None:'#e0a019'}; bg='#fcfcfb'
f,(p,q)=plt.subplots(2,1,figsize=(9,5.2),facecolor=bg,sharex=True,gridspec_kw=dict(height_ratios=[4,1],hspace=.12))
for x in (p,q):
    x.set_facecolor(bg); [x.spines[s].set_visible(False) for s in ('top','right')]
for a,b,lo,hi,k in L:
    p.add_patch(plt.Rectangle((a,lo),b-a,hi-lo,fc=C[k],alpha=.3,ec=C[k],lw=1.3)); q.add_patch(plt.Rectangle((a,0),b-a,1,fc=C[k],ec=bg,lw=2))
t=[i/50 for i in range(201)]; p.plot(t,[x*x-4 for x in t],color='#0b0b0b',lw=2); p.axhline(0,color='#888',lw=1); p.set_ylim(-5,13); p.set_xlim(0,4); p.set_ylabel('D = b² − 4')
N={0:('解なし（主張）','no solution (claimed)'),2:('2 個（主張）','2 solutions (claimed)'),None:('未決','undecided')}
p.legend(handles=[plt.Rectangle((0,0),1,1,fc=C[k],alpha=.6,label=N[k][0 if J else 1]) for k in (0,2,None)],frameon=False,loc='upper left')
q.set_yticks([]); q.spines['left'].set_visible(False); q.set_ylim(0,1); q.set_xlabel('b'); q.set_ylabel('葉' if J else 'leaves',rotation=0,labelpad=18,va='center')
f.savefig(f'figure/guide_example_{sys.argv[1]}.png',dpi=150,bbox_inches='tight')
