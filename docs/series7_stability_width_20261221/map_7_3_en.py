import csv, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.lines import Line2D
plt.rcParams['axes.unicode_minus']=False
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
ax.scatter([22/3],[79586],s=55,facecolors='none',edgecolors='#222',linewidths=1.6,zorder=5)
n={k:len(v[0]) for k,v in pts.items()}
h=[Line2D([],[],marker='s',ls='',mfc=sty[k][0],mec=sty[k][1],ms=7,label=l) for k,l in (('P2',f'Valley, V > 0 (both bundles): {n["P2"]}'),('P1',f'Valley, V > 0 (primary only; checker undecided): {n["P1"]}'),('N',f'Valley, V < 0 (both bundles): {n["N"]:,}'),('X',f'No valley found (not a proof): {n["X"]:,}'))]+[Line2D([],[],color='#333',lw=1,label='Curve fitted to V = 0'),Line2D([],[],marker='o',ls='',mfc='none',mec='#c62f2f',mew=2,ms=9,label='Red circle: reference flux of [1]'),Line2D([],[],marker='o',ls='',mfc='none',mec='#222',mew=1.6,ms=7,label='Black circle: smallest positive V (primary)')]
ax.legend(handles=h,loc='upper center',bbox_to_anchor=(.5,-.09),ncol=2,frameon=False,fontsize=9.5)
ax.set_xlim(-14.8,14.8); ax.set_ylim(78785,80285); ax.set_xlabel('Flux $n_1$'); ax.set_ylabel('Flux $g_{eff}$')
ax.set_title('7-3: the 4,048 pairs examined, and where the positive-energy valleys are',loc='left',fontsize=12.5)
for s in('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig('result_7_3/map_7_3_en.png')
