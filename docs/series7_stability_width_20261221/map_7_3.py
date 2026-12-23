import csv, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.lines import Line2D
plt.rcParams['font.family']='Noto Sans CJK JP'; plt.rcParams['axes.unicode_minus']=False
rd=lambda f:{(int(x['i']),int(x['j'])):x['status'] for x in csv.DictReader(open(f,encoding='utf-8'))}
p,c=rd('result_7_3/primary/cells_main.csv'),rd('result_7_3/check/cells_main.csv')
pts={'N':([],[]),'P2':([],[]),'P1':([],[]),'X':([],[])}
for (i,j),s in p.items():
    k=s if s!='P' else ('P2' if c[i,j]=='P' else 'P1'); pts[k][0].append((4*i-42)/3); pts[k][1].append(78800+8*j+(6 if i%2 else 2))
fig,ax=plt.subplots(figsize=(8.6,7),dpi=150)
sty={'N':('#aab0ba','#aab0ba'),'P2':('#2a78d6','#2a78d6'),'P1':('#e8a33d','#e8a33d'),'X':('white','#cfd3d9')}
for k,(x,y) in pts.items(): ax.scatter(x,y,s=9 if k!='X' else 5,marker='s',c=sty[k][0],edgecolors=sty[k][1],linewidths=.4)
t=np.linspace(-14.6,14.6,300); ax.plot(t,79857.8497-5.10029*t**2+8.114e-4*t**4,color='#333',lw=1)
ax.scatter([2/3],[79966],s=80,facecolors='none',edgecolors='#c62f2f',linewidths=2,zorder=5)
ax.annotate('論文の一点',(2/3,79966),(8.6,80200),fontsize=11,arrowprops=dict(arrowstyle='-',color='#777',lw=.8),bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.annotate('範囲で最小の正のエネルギー',(22/3,79586),(5.2,79250),fontsize=11,arrowprops=dict(arrowstyle='-',color='#333',lw=.9),bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.scatter([22/3],[79586],s=55,facecolors='none',edgecolors='#222',linewidths=1.6,zorder=5)
n={k:len(v[0]) for k,v in pts.items()}
h=[Line2D([],[],marker='s',ls='',mfc=sty[k][0],mec=sty[k][1],ms=7,label=l) for k,l in (('P2',f'谷があり、エネルギーが正（二つの束が示した）{n["P2"]}'),('P1',f'同じ（正の束だけが示した）{n["P1"]}'),('N',f'谷があり、エネルギーが負（二つの束が示した）{n["N"]:,}'),('X',f'谷が見つからない（証明ではない）{n["X"]:,}'))]+[Line2D([],[],color='#333',lw=1,label='エネルギー 0 の境に当てはめた曲線')]
ax.legend(handles=h,loc='upper center',bbox_to_anchor=(.5,-.09),ncol=2,frameon=False,fontsize=9.5)
ax.set_xlim(-14.8,14.8); ax.set_ylim(78785,80285); ax.set_xlabel('流束 n1'); ax.set_ylabel('流束 g（実効値）')
ax.set_title('7-3：正のエネルギーの谷ができる整数の組（4,048 組）',loc='left',fontsize=12.5)
for s in('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig('result_7_3/map_7_3_ja.png')
