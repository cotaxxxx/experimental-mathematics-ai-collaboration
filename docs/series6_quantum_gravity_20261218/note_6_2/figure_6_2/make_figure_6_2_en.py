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
for row, (pf, cf, title) in enumerate([(sys.argv[1], sys.argv[2], 'Main (one loop)'), (sys.argv[3], sys.argv[4], 'Check (perturbative)')]):
    t, cov = grids(L(pf), L(cf))
    ext = [0, 64, 0, 32]
    ax[row, 0].imshow(t, origin='lower', extent=ext, cmap=tc, vmin=0, vmax=4, aspect='auto', interpolation='nearest')
    ax[row, 0].set_title(f'{title}: number and type of fixed points (counted cells)', fontsize=11)
    ax[row, 1].imshow(cov, origin='lower', extent=ext, cmap=cc, vmin=0, vmax=3, aspect='auto', interpolation='nearest')
    ax[row, 1].set_title(f'{title}: which bundle counted (0 conflicts)', fontsize=11)
    for a in ax[row]:
        a.set_xlabel('N_S (scalars)'); a.set_ylabel('N_D (Dirac fermions)')
ax[0, 0].legend(handles=[Patch(fc='#ffffff', ec='#888', label='no fixed point'), Patch(fc='#2c7fb8', label='one, θ both positive (UV attractive)'),
                         Patch(fc='#d95f0e', label='one, θ of opposite signs'), Patch(fc='#7a0177', label='two (++ and +−)'),
                         Patch(fc='#d9d9d9', label='undecided by both')], loc='upper right', fontsize=8, framealpha=0.95)
ax[0, 1].legend(handles=[Patch(fc='#252525', label='counted by both (all agree)'), Patch(fc='#7570b3', label='check bundle only'),
                         Patch(fc='#1b9e77', label='primary bundle only'), Patch(fc='#d9d9d9', label='undecided by both')], loc='upper right', fontsize=8, framealpha=0.95)
for a in ax.flat:
    a.plot([4, 5, 5, 4, 4], [22, 22, 23, 23, 22], color='#e7298a', lw=1.5)
fig.text(0.5, 0.005, 'Pink frame: cells around the Standard Model point (N_S=4, N_D=22.5, N_V=12). N_V = 12 fixed; each cell is 1 wide in N_S and 1/2 in N_D.', ha='center', fontsize=9)
plt.tight_layout(rect=[0, 0.02, 1, 1]); plt.savefig(sys.argv[5], dpi=130)
