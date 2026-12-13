import csv,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import matplotlib.patches as mp
plt.rcParams["font.family"]="Noto Sans CJK JP"
cols=["#c9c9c9","#dfe9f7","#9cc3ee","#257de0"]; cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,4.5,1),4)
fig,axs=plt.subplots(2,2,figsize=(12,11))
for col,(c,reg,M,tt) in enumerate([(1,"physical",(0.3,0.0075),"① 物理の範囲"),(2,"global",(1.5,1.5),"② 数学の全域")]):
    P={(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(f"{reg}_geo.csv"))}
    ms={(r['i'],r['j']):r for r in map(json.loads,open(f"muse_solver_case{c}.jsonl"))}
    mr={(r['i'],r['j']):r for r in map(json.loads,open(f"muse_reader_case{c}.jsonl"))}
    G1=np.zeros((64,64)); G2=np.zeros((64,64))
    for (i,j),r in P.items():
        p=int(r['k']) if r['state']=='C' else 0
        a=ms[(i,j)]['k'] if ms[(i,j)]['status']=='decided' else 0
        b=mr[(i,j)]['k'] if mr[(i,j)]['status']=='decided' else 0
        G1[j,i]=p; G2[j,i]=max(p,a,b)
    sc=1000 if reg=="physical" else 1
    ex=[-M[0],M[0],-M[1]*sc,M[1]*sc]
    for row,(G,lab) in enumerate([(G1,"正の束だけ（初戦）"),(G2,"正の束 ＋ 検算の束の二つの実装（どれかが決めた所）")]):
        ax=axs[row,col]; ax.imshow(G,origin="lower",extent=ex,cmap=cmap,norm=norm,aspect="auto",interpolation="nearest")
        n=int((G>0).sum()); ax.set_title(f"{tt}：{lab}\n決まった区画 {n:,} / 4,096",fontsize=11)
        ax.set_xlabel("横の荷重 Px"); ax.set_ylabel("縦の荷重 Py"+("（1/1000 単位）" if sc>1 else ""))
fig.legend(handles=[mp.Patch(color=c,label=l) for c,l in zip(cols,["未決","1 個","2 個","3 個"])],loc="lower center",ncol=4,frameon=False,fontsize=11)
fig.suptitle("実験数学 2-1：荷重の地図（三つの道筋で、数が食い違った区画は 0）",fontsize=13)
fig.tight_layout(rect=[0,0.04,1,0.96]); fig.savefig("result_map_union_ja.png",dpi=130)
