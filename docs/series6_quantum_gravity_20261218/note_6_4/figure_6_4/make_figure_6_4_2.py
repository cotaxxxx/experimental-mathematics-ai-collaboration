"""Figure 2 of the 6-4 note (chat): reference shadow edges in binary64 floating point (not interval results).
Usage: python3 -I make_figure_6_4_2.py OUT_DIR. Writes figure_6_4_2_ja.png and figure_6_4_2_en.png."""
import sys, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
OUT = sys.argv[1]
def parts(r, a, w, g):
    S = r**3 + w*r + w*g; Sp = 3*r**2 + w
    D = r**2 + a**2 - 2*r**4/S
    Dp = 2*r - (8*r**3*S - 2*r**4*Sp)/S**2
    return D, Dp
def a_ext(w, g):
    r = np.linspace(1e-4, 2, 2000001); S = r**3 + w*r + w*g
    A = 2*r**4/S - r**2; return float(np.sqrt(A.max()))
def edge(a, w, g, th):
    r = np.linspace(0.05, 8, 800001); D, Dp = parts(r, a, w, g)
    xi = ((r**2 + a**2)*Dp - 4*r*D)/(a*Dp)
    eta = r**2*(16*a**2*D - 16*D**2 + 8*r*D*Dp - r**2*Dp**2)/(a**2*Dp**2)
    al = -xi/np.sin(th); b2 = eta + a**2*np.cos(th)**2 - xi**2/np.tan(th)**2
    neg = np.where(D <= 0)[0]; lo = r[neg[-1]] if len(neg) else 0
    ok = (b2 > 0) & (r > lo) & np.isfinite(b2)
    x, y = al[ok], np.sqrt(b2[ok]); return np.r_[x, x[::-1]], np.r_[y, -y[::-1]]
cases = [(0.0, 0.0), (0.1, 0.0), (0.1, 4.5)]
T = {'ja': dict(t=['Kerr（w = 0）：(1,1,1,0)', 'w = 0.1、γ = 0：(1,1,1,0)', 'w = 0.1、γ = 9/2：(1,0,0,0)'],
                lab='a / a_e', foot='参考の図（主張ではない）。監査が binary64 の浮動小数点で描いた、真横（θ_o = 90°）から見た影の縁。区画ごとの区間演算の結果ではない。\n各図で a を極限の回転 a_e に近づけた。左と中では左の縁がまっすぐな線に近づき、右では a → a_e でも縁は丸いまま（組は区画の値）。'),
     'en': dict(t=['Kerr (w = 0): (1,1,1,0)', 'w = 0.1, γ = 0: (1,1,1,0)', 'w = 0.1, γ = 9/2: (1,0,0,0)'],
                lab='a / a_e', foot='Reference figure, not a claim. Shadow edges seen edge-on (θ_o = 90°), drawn by the audit in binary64 floating point, not cell-wise interval results.\nIn each panel a approaches the extremal spin a_e. Left and middle: the left edge approaches a straight line. Right: the edge stays round as a → a_e (tuples are the cell values).')}
cols = ['#c6dbef', '#6baed6', '#2171b5', '#08306b']
for lang, t in T.items():
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 5.0))
    for ax, (w, g), title in zip(axs, cases, t['t']):
        ae = a_ext(w, g)
        for fr, c in zip((0.5, 0.9, 0.99, 0.9999), cols):
            x, y = edge(ae*fr, w, g, np.pi/2); ax.plot(x, y, color=c, lw=1.5, label=f"{t['lab']} = {fr}")
        ax.set_aspect('equal'); ax.set_title(f"{title}\na_e = {ae:.4f}", fontsize=10); ax.set_xlabel('α'); ax.set_ylabel('β')
        ax.legend(fontsize=8, loc='center')
    fig.text(0.5, 0.015, t['foot'], ha='center', fontsize=8.3)
    fig.subplots_adjust(left=0.05, right=0.99, top=0.88, bottom=0.2, wspace=0.25)
    fig.savefig(os.path.join(OUT, f'figure_6_4_2_{lang}.png'), dpi=130, metadata={'Software': None}); plt.close(fig)
print('ok')
