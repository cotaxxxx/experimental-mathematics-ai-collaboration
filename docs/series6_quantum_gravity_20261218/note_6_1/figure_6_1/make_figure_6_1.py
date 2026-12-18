"""Figure 1 of the 6-1 note. Usage: python3 -I make_figure_6_1.py RESULTS_DIR OUT.png [ja|en]"""
import csv, sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.patches as mp
from matplotlib.colors import ListedColormap
from matplotlib import font_manager
R, out, lang = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else 'ja')
if lang == 'ja':
    for f in font_manager.findSystemFonts():
        if 'NotoSansCJK' in f:
            font_manager.fontManager.addfont(f); plt.rcParams['font.family'] = font_manager.FontProperties(fname=f).get_name(); break
CODE = {'2/1/0/0/1/0': 1, '0/1/1/1/1/0': 2, '0/0/0/1/1/1': 3, '0/0/0/1/0/0': 4}
def load(p):
    A = np.zeros((64, 64), int)
    for r in csv.DictReader(open(p)):
        if r['status'] == 'COUNTED':
            A[int(r['j']), int(r['i'])] = CODE['/'.join(r[c] for c in ('h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus'))]
    return A
cm = ListedColormap(['#e4e4e4', '#257de0', '#f47230', '#00b894', '#f2a600'])
T = {'ja': ['(a) 答え合わせ γ = 0、検算の束', '(b) 本題、検算の束', '(c) 本題、正の束',
            ['未決', 'ブラックホール (2,1,0,0,1,0)', '地平線なし・光の輪 2 つ (0,1,1,1,1,0)',
             '地平線なし・不安定な円軌道の帯 (0,0,0,1,1,1)', '地平線なし・円軌道はすべて安定 (0,0,0,1,0,0)'],
            'w', 'γ（答え合わせでは目盛りだけ）'],
     'en': ['(a) check model γ = 0, check bundle', '(b) main model, check bundle', '(c) main model, primary bundle',
            ['undecided', 'black hole (2,1,0,0,1,0)', 'no horizon, two light rings (0,1,1,1,1,0)',
             'no horizon, band of unstable circular orbits (0,0,0,1,1,1)', 'no horizon, all circular orbits stable (0,0,0,1,0,0)'],
            'w', 'γ (axis only for the check model)']}[lang]
fig, axs = plt.subplots(1, 3, figsize=(15, 5.4), sharey=True)
crit = [1.0, (9 + 6 * 3 ** 0.5) / 16, (3 + 2 * 2 ** 0.5) / 4]
for k, (ax, f) in enumerate(zip(axs, ['muse_check_cells_check.csv', 'muse_check_cells_main.csv', 'gemini_primary_main_cells.csv'])):
    ax.imshow(load(f'{R}/{f}'), origin='lower', cmap=cm, vmin=0, vmax=4, extent=[0, 1.6, 0, 8], aspect='auto', interpolation='nearest')
    if k == 0:
        for c in crit: ax.axvline(c, color='#333', lw=0.8, ls='--')
    else:
        ax.axhline(4.5, color='#333', lw=0.8, ls='--')
    ax.set_title(T[k], fontsize=11); ax.set_xlabel(T[4])
axs[0].set_ylabel(T[5])
fig.legend([mp.Patch(color=c) for c in cm.colors], T[3], loc='lower center', ncol=3, frameon=False, fontsize=9)
fig.tight_layout(rect=[0, 0.1, 1, 1]); fig.savefig(out, dpi=130)
