"""Figure 1 of note 7-2: types of stable bands, union of the two bundles; two exact curves. usage: make_figure_7_2.py RESULT_DIR OUT LANG"""
import csv,sys,os,math,matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from matplotlib import font_manager as fm
R,OUT,LANG=sys.argv[1:4]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from curves_7_2 import region,aH,light
names={x.name for x in fm.fontManager.ttflist}
plt.rcParams["font.family"]=next((n for n in("Noto Sans CJK JP","IPAGothic") if n in names),"DejaVu Sans") if LANG=="ja" else "DejaVu Sans"
T={"ja":dict(m="本題 γ = 9/2",c="答え合わせ γ = 0",p="順行（回転と同じ向き）",r="逆行（回転と逆の向き）",x="w（量子補正の強さ）",y="a（回転）",
 L=["帯 1 本、地平線あり","帯 1 本、地平線なし","帯 2 本、内側の帯の外端が O（安定でなくなる点）","帯 2 本、内側の帯の外端が P（光の輪）","どちらの束も測らなかった"],e="$w = w_e$（右側にだけ静止の輪がある）",f="二つの光の輪が重なる曲線（地平線の外の部分）",h="地平線が消える曲線",z="順行の帯が二本の領域（点の計算、開封の後に追加）"),
 "en":dict(m="main model γ = 9/2",c="answer check γ = 0",p="prograde",r="retrograde",x="w (strength of the correction)",y="a (rotation)",
 L=["one band, with a horizon","one band, no horizon","two bands, inner band ends at O (stability lost)","two bands, inner band ends at P (light ring)","measured by neither bundle"],e="$w = w_e$ (static ring only to the right)",f="two light rings merge (outside the horizon)",h="horizon disappears",z="two prograde bands (point calculation, added after unsealing)")}[LANG]
col=["#ffffff","#c9d3df","#e6ebdc","#e07b39","#2f6db5"]
fig,ax=plt.subplots(2,2,figsize=(11,9),sharex=True,sharey=True)
for row,(m,g) in enumerate((("main",4.5),("check",0.))):
    G=np.zeros((2,64,64),int)
    for b in("primary","check"):
        for q in csv.DictReader(open(f"{R}/{b}/cells_{m}.csv")):
            if q["status"]!="MEASURED": continue
            for s,k in enumerate(("e_plus","e_minus")):
                e=q[k]; v=(1 if q["h"]=="2" else 2) if "|" not in e else 3 if e.split("|")[0].endswith("O") else 4
                j,i=int(q["j"]),int(q["i"]); assert G[s,j,i] in(0,v); G[s,j,i]=v
    re_=(2-3*g+math.sqrt(9*g*g+20*g+4))/4; we=re_**3/(re_+2*g); W=np.unique(np.r_[np.geomspace(2e-4,.05,140),np.linspace(.05,1.6,320)]); Z=region(g,W); LF=[(w,)+light(w,g) for w in np.linspace(.004,1.6,900) if light(w,g)]; Hc=[(w,aH(w,g)) for w in np.r_[np.geomspace(1e-4,.02,60),np.linspace(.02,1.6,1500)] if aH(w,g) is not None]
    for s in(0,1):
        x=ax[row,s]; x.imshow(G[s],origin="lower",extent=(0,1.6,0,1.25),aspect="auto",cmap=ListedColormap(col),vmin=0,vmax=4,interpolation="nearest")
        x.axvline(we,color="#222",lw=1.1,ls="--"); p=np.array([(w,abs(a)) for w,a,o in LF if o and (a>0)==(s==0)]); x.plot(p[:,0],p[:,1],color="#222",lw=1.3); q=np.array(Hc); x.plot(q[:,0],q[:,1],color="#222",lw=1.1,ls=":")
        if s==0:
            e=np.r_[W[0],(W[1:]+W[:-1])/2,W[-1]]
            for k,Lk in enumerate(Z):
                for lo,hi in Lk: x.fill_between([e[k],e[k+1]],lo,hi,color="#c39bd3",lw=.5,zorder=2)
            x.imshow(np.ma.masked_less(G[s],3),origin="lower",extent=(0,1.6,0,1.25),aspect="auto",cmap=ListedColormap(col),vmin=0,vmax=4,interpolation="nearest",zorder=3)
            for l_ in x.lines: l_.set_zorder(5)
        x.set_xlim(0,1.6); x.set_ylim(0,1.25)
        x.set_title(f"({'abcd'[2*row+s]}) {T['m' if row==0 else 'c']} — {T['p' if s==0 else 'r']}",fontsize=11)
        if row: x.set_xlabel(T["x"])
        if s==0: x.set_ylabel(T["y"])
fig.legend(handles=[Patch(fc=c,ec="#777",label=l) for c,l in zip(col[1:]+col[:1],T["L"])]+[Line2D([],[],color="#222",ls="--",label=T["e"]),Line2D([],[],color="#222",label=T["f"]),Line2D([],[],color="#222",ls=":",label=T["h"]),Patch(fc="#c39bd3",ec="#777",label=T["z"])],loc="lower center",ncol=2,frameon=False,fontsize=10)
fig.subplots_adjust(left=.07,right=.98,top=.96,bottom=.215,wspace=.06,hspace=.14); fig.savefig(OUT,dpi=170)
