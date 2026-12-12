import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
plt.rcParams["font.family"]="Noto Sans CJK JP"
fig=plt.figure(figsize=(14,5.4))
ax=fig.add_axes([0.0,0.12,0.30,0.78]); h=0.4
ax.plot([-1,0,1],[0,h,0],color="#333",lw=3); ax.plot([-1,1],[0,0],"o",color="#333",ms=9)
ax.plot(0,h,"o",color="#257de0",ms=11)
ax.annotate("",xy=(0.22,h-0.22),xytext=(0,h),arrowprops=dict(arrowstyle="-|>",color="#f47230",lw=2.5))
ax.text(-0.75,-0.42,"荷重 P = (Px, Py)：向きも大きさも変える",fontsize=10,color="#f47230")
ax.text(-1.3,h+0.15,"頂点は縦にも横にも動く（2 自由度）",fontsize=10,color="#257de0")
ax.text(-1,-0.2,"支点",ha="center",fontsize=10); ax.text(1,-0.2,"支点",ha="center",fontsize=10)
ax.plot([0,0],[0,h],ls=":",color="#999"); ax.text(-0.33,0.15,"高さ h",fontsize=10,color="#666")
ax.text(-1.3,-0.68,"支点の間は 2。棒はばね（伸び縮みに比例した力、\n自然長は図の山形のときの長さ）",fontsize=9,color="#555")
ax.set_xlim(-1.4,1.6); ax.set_ylim(-0.85,0.85); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("模型：2 本の棒の山形（フォン・ミーゼスのトラス）",fontsize=11)
cols=["#ffffff","#dfe9f7","#9cc3ee","#257de0","#f2a600","#f47230","#b0302a"]
cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,7.5,1),7)
ax=fig.add_axes([0.35,0.12,0.25,0.78]); c=np.load("phys_h0.2.npy"); P=np.load("phys_h0.2_P.npy")*1000; PX=np.load("phys_h0.2_PX.npy")
ax.pcolormesh(PX,P,c,cmap=cmap,norm=norm,shading="nearest"); ax.set_box_aspect(1)
ax.set_xlabel("横の荷重 Px"); ax.set_ylabel("縦の荷重 Py（1/1000 単位）")
ax.set_title("① 物理の範囲（棒の伸び縮み ±20% 以内）\nペコンの起きる小さな荷重：1 か 3",fontsize=10.5)
ax=fig.add_axes([0.64,0.12,0.25,0.78]); c=np.load("cnt_fig_h0.2.npy"); P=np.linspace(-1.5,1.5,61)
im=ax.pcolormesh(P,P,c,cmap=cmap,norm=norm,shading="nearest"); ax.set_aspect("equal")
ax.set_xlabel("横の荷重 Px"); ax.set_ylabel("縦の荷重 Py")
ax.set_title("② 数学の全域（棒が潰れる形も数える）\n大きな荷重まで：1〜6",fontsize=10.5)
cax=fig.add_axes([0.92,0.2,0.012,0.6]); cb=fig.colorbar(im,cax=cax,ticks=range(7)); cb.set_label("釣り合いの数")
fig.text(0.62,0.0,"高さ h = 0.2。監査の下見（浮動小数のニュートン法、荷重 61×61 点）。証明でも区間の検証でもない。①は縦の荷重の縮尺だけ 1/1000（ペコンの荷重は約 0.003）。",ha="center",fontsize=9,color="#555")
fig.savefig("truss_preview_ja.png",dpi=150,bbox_inches="tight")
