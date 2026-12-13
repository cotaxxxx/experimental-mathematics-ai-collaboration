"""Figure 1 of the Experiment 3-1 note (chat). Reads the two bundles' cells.csv in ../../results.
usage: python3 -I make_figure_3_1.py  (run in this folder)"""
import csv, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
R='../../results/'
def load(f):
    return {(int(r['i']),int(r['j'])):(int(r['count']) if r['status']=='COUNTED' else 0) for r in csv.DictReader(open(R+f))}
C={1:'#E8E6DF',3:'#4A7FB5',5:'#C8553D',0:'#9A9A9A'}
cm=ListedColormap([C[0],C[1],C[1],C[3],C[3],C[5]])
fig,axs=plt.subplots(1,3,figsize=(16,5.4),dpi=160)
for ax,(f,t) in zip(axs[:2],[('primary_bundle_single_cells.csv','(a) Single reaction A→B (answer check)'),('primary_bundle_series_cells.csv','(b) Consecutive reactions A→B→C')]):
    d=load(f); G=np.zeros((64,64))
    for (i,j),v in d.items(): G[j,i]=v
    ax.imshow(G,origin='lower',extent=[-12,-2,0,2.5],aspect='auto',cmap=cm,vmin=0,vmax=5,interpolation='nearest')
    ax.set_title(t,fontsize=12); ax.set_xlabel('t = ln Da'); ax.set_ylabel('β (cooling)')
p=load('primary_bundle_series_cells.csv'); c=load('check_bundle_series_cells.csv'); G=np.zeros((64,64))
for k in p:
    a,b=p[k],c[k]
    G[k[1],k[0]]= 0 if (a and b and a==b) else (1 if (a and not b) else (2 if (a and b) else 3))
cm2=ListedColormap(['#E8E6DF','#2E8B57','#000000','#9A9A9A'])
axs[2].imshow(G,origin='lower',extent=[-12,-2,0,2.5],aspect='auto',cmap=cm2,vmin=0,vmax=3,interpolation='nearest')
axs[2].set_title('(c) Two bundles, consecutive reactions',fontsize=12); axs[2].set_xlabel('t = ln Da'); axs[2].set_ylabel('β (cooling)')
fig.legend(handles=[Patch(color=C[1],label='1 steady state'),Patch(color=C[3],label='3'),Patch(color=C[5],label='5'),Patch(color=C[0],label='undecided'),
    Patch(facecolor='#E8E6DF',edgecolor='#999',label='(c) both counted, same number'),Patch(color='#2E8B57',label='(c) counted by the primary bundle only'),Patch(color='#9A9A9A',label='(c) undecided in both')],
    loc='lower center',ncol=4,frameon=False,fontsize=10.5)
fig.tight_layout(rect=[0,0.11,1,1]); fig.savefig('figure_3_1_en.png')
