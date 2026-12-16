"""Figure 1 of GeoEnclosure Experiment 5-2 (chat). Usage: python3 -I make_figure_5_2.py RESULTS_DIR OUT.png
Reads primary_{main,check}_cells.csv and check_bundle_main_cells.csv. Colours: the six-number tuple
(f_e, f_h, f_i, n_e, n_h, n_i) of fixed points and period-2 orbits; dark grey undecided."""
import csv, sys
from collections import Counter
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
R, OUT = sys.argv[1], sys.argv[2]
COLS = ('f_e', 'f_h', 'f_i', 'n_e', 'n_h', 'n_i')
def load(name):
    return {(int(r['i']), int(r['j'])): (None if r['status'] != 'COUNTED' else tuple(int(r[c]) for c in COLS))
            for r in csv.DictReader(open(f'{R}/{name}', newline=''))}
P, C, M = load('primary_main_cells.csv'), load('primary_check_cells.csv'), load('check_bundle_main_cells.csv')
order = [t for t, _ in Counter([v for v in list(C.values()) + list(P.values()) if v]).most_common()]
palette = ['#9ecae1', '#f4a259', '#74c476', '#e15759', '#8c6bb1', '#edc948', '#76b7b2', '#ff9da7', '#9c755f', '#bab0ac', '#4e79a7', '#59a14f']
cols = ['#3a3a3a'] + palette[:len(order)]
def grid(T):
    g = np.zeros((64, 64))
    for (i, j), t in T.items(): g[j, i] = 0 if t is None else 1 + order.index(t)
    return g
ext = [0, 2, 0, 2]
fig, axs = plt.subplots(1, 3, figsize=(17, 6.4), dpi=150)
th = np.linspace(0, np.pi / 2, 200)
for ax, T, title in ((axs[0], C, '(a) answer check c = 0, primary bundle'), (axs[1], P, '(b) main model c = 3/2, primary bundle')):
    ax.imshow(grid(T), origin='lower', extent=ext, aspect='equal', cmap=ListedColormap(cols), vmin=-0.5, vmax=len(cols) - 0.5, interpolation='nearest')
    ax.plot(2 * np.cos(th), 2 * np.sin(th), color='white', ls='--', lw=0.9)
    ax.set_title(title, fontsize=11); ax.set_xlabel('K'); ax.set_ylabel('L')
cmp = np.zeros((64, 64))
for k in P:
    p, m = P[k], M[k]
    cmp[k[1], k[0]] = 1 if p and m and p == m else 2 if p and not m else 3 if m and not p else 4 if p and m else 0
ccols = ['#3a3a3a', '#d0d0d0', '#2ca25f', '#3182bd', '#ff0000']
axs[2].imshow(cmp, origin='lower', extent=ext, aspect='equal', cmap=ListedColormap(ccols), vmin=-0.5, vmax=4.5, interpolation='nearest')
axs[2].set_title('(c) main model, the two bundles compared', fontsize=11); axs[2].set_xlabel('K'); axs[2].set_ylabel('L')
lab = ['undecided'] + ['(' + ','.join(map(str, t[:3])) + ' | ' + ','.join(map(str, t[3:])) + ')' for t in order]
fig.legend([Patch(color=c) for c in cols], lab, loc='lower left', ncol=6, frameon=False, bbox_to_anchor=(0.01, 0.0), fontsize=8.5,
           title='(f_e, f_h, f_i | n_e, n_h, n_i): fixed points | period-2 orbits', title_fontsize=8.5)
fig.legend([Patch(color=c) for c in ccols[:4]], ['undecided in both', 'same tuple in both', 'primary only', 'check bundle only'],
           loc='lower right', ncol=2, frameon=False, bbox_to_anchor=(0.99, 0.0), fontsize=9)
plt.tight_layout(rect=[0, 0.13, 1, 1])
plt.savefig(OUT)
