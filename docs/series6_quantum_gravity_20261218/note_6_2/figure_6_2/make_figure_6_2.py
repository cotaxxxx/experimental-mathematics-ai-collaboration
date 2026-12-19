import csv, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
L = lambda p: {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(p))}
def tup(r): return None if r['status'] != 'COUNTED' else (int(r['n']), int(r['r_pp']), int(r['r_pm']))
def grids(P, C):
    t = np.full((64, 64), 0); cov = np.full((64, 64), 0)
    for (i, j) in P:
        p, c = tup(P[(i, j)]), tup(C[(i, j)])
        ref = c if c else p
        # tuple class: 0 undecided by both, 1 none, 2 one r_pp, 3 one r_pm, 4 two (r_pp+r_pm)
        cls = 0 if ref is None else {(0,0,0):1, (1,1,0):2, (1,0,1):3, (2,1,1):4}[ref]
        t[j, i] = cls
        cov[j, i] = 3 if (p and c) else (1 if p else (2 if c else 0))
    return t, cov
tc = ListedColormap(['#d9d9d9', '#ffffff', '#2c7fb8', '#d95f0e', '#7a0177'])
cc = ListedColormap(['#d9d9d9', '#1b9e77', '#7570b3', '#252525'])
fig, ax = plt.subplots(2, 2, figsize=(11, 10))
for row, (pf, cf, title) in enumerate([(sys.argv[1], sys.argv[2], '本題（1 ループ）'), (sys.argv[3], sys.argv[4], '答え合わせ（摂動近似）')]):
    t, cov = grids(L(pf), L(cf))
    ext = [0, 64, 0, 32]
    ax[row, 0].imshow(t, origin='lower', extent=ext, cmap=tc, vmin=0, vmax=4, aspect='auto', interpolation='nearest')
    ax[row, 0].set_title(f'{title}：固定点の数と型（数えた束の値）', fontsize=11)
    ax[row, 1].imshow(cov, origin='lower', extent=ext, cmap=cc, vmin=0, vmax=3, aspect='auto', interpolation='nearest')
    ax[row, 1].set_title(f'{title}：どちらが数えたか（食い違い 0）', fontsize=11)
    for a in ax[row]:
        a.set_xlabel('N_S（スカラーの数）'); a.set_ylabel('N_D（ディラックの数）')
ax[0, 0].legend(handles=[Patch(fc='#ffffff', ec='#888', label='固定点なし'), Patch(fc='#2c7fb8', label='1 個（θ 両方正、UV で引き込む）'),
                         Patch(fc='#d95f0e', label='1 個（θ 正負）'), Patch(fc='#7a0177', label='2 個（正正＋正負）'),
                         Patch(fc='#d9d9d9', label='両方とも未決')], loc='upper right', fontsize=8, framealpha=0.95)
ax[0, 1].legend(handles=[Patch(fc='#252525', label='両方が数えた（すべて一致）'), Patch(fc='#7570b3', label='検算の束だけ'),
                         Patch(fc='#1b9e77', label='正の束だけ'), Patch(fc='#d9d9d9', label='両方とも未決')], loc='upper right', fontsize=8, framealpha=0.95)
for a in ax.flat:
    a.plot([4, 5, 5, 4, 4], [22, 22, 23, 23, 22], color='#e7298a', lw=1.5)
fig.text(0.5, 0.005, '桃色の枠：標準模型（N_S=4, N_D=22.5, N_V=12）の付近。N_V=12 に固定。各区画は N_S 幅 1 × N_D 幅 1/2。', ha='center', fontsize=9)
plt.tight_layout(rect=[0, 0.02, 1, 1]); plt.savefig(sys.argv[5], dpi=130)
