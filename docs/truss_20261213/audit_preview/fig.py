import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
plt.rcParams["font.family"]="Noto Sans CJK JP"
A=np.array([[-1.0,0.0],[1.0,0.0]])
def count_map(h,R,n,ns=41):
    L0=np.sqrt(1+h*h)
    def F(p):
        out=np.zeros_like(p); J=np.zeros(p.shape+(2,))
        for a in A:
            d=p-a; L=np.linalg.norm(d,axis=-1)[...,None]; L=np.maximum(L,1e-12); u=d/L
            out+=(L-L0)*u; uu=u[...,:,None]*u[...,None,:]
            J+=uu+(1-L0/L)[...,None]*(np.eye(2)-uu)
        return out,J
    g=np.linspace(-3,3,ns); S=np.stack(np.meshgrid(g,g),-1).reshape(-1,2)
    P1=np.linspace(-R,R,n); cnt=np.zeros((n,n),int)
    for i,py in enumerate(P1):
      for j,px in enumerate(P1):
        P=np.array([px,py]); p=S.copy()
        for _ in range(60):
            f,J=F(p); r=f-P
            det=J[:,0,0]*J[:,1,1]-J[:,0,1]*J[:,1,0]; det=np.where(abs(det)<1e-14,1e-14,det)
            dp=np.stack([(J[:,1,1]*r[:,0]-J[:,0,1]*r[:,1])/det,(-J[:,1,0]*r[:,0]+J[:,0,0]*r[:,1])/det],-1)
            p=p-np.clip(dp,-0.5,0.5)
        f,_=F(p); ok=(np.linalg.norm(f-P,axis=-1)<1e-10)&(np.min(np.linalg.norm(p[:,None,:]-A[None],axis=-1),axis=1)>1e-4)
        cnt[i,j]=len(np.unique(np.round(p[ok],6),axis=0))
    return P1,cnt
fig,axs=plt.subplots(1,3,figsize=(13,4.4),gridspec_kw=dict(width_ratios=[1,1.05,1.05]))
ax=axs[0]; h=0.5
ax.plot([-1,0,1],[0,h,0],color="#333",lw=3); ax.plot([-1,1],[0,0],"o",color="#333",ms=9)
ax.plot(0,h,"o",color="#257de0",ms=10)
ax.annotate("",xy=(0.35,h-0.45),xytext=(0,h),arrowprops=dict(arrowstyle="-|>",color="#f47230",lw=2.5))
ax.text(0.38,h-0.5,"荷重 P=(Px, Py)\n（向きも大きさも自由）",color="#333",fontsize=9)
ax.text(0.05,h+0.08,"頂点（縦と横に動ける＝2 自由度）",fontsize=9)
ax.text(-1,-0.18,"支点",ha="center",fontsize=9); ax.text(1,-0.18,"支点",ha="center",fontsize=9)
ax.text(0.02,0.12,"高さ h",fontsize=9,color="#666"); ax.plot([0,0],[0,h],ls=":",color="#999")
ax.set_xlim(-1.4,1.6); ax.set_ylim(-0.5,0.9); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("模型：2 本の棒（ばね）の山形",fontsize=11)
cols=["#ffffff","#dfe9f7","#9cc3ee","#257de0","#f2a600","#f47230","#b0302a"]
cmap=ListedColormap(cols); norm=BoundaryNorm(np.arange(-0.5,7.5,1),7)
for ax,h in zip(axs[1:],[0.2,0.5]):
    P1,c=count_map(h,1.5,61); np.save(f"cnt_fig_h{h}.npy",c)
    im=ax.pcolormesh(P1,P1,c,cmap=cmap,norm=norm,shading="nearest")
    ax.set_aspect("equal"); ax.set_xlabel("横の荷重 Px"); ax.set_ylabel("縦の荷重 Py")
    ax.set_title(f"高さ h = {h}：釣り合いの数",fontsize=11)
    print(h,dict(zip(*np.unique(c,return_counts=True))))
cb=fig.colorbar(im,ax=axs[1:],ticks=range(7),shrink=0.85); cb.set_label("釣り合いの数")
fig.text(0.5,0.005,"下見（浮動小数のニュートン法、61×61 点）。証明でも区間の検証でもない。棒の長さが 0 になる点（支点）は除いた。",ha="center",fontsize=9,color="#555")
fig.savefig("truss_preview_ja.png",dpi=150,bbox_inches="tight")
