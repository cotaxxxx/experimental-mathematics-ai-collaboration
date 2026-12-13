import csv, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
plt.rcParams["font.family"]="Noto Sans CJK JP"
# codes: 0 undecided-depth, 1 k=1, 2 k=2, 3 k=3, 4 support(H), 5 cap(N)
cols=["#c9c9c9","#dfe9f7","#9cc3ee","#257de0","#6b6b6b","#f47230"]
cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,6.5,1),6)
fig,axs=plt.subplots(1,2,figsize=(13,6))
for ax,(reg,M,tt) in zip(axs,[("physical",(0.3,0.0075),"① 物理の範囲（伸び縮み ±20% 以内）"),("global",(1.5,1.5),"② 数学の全域")]):
    G=np.zeros((64,64))
    for r in csv.DictReader(open(f"{reg}_geo.csv")):
        i,j=int(r['i']),int(r['j']); s=r['state']
        G[j,i]={'C':int(r['k']) if r['k'] else 0,'D':0,'H':4,'N':5}[s] if s!='C' else int(r['k'])
    ex=[-M[0],M[0],-M[1]*1000 if reg=="physical" else -M[1],M[1]*1000 if reg=="physical" else M[1]]
    ax.imshow(G,origin="lower",extent=ex,cmap=cmap,norm=norm,aspect="auto",interpolation="nearest")
    ax.set_title(tt,fontsize=12); ax.set_xlabel("横の荷重 Px")
    ax.set_ylabel("縦の荷重 Py"+("（1/1000 単位）" if reg=="physical" else ""))
import matplotlib.patches as mp
labs=["未決（深さ 32）","1 個","2 個","3 個","未決（支点に触れうる）","未決（判定の上限）"]
fig.legend(handles=[mp.Patch(color=c,label=l) for c,l in zip(cols,labs)],loc="lower center",ncol=6,fontsize=10,frameon=False)
fig.suptitle("実験数学 2-1 正の束（GeoEnclosure 版）の荷重の地図：64×64 区画、区画全体で数を確かめた所だけ色",fontsize=12)
fig.tight_layout(rect=[0,0.06,1,0.95]); fig.savefig("result_map_ja.png",dpi=140)
