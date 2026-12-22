import csv,os,matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib import font_manager as fm
f=[x.name for x in fm.fontManager.ttflist if any(s in x.name for s in("Noto Sans CJK JP","IPAGothic","IPAexGothic","Noto Sans JP"))]
if f: plt.rcParams["font.family"]=f[0]
B=os.path.dirname(os.path.abspath(__file__)); col=["#ffffff","#d5dbe3","#e0e8d8","#e07b39","#2f6db5"]
fig,ax=plt.subplots(1,2,figsize=(11,5.2),sharey=True)
G={s:np.zeros((64,64),int) for s in"+-"}
for b in("primary","check"):
    for r in csv.DictReader(open(f"{B}/{b}/cells_main.csv")):
        if r["status"]!="MEASURED": continue
        for s,k in(("+","e_plus"),("-","e_minus")):
            e=r[k]; v=1 if e=="I-inf" and r["h"]=="2" else 2 if "|" not in e else 3 if e.split("|")[0].endswith("O") else 4
            G[s][int(r["j"]),int(r["i"])]=v
for x,s,t in((ax[0],"+","順行（回転と同じ向き）"),(ax[1],"-","逆行（回転と逆の向き）")):
    x.imshow(G[s],origin="lower",extent=(0,1.6,0,1.25),aspect="auto",cmap=ListedColormap(col),vmin=0,vmax=4,interpolation="nearest"); x.set_title(t); x.set_xlabel("w（補正の強さ）")
ax[0].set_ylabel("a（回転）")
fig.legend(handles=[Patch(fc=c,ec="#888",label=l) for c,l in zip(col[1:]+col[:1],["帯 1 本（地平線あり）","帯 1 本（地平線なし）","帯 2 本、内側の帯の外端は不安定になる所（O）","帯 2 本、内側の帯の外端は光の輪（P）","未決"])],loc="lower center",ncol=3,frameon=False)
fig.subplots_adjust(bottom=.24,wspace=.06,left=.07,right=.98,top=.93); fig.savefig(f"{B}/map_7_2_main.png",dpi=130); print(f[:1])
