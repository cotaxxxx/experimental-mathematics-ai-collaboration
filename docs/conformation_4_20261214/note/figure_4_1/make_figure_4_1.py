"""Figure 1 of Experiment 4-1 (audit, Claude). Reads ../../results/*.csv. usage: python3 -I make_figure_4_1.py"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, '..', '..', 'results')
def load(name):
    return {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(os.path.join(R, name), newline=''))}
MIN = [1, 4, 5, 7, 9]
COL = ['#e6e6e6', '#8fbcdb', '#f0a030', '#c0392b', '#1f5f8b']
UND = '#8c8c8c'
EXT = [-8, 8, -4, 4]
def minima_grid(d):
    a = np.zeros((64, 64), dtype=int)
    for (i, j), r in d.items():
        a[j, i] = MIN.index(int(r['minima'])) + 1 if r['status'] == 'COUNTED' else 0
    return a
p0 = load('primary_bundle_independent_cells.csv')
p1 = load('primary_bundle_coupled_cells.csv')
c1 = load('check_bundle_kappa_half_cells.csv')
fig, ax = plt.subplots(1, 3, figsize=(15, 4.8))
cmap = ListedColormap([UND] + COL)
for k, (d, title) in enumerate([(p0, '(a) κ = 0 (answer check), primary bundle'),
                                 (p1, '(b) κ = 1/2, primary bundle')]):
    ax[k].imshow(minima_grid(d), origin='lower', extent=EXT, cmap=cmap, vmin=0, vmax=5,
                 aspect='auto', interpolation='nearest')
    ax[k].set_title(title, fontsize=11)
cmp_grid = np.zeros((64, 64), dtype=int)
for key in p1:
    a = p1[key]['status'] == 'COUNTED'
    b = c1[key]['status'] == 'COUNTED'
    if a and b:
        assert (p1[key]['minima'], p1[key]['saddles'], p1[key]['maxima']) == \
               (c1[key]['minima'], c1[key]['saddles'], c1[key]['maxima'])
    cmp_grid[key[1], key[0]] = 0 if (a and b) else (1 if a else (2 if b else 3))
ax[2].imshow(cmp_grid, origin='lower', extent=EXT,
             cmap=ListedColormap(['#e6e6e6', '#2e9e5b', '#8e44ad', UND]), vmin=0, vmax=3,
             aspect='auto', interpolation='nearest')
ax[2].set_title('(c) κ = 1/2, both bundles', fontsize=11)
for a in ax:
    a.set_xlabel('u = V₁/V₃')
    a.set_ylabel('v = V₂/V₃')
ax[1].legend(handles=[Patch(color=COL[n], label=f'{MIN[n]} minim{"um" if MIN[n] == 1 else "a"}') for n in range(5)]
             + [Patch(color=UND, label='undecided')], loc='upper left', fontsize=8, framealpha=0.9)
ax[2].legend(handles=[Patch(color='#e6e6e6', label='counted by both, same counts'),
                      Patch(color='#2e9e5b', label='counted by the primary bundle only'),
                      Patch(color=UND, label='undecided in both')], loc='upper left', fontsize=8, framealpha=0.9)
plt.tight_layout()
plt.savefig(os.path.join(HERE, 'figure_4_1_en.png'), dpi=150)
