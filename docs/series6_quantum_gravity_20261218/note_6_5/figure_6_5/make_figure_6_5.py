"""Figure 1 of the 6-5 note (audit). Usage: python3 -I make_figure_6_5.py RESULT_DIR OUT_DIR
RESULT_DIR holds primary_cells_{main,check}.csv, checker_cells_{main,check}.csv and
answer_key/ANSWER_KEY_6_5_CHECK_GAMMA0.csv. Writes figure_6_5_ja.png and figure_6_5_en.png."""
import csv, sys, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mp
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
R, OUT = sys.argv[1], sys.argv[2]
F = ('h', 'p_plus', 'p_minus', 'i_plus', 'i_minus')
def load(p):
    d = {}
    for r in csv.DictReader(open(p, newline='')):
        d[(int(r['i']), int(r['j']))] = tuple(int(r[k]) for k in F) if r['status'] == 'COUNTED' else None
    return d
P, M = load(f'{R}/primary_cells_main.csv'), load(f'{R}/checker_cells_main.csv')
PC, MC = load(f'{R}/primary_cells_check.csv'), load(f'{R}/checker_cells_check.csv')
K = load(f'{R}/answer_key/ANSWER_KEY_6_5_CHECK_GAMMA0.csv')
TUP = [(2,1,1,1,1), (0,2,2,1,1), (0,0,2,2,1), (0,0,2,0,1), (0,0,0,2,2), (0,0,0,0,2), (0,0,0,0,0)]
code = {t: n for n, t in enumerate(TUP)}
cols = ['#08306b', '#6a4ce2', '#ee7fac', '#00b894', '#f2a600', '#f47230', '#c6dbef', '#ffffff']
UND = len(TUP)
cm = ListedColormap(cols)
EXT = [0, 1.6, 0, 1.25]
def grid(T):
    A = np.full((64, 64), UND)
    for (i, j), t in T.items():
        if t: A[j, i] = code[t]
    return A
A = np.full((64, 64), UND); W = np.zeros((64, 64), int)
for c in P:
    p, m = P[c], M[c]
    assert not (p and m and p != m)
    t = m or p
    i, j = c
    if t: A[j, i] = code[t]
    W[j, i] = 0 if (p and m) else 1 if m else 2 if p else 3
for c in PC:
    for X in (PC, MC):
        if X[c] and K[c]: assert X[c] == K[c]
T = {'ja': dict(
        a='(a) 本題 γ = 9/2：数えた組（少なくとも一方の束）',
        b='(b) 本題：どちらの束が数えたか',
        c=['(c) 答え合わせ γ = 0：封をした答え', '正の束', '検算の束'],
        lab=['地平線 2 つ (2,1,1,1,1)', '地平線なし (0,2,2,1,1)', '地平線なし (0,0,2,2,1)', '地平線なし (0,0,2,0,1)',
             '地平線なし (0,0,0,2,2)', '地平線なし (0,0,0,0,2)', '地平線なし (0,0,0,0,0)', '未決'],
        wl=['両方', '検算の束だけ', '正の束だけ', '両方とも未決'],
        foot='組は (h, p₊, p₋, i₊, i₋)。小さな四角は閉じた区画 w ∈ [i/40,(i+1)/40]、a ∈ [5j/256,5(j+1)/256]。'
             '両方が数えた区画で組の食い違いは 0。封をした答えが判定した区画と比べて違う組は 0。\n'
             '白は未決で、物理的な境そのものではない。(c) の封をした答えは、区画全体に一つの組を当てた区画（COUNTED）だけを塗った。'),
     'en': dict(
        a='(a) Main model γ = 9/2: counted tuple (at least one bundle)',
        b='(b) Main model: which bundle counted',
        c=['(c) Check model γ = 0: sealed answer', 'primary bundle', 'checking bundle'],
        lab=['two horizons (2,1,1,1,1)', 'no horizon (0,2,2,1,1)', 'no horizon (0,0,2,2,1)', 'no horizon (0,0,2,0,1)',
             'no horizon (0,0,0,2,2)', 'no horizon (0,0,0,0,2)', 'no horizon (0,0,0,0,0)', 'undecided'],
        wl=['both', 'checking bundle only', 'primary bundle only', 'neither (both undecided)'],
        foot='Tuples are (h, p₊, p₋, i₊, i₋). Each small square is a closed cell w ∈ [i/40,(i+1)/40], a ∈ [5j/256,5(j+1)/256]. '
             'No disagreeing tuple in any cell counted by both; no tuple different from the sealed answer where it decided.\n'
             'White = undecided, not a physical boundary as such. In (c) the sealed answer colours only cells it marks COUNTED (one tuple assigned to the whole cell).')}
for lang, t in T.items():
    fig = plt.figure(figsize=(12.5, 10.2))
    gs = fig.add_gridspec(2, 6, height_ratios=[1.0, 0.62], hspace=0.42, wspace=0.55)
    ax = fig.add_subplot(gs[0, 0:3])
    ax.imshow(A, origin='lower', cmap=cm, vmin=-0.5, vmax=UND + 0.5, extent=EXT, aspect='auto', interpolation='nearest')
    ax.set_xlabel('w'); ax.set_ylabel('a'); ax.set_title(t['a'], fontsize=10)
    ax2 = fig.add_subplot(gs[0, 3:6])
    wc = ['#74c476', '#fdae6b', '#222222', '#ffffff']
    ax2.imshow(W, origin='lower', cmap=ListedColormap(wc), vmin=-0.5, vmax=3.5, extent=EXT, aspect='auto', interpolation='nearest')
    ax2.set_xlabel('w'); ax2.set_ylabel('a'); ax2.set_title(t['b'], fontsize=10)
    ax2.legend(handles=[mp.Patch(facecolor=c, edgecolor='#888', label=l) for c, l in zip(wc, t['wl'])],
               loc='upper center', bbox_to_anchor=(0.5, -0.11), ncol=4, fontsize=8, frameon=False)
    for n, (X, ttl) in enumerate(zip((K, PC, MC), t['c'])):
        axc = fig.add_subplot(gs[1, 2 * n:2 * n + 2])
        axc.imshow(grid(X), origin='lower', cmap=cm, vmin=-0.5, vmax=UND + 0.5, extent=EXT, aspect='auto', interpolation='nearest')
        axc.set_title(ttl, fontsize=9); axc.set_xlabel('w')
        if n == 0: axc.set_ylabel('a')
    for a_ in fig.axes:
        for s in a_.spines.values(): s.set_edgecolor('#888')
    fig.legend(handles=[mp.Patch(facecolor=c, edgecolor='#888', label=l) for c, l in zip(cols, t['lab'])],
               loc='lower center', ncol=4, fontsize=8.5, bbox_to_anchor=(0.5, 0.045), frameon=False)
    fig.text(0.5, 0.005, t['foot'], ha='center', va='bottom', fontsize=8.2, color='#333')
    fig.subplots_adjust(top=0.96, bottom=0.17, left=0.06, right=0.98)
    fig.savefig(os.path.join(OUT, f'figure_6_5_{lang}.png'), dpi=150)
    plt.close(fig)
print('ok')
