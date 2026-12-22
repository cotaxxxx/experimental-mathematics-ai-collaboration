import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.font_manager as fm
p=[f.fname for f in fm.fontManager.ttflist if 'Noto Sans CJK JP' in f.name]
plt.rcParams['font.family']='Noto Sans CJK JP'
W=[(2/3,79856,80204,6),(2,79838,80186,2),(10/3,79802,80150,6),(14/3,79748,80096,2),(6,79676,80025,6),(22/3,79586,79936,2),(26/3,79480,79830,6),(10,79356,79707,2),(34/3,79217,79569,6),(38/3,79061,79414,2),(14,78890,79243,6)]
fig,ax=plt.subplots(figsize=(8.2,6.2),dpi=150)
H=[]
for n,lo,hi,c in W:
    H+= [(n,lo,hi,c),(-n,lo,hi,8-c)]
for n,lo,hi,c in H:
    g=[k for k in range(78700,80420) if k%8==c]
    for s,col,m in ((lambda k:k<lo,'#c9ced6','s'),(lambda k:lo<=k<=hi,'#2a78d6','s'),(lambda k:k>hi,'none','s')):
        q=[k for k in g if s(k)]
        ax.scatter([n]*len(q),q,s=5,marker=m,c=col if col!='none' else 'white',edgecolors='#b9bec6' if col=='none' else col,linewidths=.4)
ax.scatter([2/3],[79966],s=70,facecolors='none',edgecolors='#d03b3b',linewidths=1.8,zorder=5)
ax.annotate('論文が調べた一点',(2/3,79966),(7.0,80230),color='#333',fontsize=10,bbox=dict(facecolor='white',edgecolor='none',pad=2),arrowprops=dict(arrowstyle='-',color='#888',lw=.8))
B=dict(facecolor='white',edgecolor='none',pad=2)
ax.text(0,80345,'白：谷が見つからない',fontsize=10,color='#333',ha='center',bbox=B); ax.text(-13.6,80230,'青：谷があり、エネルギーが正',fontsize=10,color='#1f5fae',bbox=B); ax.text(0,79330,'灰：谷のエネルギーが負（見込み）',fontsize=10,color='#555',ha='center',bbox=B)
ax.set_xlabel('整数で決まる流束 n1'); ax.set_ylabel('流束 g（実効値）'); ax.set_ylim(78690,80430)
ax.set_title('7-3 の下見：正のエネルギーの谷ができる整数の組（証明ではない）',fontsize=11.5,loc='left')
for s in('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig('GE_7-3_preview_map.png')
