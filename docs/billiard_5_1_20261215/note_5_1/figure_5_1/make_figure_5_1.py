"""Figure 1 of GeoEnclosure Experiment 5-1 (chat). Usage: python3 -I make_figure_5_1.py RESULTS_DIR OUT.png
Reads primary_{main,check}_cells.csv and check_bundle_main_cells.csv."""
import csv, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
R, OUT = sys.argv[1], sys.argv[2]
def load(name):
    return {(int(r['i']), int(r['j'])): (None if r['status'] != 'COUNTED' else (int(r['n_e']), int(r['n_h']), int(r['n_i'])))
            for r in csv.DictReader(open(f'{R}/{name}', newline=''))}
cls = [None, (1, 1, 0), (2, 2, 0), (1, 2, 1), (0, 2, 2), (3, 3, 0)]
cols = ['#3a3a3a', '#9ecae1', '#f4a259', '#74c476', '#e15759', '#8c6bb1']
def grid(T):
    g = np.zeros((64, 64))
    for (i, j), t in T.items(): g[j, i] = cls.index(t)
    return g
P, C, M = load('primary_main_cells.csv'), load('primary_check_cells.csv'), load('check_bundle_main_cells.csv')
ext = [0, 0.1, -0.025, 0.025]
fig, axs = plt.subplots(1, 3, figsize=(16, 5.6), dpi=150)
a = np.linspace(0, 0.1, 200)
for ax, T, title in ((axs[0], C, '(a) answer check c = 0, primary bundle'), (axs[1], P, '(b) main model c = 1/50, primary bundle')):
    ax.imshow(grid(T), origin='lower', extent=ext, aspect='auto', cmap=ListedColormap(cols), vmin=-0.5, vmax=5.5, interpolation='nearest')
    ax.plot(a, a / 4, color='white', ls='--', lw=0.9); ax.plot(a, -a / 4, color='white', ls='--', lw=0.9)
    ax.set_title(title, fontsize=11); ax.set_xlabel('a'); ax.set_ylabel('b')
axs[0].plot(a, (9 * a - 1) / 33, color='white', ls=':', lw=1.2)
axs[0].set_ylim(-0.025, 0.025)
cmp = np.zeros((64, 64))
for k in P:
    p, m = P[k], M[k]
    cmp[k[1], k[0]] = 1 if p and m and p == m else 2 if p and not m else 3 if m and not p else 4 if p and m else 0
ccols = ['#3a3a3a', '#d0d0d0', '#2ca25f', '#3182bd', '#ff0000']
axs[2].imshow(cmp, origin='lower', extent=ext, aspect='auto', cmap=ListedColormap(ccols), vmin=-0.5, vmax=4.5, interpolation='nearest')
axs[2].set_title('(c) main model, the two bundles compared', fontsize=11); axs[2].set_xlabel('a'); axs[2].set_ylabel('b')
h1 = [Patch(color=c) for c in cols]
fig.legend(h1, ['undecided', '(n_e, n_h, n_i) = (1, 1, 0)', '(2, 2, 0)', '(1, 2, 1)', '(0, 2, 2)', '(3, 3, 0)'], loc='lower left', ncol=6, frameon=False, bbox_to_anchor=(0.02, 0.0), fontsize=9)
h2 = [Patch(color=c) for c in ccols[:4]]
fig.legend(h2, ['undecided in both', 'same triple in both', 'primary only', 'check bundle only'], loc='lower right', ncol=2, frameon=False, bbox_to_anchor=(0.99, 0.0), fontsize=9)
plt.tight_layout(rect=[0, 0.08, 1, 1])
plt.savefig(OUT)
