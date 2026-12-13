import csv,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import matplotlib.patches as mp
plt.rcParams["font.family"]="Noto Sans CJK JP"
cols=["#c9c9c9","#dfe9f7","#9cc3ee","#257de0","#f2a600"]; cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,5.5,1),5)
fig,axs=plt.subplots(2,2,figsize=(12,11))
for col,(reg,M,tt) in enumerate([("physical",(0.3,0.0075),"① 物理の範囲"),("global",(1.5,1.5),"② 数学の全域")]):
    for row,(f,lab) in enumerate([(f"v1_{reg}_geo.csv","初戦"),(f"{reg}_geo.csv","再戦（v2）")]):
        G=np.zeros((64,64))
        for r in csv.DictReader(open(f)):
            if r['state']=='C': G[int(r['j']),int(r['i'])]=int(r['k'])
        sc=1000 if reg=="physical" else 1
        ax=axs[row,col]; ax.imshow(G,origin="lower",extent=[-M[0],M[0],-M[1]*sc,M[1]*sc],cmap=cmap,norm=norm,aspect="auto",interpolation="nearest")
        ax.set_title(f"{tt}：正の束 GeoEnclosure 版、{lab}\n決まった区画 {int((G>0).sum()):,} / 4,096",fontsize=11)
        ax.set_xlabel("横の荷重 Px"); ax.set_ylabel("縦の荷重 Py"+("（1/1000 単位）" if sc>1 else ""))
fig.legend(handles=[mp.Patch(color=c,label=l) for c,l in zip(cols,["未決","1 個","2 個","3 個","4 個"])],loc="lower center",ncol=5,frameon=False,fontsize=11)
fig.suptitle("実験数学 2-1：初戦と再戦の荷重の地図（工程の規則だけを直した）",fontsize=13)
fig.tight_layout(rect=[0,0.04,1,0.96]); fig.savefig("v1_v2_map_ja.png",dpi=130)
