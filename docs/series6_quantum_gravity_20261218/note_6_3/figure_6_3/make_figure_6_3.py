"""Figure 1 of Experimental Mathematics 6-3. Usage: python3 -I make_figure_6_3.py RESULT_DIR ja|en OUT.png"""
import csv, sys, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np
D, lang, out = sys.argv[1], sys.argv[2], sys.argv[3]
J = lang == 'ja'
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
K = ['h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus']
def load(fn):
    return {(int(r['i']), int(r['j'])): ('/'.join(r[k] for k in K) if r['status'] == 'COUNTED' else None)
            for r in csv.DictReader(open(f'{D}/{fn}', newline=''))}
# classes: 0 undecided, 1 horizon, 2 light-ring pair (no horizon), 3 no light ring, m_plus = 1, 4 no light ring, m_plus = 0
CLS = {'2/1/0/0/1/0': 1, '0/1/1/2/1/1': 2, '0/1/1/1/1/0': 2, '0/0/0/2/1/2': 3, '0/0/0/1/1/1': 3, '0/0/0/2/0/1': 4, '0/0/0/1/0/0': 4}
tc = ListedColormap(['#d9d9d9', '#2c7fb8', '#d95f0e', '#1b9e77', '#f3e7a1'])
cc = ListedColormap(['#d9d9d9', '#e6ab02', '#7570b3', '#252525'])
def grids(P, C):
    t = np.zeros((64, 64), int); cov = np.zeros((64, 64), int)
    for (i, j) in P:
        p, c = P[(i, j)], C[(i, j)]
        ref = c or p
        t[j, i] = CLS[ref] if ref else 0
        cov[j, i] = 3 if (p and c) else (1 if p else (2 if c else 0))
    return t, cov
fig = plt.figure(figsize=(11, 14.2))
gs = fig.add_gridspec(3, 2, height_ratios=[1, 1, 0.5], left=0.09, right=0.98, top=0.885, bottom=0.075, wspace=0.22, hspace=0.32)
ext = [0, 1.25, 0, 1.25]
rows = [('primary_main_cells.csv', 'checker_cells_main.csv', '本題（電荷を入れた Hayward）' if J else 'Main model (charged Hayward)'),
        ('primary_check_cells.csv', 'checker_cells_check.csv', '答え合わせ（Reissner–Nordström）' if J else 'Check model (Reissner–Nordström)')]
for r, (pf, cf, title) in enumerate(rows):
    t, cov = grids(load(pf), load(cf))
    a0, a1 = fig.add_subplot(gs[r, 0]), fig.add_subplot(gs[r, 1])
    a0.imshow(t, origin='lower', extent=ext, cmap=tc, vmin=0, vmax=4, interpolation='nearest')
    a1.imshow(cov, origin='lower', extent=ext, cmap=cc, vmin=0, vmax=3, interpolation='nearest')
    a0.set_title(f'{title}\n6 つの数（数えた区画）' if J else f'{title}\nthe six numbers (counted cells)', fontsize=11)
    a1.set_title(f'{title}\nどちらが数えたか（食い違い 0）' if J else f'{title}\nwhich bundle counted (0 disagreements)', fontsize=11)
    for a in (a0, a1):
        a.set_xlabel('ℓ'); a.set_ylabel('q')
        if r == 1:
            for qc in (1.0, math.sqrt(9 / 8), math.sqrt(5) / 2):
                a.axhline(qc, color='#e7298a', lw=0.8, ls='--')
    if r == 0:
        fig.legend(handles=[Patch(fc='#2c7fb8', label='地平線あり 2/1/0/0/1/0' if J else 'horizons 2/1/0/0/1/0'),
                           Patch(fc='#d95f0e', label='地平線なし・光の輪の対 0/1/1/2/1/1（線と RN は 0/1/1/1/1/0）' if J else 'no horizon, light-ring pair 0/1/1/2/1/1 (lines, RN: 0/1/1/1/1/0)'),
                           Patch(fc='#1b9e77', label='光の輪なし・m₊ = 1 0/0/0/2/1/2（線と RN は 0/0/0/1/1/1）' if J else 'no light ring, m₊ = 1 0/0/0/2/1/2 (lines, RN: 0/0/0/1/1/1)'),
                           Patch(fc='#f3e7a1', label='光の輪なし・m₊ = 0 0/0/0/2/0/1（線と RN は 0/0/0/1/0/0）' if J else 'no light ring, m₊ = 0 0/0/0/2/0/1 (lines, RN: 0/0/0/1/0/0)'),
                           Patch(fc='#d9d9d9', label='未決（上・中段は両方とも未決、下段は各行の未決）' if J else 'undecided (top, middle: by both; bottom: by that row)')],
                  loc='upper center', bbox_to_anchor=(0.5, 0.995), ncol=2, fontsize=8.5, framealpha=0.95)
        a1.legend(handles=[Patch(fc='#252525', label='両方が数えた（すべて一致）' if J else 'both counted (all agree)'),
                           Patch(fc='#7570b3', label='検算の束だけ' if J else 'checking bundle only'),
                           Patch(fc='#e6ab02', label='正の束だけ' if J else 'primary bundle only'),
                           Patch(fc='#d9d9d9', label='両方とも未決' if J else 'undecided by both')],
                  loc='upper right', fontsize=8, framealpha=0.95)
# line strips
key = {'hay': load('answer_key/ANSWER_KEY_6_3_HAYWARD_LINE.csv'), 'bar': load('answer_key/ANSWER_KEY_6_3_BARDEEN_LINE.csv')}
lines = [('hay', 'primary_hayward_cells.csv', 'checker_cells_lines_hayward.csv', 'Hayward の線（q = 0）' if J else 'Hayward line (q = 0)', 'ℓ',
          (4 / (3 * math.sqrt(3)), 0.950907217891, 1.22789076683)),
         ('bar', 'primary_bardeen_cells.csv', 'checker_cells_lines_bardeen.csv', 'Bardeen の線' if J else 'Bardeen line', 'g',
          (4 / (3 * math.sqrt(3)), 0.858650103360, 0.956296223019))]
for c, (m, pf, cf, title, var, crit) in enumerate(lines):
    a = fig.add_subplot(gs[2, c])
    P, C = load(pf), load(cf)
    g = np.zeros((3, 64), int)
    for i in range(64):
        for rr, X in enumerate((C, P, key[m])):
            v = X[(i, 0)]
            g[rr, i] = CLS[v] if v else 0
    a.imshow(g, origin='lower', extent=[0, 1.25, 0, 3], cmap=tc, vmin=0, vmax=4, aspect='auto', interpolation='nearest')
    for y in (1, 2):
        a.axhline(y, color='white', lw=2)
    for x in crit:
        a.axvline(x, color='#e7298a', lw=0.9, ls='--')
    a.set_yticks([0.5, 1.5, 2.5])
    a.set_yticklabels(['検算の束', '正の束', '封をした答え'] if J else ['checking', 'primary', 'sealed answer'])
    a.set_xlabel(var); a.set_title(f'{title}\n両方の束と封をした答え（食い違い 0）' if J else f'{title}\nboth bundles and the sealed answer (0 disagreements)', fontsize=11)
note = ('桃色の破線：境の値（封をした答えを作った正確な計算による。RN は q = 1、√(9/8)、√5/2。Hayward は ℓ ≈ 0.7698、0.9509、1.2279。Bardeen は g ≈ 0.7698、0.8587、0.9563）。'
        '\n各区画は幅 5/256。6 つの数は h/p_u/p_s/a/m₊/m₋。左の図の色は、検算の束が数えた所はその値、そうでなければ正の束の値。'
        if J else
        'Pink dashed lines: critical values from the exact computation behind the sealed answer (RN q = 1, √(9/8), √5/2; Hayward ℓ ≈ 0.7698, 0.9509, 1.2279; Bardeen g ≈ 0.7698, 0.8587, 0.9563).'
        '\nCells have width 5/256. The six numbers are h/p_u/p_s/a/m₊/m₋. Left panels show the checking bundle\'s value where it counted, otherwise the primary bundle\'s.')
fig.text(0.5, 0.012, note, ha='center', fontsize=8.5)
plt.savefig(out, dpi=130)
