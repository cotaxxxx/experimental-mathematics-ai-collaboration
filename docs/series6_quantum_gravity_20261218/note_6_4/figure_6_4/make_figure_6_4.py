"""Figure 1 of the 6-4 note (chat). Usage: python3 -I make_figure_6_4.py RESULT_DIR OUT_DIR
RESULT_DIR holds primary_cells_main.csv, checker_cells_main.csv, primary_cells_check.csv, checker_cells_check.csv
and answer_key/ANSWER_KEY_6_4_CHECK_GAMMA0.csv. Writes figure_6_4_ja.png and figure_6_4_en.png."""
import csv, sys, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mp
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
plt.rcParams['svg.hashsalt'] = '6-4'
R, OUT = sys.argv[1], sys.argv[2]
def load(p):
    d = {}
    for r in csv.DictReader(open(p, newline='')):
        d[(int(r['i']), int(r['j']))] = (int(r['k']), int(r['e90']), int(r['e60']), int(r['e45'])) if r['status'] == 'COUNTED' else None
    return d
P, M = load(f'{R}/primary_cells_main.csv'), load(f'{R}/checker_cells_main.csv')
PC, MC = load(f'{R}/primary_cells_check.csv'), load(f'{R}/checker_cells_check.csv')
K = load(f'{R}/answer_key/ANSWER_KEY_6_4_CHECK_GAMMA0.csv')
code = {(0,0,0,0): 0, (1,0,0,0): 1, (1,1,0,0): 2, (1,1,1,0): 3}
cols = ['#d9d9d9', '#9ecae1', '#4292c6', '#08306b', '#ffffff']
cm = ListedColormap(cols)
A = np.full((64, 64), 4); W = np.zeros((64, 64), int)
for (i, j) in P:
    p, m = P[(i, j)], M[(i, j)]
    assert not (p and m and p != m)
    t = m or p
    if t: A[j, i] = code[t]
    W[j, i] = 0 if (p and m) else 1 if m else 2 if p else 3
def strip(T):
    return np.array([code[T[(i, 0)]] if T[(i, 0)] else 4 for i in range(64)])
S = np.vstack([strip(K), strip(PC), strip(MC)])
T = {'ja': dict(
        a='(a) 本題：数えた組（検算の束が数えた所はその値、ほかは正の束）',
        b='(b) 本題：どちらの束が数えたか',
        c='(c) 答え合わせ γ = 0（w だけで決まる）：封をした答え・正の束・検算の束',
        lab=['地平線なし (0,0,0,0)', '地平線あり・90° でも平らな線なし (1,0,0,0)', '90° で平らな線あり・60° でなし (1,1,0,0)', '60° と 90° で平らな線あり・45° でなし (1,1,1,0)', '未決'],
        wl=['両方', '検算の束だけ', '正の束だけ', '両方とも未決'],
        rows=['封をした答え', '正の束', '検算の束'],
        foot='小さな四角は閉じた区画 w ∈ [i/64,(i+1)/64]、γ ∈ [j/8,(j+1)/8]。両方が数えた区画で組の食い違いは 0。45° から平らな線が見える区画はない。\n桃色の破線（c）は封をした答えの境 w = (14√3 − 15)/16 ≈ 0.578（真横）、w ≈ 0.308（60°）、w = 1（地平線）。白は未決で、物理的な境そのものではない。'),
     'en': dict(
        a='(a) Main model: counted tuple (checking bundle where it counted, else primary)',
        b='(b) Main model: which bundle counted',
        c='(c) Check model γ = 0 (depends on w only): sealed answers, primary bundle, checking bundle',
        lab=['no horizon (0,0,0,0)', 'horizon, no flat line even at 90° (1,0,0,0)', 'flat line at 90°, not at 60° (1,1,0,0)', 'flat line at 60° and 90°, not at 45° (1,1,1,0)', 'undecided'],
        wl=['both', 'checking bundle only', 'primary bundle only', 'neither (both undecided)'],
        rows=['sealed answers', 'primary', 'checking'],
        foot='Each small square is a closed cell w ∈ [i/64,(i+1)/64], γ ∈ [j/8,(j+1)/8]. No conflicting tuple in any cell counted by both. No cell shows a flat line at 45°.\nPink dashed lines in (c): sealed boundaries w = (14√3 − 15)/16 ≈ 0.578 (edge-on), w ≈ 0.308 (60°), w = 1 (horizon). White = undecided, not a physical boundary as such.')}
for lang, t in T.items():
    fig = plt.figure(figsize=(12.5, 8.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[4.2, 1.15], hspace=0.42, wspace=0.18)
    ax = fig.add_subplot(gs[0, 0])
    ax.imshow(A, origin='lower', cmap=cm, vmin=-0.5, vmax=4.5, extent=[0, 1, 0, 8], aspect='auto', interpolation='nearest')
    ax.set_xlabel('w'); ax.set_ylabel('γ'); ax.set_title(t['a'], fontsize=10)
    ax.legend(handles=[mp.Patch(facecolor=c, edgecolor='#888', label=l) for c, l in zip(cols, t['lab'])], loc='upper right', fontsize=8)
    ax2 = fig.add_subplot(gs[0, 1])
    wc = ['#74c476', '#fdae6b', '#9e9ac8', '#ffffff']
    ax2.imshow(W, origin='lower', cmap=ListedColormap(wc), vmin=-0.5, vmax=3.5, extent=[0, 1, 0, 8], aspect='auto', interpolation='nearest')
    ax2.set_xlabel('w'); ax2.set_ylabel('γ'); ax2.set_title(t['b'], fontsize=10)
    n = [int((W == k).sum()) for k in range(4)]
    ax2.legend(handles=[mp.Patch(facecolor=c, edgecolor='#888', label=f'{l} ({x})') for c, l, x in zip(wc, t['wl'], n)], loc='upper right', fontsize=8)
    ax3 = fig.add_subplot(gs[1, :])
    ax3.imshow(S, cmap=cm, vmin=-0.5, vmax=4.5, extent=[0, 1, 2.5, -0.5], aspect='auto', interpolation='nearest')
    for x in (0.578044456622767631836515548818, 0.308120111593239748833640722457, 1.0):
        ax3.axvline(x, color='#e7298a', ls='--', lw=1.2)
    ax3.set_yticks([0, 1, 2]); ax3.set_yticklabels(t['rows'], fontsize=9); ax3.set_xlabel('w'); ax3.set_title(t['c'], fontsize=10)
    ax3.set_xticks(np.arange(0, 1.01, 0.1))
    for y in (0.5, 1.5): ax3.axhline(y, color='#666', lw=0.6)
    fig.text(0.5, 0.012, t['foot'], ha='center', fontsize=8.2)
    fig.subplots_adjust(left=0.095, right=0.98, top=0.95, bottom=0.12)
    fig.savefig(os.path.join(OUT, f'figure_6_4_{lang}.png'), dpi=130, metadata={'Software': None})
    plt.close(fig)
print('ok')
