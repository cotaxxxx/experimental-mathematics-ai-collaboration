"""Figure for GeoEnclosure Experiment 2-1 (ja/en). Input: cells.csv of the GeoEnclosure setting, first round (v1_*) and rematch."""
import csv,sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import matplotlib.patches as mp
LANG=sys.argv[1]
T={"ja":dict(font="Noto Sans CJK JP",model="模型：山形の 2 本の棒（2 自由度）\n高さは 2 倍に誇張して描いた",apex="頂点（縦にも横にも動く）",sup="支点",load="荷重 P",lens="レンズの読み替え：\n支点 ↔ 銀河の中心\n頂点 ↔ 像の位置\n荷重の半分 ↔ 光源の位置",
   r1="① 物理の範囲",r2="② 数学の全域",v1="初戦",v2="再戦",dec="決まった区画",px="横の荷重 Px",py="縦の荷重 Py",pys="縦の荷重 Py（1/1000 単位）",
   leg=["未決","1 個","2 個","3 個","4 個"],title="実験数学 2-1：荷重の区画ごとの釣り合いの数（GeoEnclosure 版、64×64 区画）",note="色付きは、区画内のすべての荷重で数を確かめた所。灰色は未決。再戦では三つの版に共通の認定の規則を改め、② では支点の近くの局所座標も入れた。灰色は「解なし」ではない。"),
 "en":dict(font="DejaVu Sans",model="Model: two bars in a shallow arch (2 DOF)\nheight exaggerated ×2",apex="apex (moves in x and y)",sup="support",load="load P",lens="Lens reading:\nsupport ↔ galaxy centre\napex ↔ image position\nhalf the load ↔ source position",
   r1="(1) physical range",r2="(2) whole plane",v1="first round",v2="rematch",dec="decided cells",px="horizontal load Px",py="vertical load Py",pys="vertical load Py (×1/1000)",
   leg=["undecided","1","2","3","4"],title="Experiment 2-1: number of equilibria per load cell (GeoEnclosure setting, 64×64 cells)",note="Coloured cells: the count holds for every load in the cell. Grey: undecided. The rematch changed the shared certification rules and, in (2), added local coordinates near the supports. Grey does not mean \"no solution\".")}[LANG]
plt.rcParams["font.family"]=T["font"]
cols=["#c9c9c9","#dfe9f7","#9cc3ee","#257de0","#f2a600"]; cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,5.5,1),5)
fig=plt.figure(figsize=(15,9.6)); gs=fig.add_gridspec(2,3,width_ratios=[1.05,1,1])
ax=fig.add_subplot(gs[:,0]); h=0.4
ax.plot([-1,0,1],[0,h,0],color="#333",lw=3); ax.plot([-1,1],[0,0],"o",color="#333",ms=10); ax.plot(0,h,"o",color="#257de0",ms=12)
ax.annotate("",xy=(0.28,h-0.32),xytext=(0,h),arrowprops=dict(arrowstyle="-|>",color="#f47230",lw=2.5))
ax.text(0.32,h-0.36,T["load"],color="#c4501a",fontsize=11); ax.text(-0.55,h+0.12,T["apex"],color="#1d64b8",fontsize=10.5)
ax.text(-1,-0.14,T["sup"]+" (−1, 0)",ha="center",fontsize=10.5); ax.text(1,-0.14,T["sup"]+" (1, 0)",ha="center",fontsize=10.5); ax.text(0.06,h+0.02,"p = (x, y)",fontsize=10,color="#1d64b8")
ax.text(-1.15,-0.75,T["lens"],fontsize=10.5,va="top",bbox=dict(boxstyle="round",fc="#f6f6f6",ec="#bbb"))
ax.set_xlim(-1.25,1.35); ax.set_ylim(-1.55,0.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(T["model"],fontsize=12)
for col,(reg,M,name) in enumerate([("physical",(0.3,0.0075),T["r1"]),("global",(1.5,1.5),T["r2"])]):
    for row,(f,lab) in enumerate([(f"v1_{reg}_geo.csv",T["v1"]),(f"{reg}_geo.csv",T["v2"])]):
        G=np.zeros((64,64))
        for r in csv.DictReader(open(f)):
            if r['state']=='C': G[int(r['j']),int(r['i'])]=int(r['k'])
        sc=1000 if reg=="physical" else 1
        a=fig.add_subplot(gs[row,col+1]); a.imshow(G,origin="lower",extent=[-M[0],M[0],-M[1]*sc,M[1]*sc],cmap=cmap,norm=norm,aspect=("auto" if reg=="physical" else "equal"),interpolation="nearest")
        a.set_title(f"{name}, {lab}: {T['dec']} {int((G>0).sum()):,} / 4,096" if LANG=="en" else f"{name}・{lab}：{T['dec']} {int((G>0).sum()):,} / 4,096",fontsize=11)
        a.set_xlabel(T["px"]); a.set_ylabel(T["pys"] if sc>1 else T["py"])
fig.legend(handles=[mp.Patch(color=c,label=l) for c,l in zip(cols,T["leg"])],loc="lower center",ncol=5,frameon=False,fontsize=11,bbox_to_anchor=(0.62,0.025))
fig.suptitle(T["title"],fontsize=13); fig.text(0.62,0.005,T["note"],ha="center",fontsize=9.5,color="#555")
fig.tight_layout(rect=[0,0.06,1,0.96]); fig.savefig(f"figure_2_1_{LANG}.png",dpi=150); fig.savefig(f"figure_2_1_{LANG}.svg")
