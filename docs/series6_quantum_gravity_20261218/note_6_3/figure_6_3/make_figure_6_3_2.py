"""Figure 2 of Experimental Mathematics 6-3 (reference reading, binary64 floating point, not a claim).
Usage: python3 -I make_figure_6_3_2.py ja|en OUT.png"""
import sys, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
lang, out = sys.argv[1], sys.argv[2]
J = lang == 'ja'
plt.rcParams['font.family'] = ['Noto Sans CJK JP', 'DejaVu Sans']
def polys(l, q):
    L, Q = l * l, q * q
    A = [1, -Q, 0, -4 * L, -2 * L * Q, L * Q * Q]
    P = [1, -3, 2 * Q, 4 * L, 2 * L * Q, 2 * L * Q, 4 * L * L, 4 * L * L * Q, L * L * Q * Q]
    M = [1, -6, 9 * Q, 22 * L - 4 * Q * Q, 3 * L * Q, -12 * L * Q * (Q + 1), 2 * L * Q * Q - 32 * L * L, -36 * L * L * Q, -6 * L * L * Q * Q, 4 * L * L * Q ** 3]
    H = [1, -2, Q, 2 * L, L * Q]
    return H, P, A, M
def f(x, l, q):
    return 1 - (2 * x - q * q) * x * x / (x ** 4 + (2 * x + q * q) * l * l)
sA, sM = (math.sqrt(5) - 1) / 4, float(np.roots([-32, -36, -6, 4])[np.isreal(np.roots([-32, -36, -6, 4]))].real.max())
fig, (a0, a1) = plt.subplots(2, 1, figsize=(9.5, 8.6), gridspec_kw={'height_ratios': [1.15, 1]})
# (a) scaled bump
s = np.linspace(0, 0.75, 600)
l = 1.1
for q, c in [(0.5, '#fdae6b'), (0.3, '#e6550d'), (0.1, '#a63603')]:
    a0.plot(s, (f(s * q * q, l, q) - 1) * l * l / q ** 4, color=c, lw=1.8, label=f'ℓ = 1.1, q = {q}')
a0.plot(s, s * s * (1 - 2 * s) / (1 + 2 * s), color='k', lw=1.2, ls='--', label=('q → 0 の極限 s²(1 − 2s)/(1 + 2s)' if J else 'limit q → 0: s²(1 − 2s)/(1 + 2s)'))
a0.axvline(sA, color='#3182bd', lw=1); a0.axvline(sM, color='#756bb1', lw=1)
a0.text(sA + 0.008, -0.045, ('f の山（f′ = 0、a）\ns = (√5 − 1)/4 ≈ 0.309\n（q → 0 の極限）' if J else 'top of the bump (f′ = 0, a)\ns = (√5 − 1)/4 ≈ 0.309\n(limit q → 0)'), color='#3182bd', fontsize=9)
a0.text(sM - 0.008, -0.045, ('安定な円軌道が\n外向きに終わる点（m₋）\ns ≈ 0.2415\n（q → 0 の極限）' if J else 'stable circular orbits\nend outward (m₋)\ns ≈ 0.2415\n(limit q → 0)'), color='#756bb1', fontsize=9, ha='right')
a0.axhline(0, color='0.6', lw=0.8)
a0.set_xlabel('s = x / q²'); a0.set_ylabel('(f − 1) ℓ² / q⁴')
a0.set_title(('(a) 中心のすぐ外の f の小さな山\n（x を q² で、f − 1 を q⁴/ℓ² で割ると、3 本と極限がほぼ一つの曲線に重なる）' if J else '(a) The small bump of f just outside the centre\n(x divided by q², f − 1 by q⁴/ℓ²: the three curves and the limit nearly coincide)'), fontsize=11)
a0.legend(fontsize=8.5, loc='lower left')
# (b) where things sit along x, l = 1.1, q = 0 vs 0.3
xs = np.logspace(-3.3, 1, 4000)
def row(y, q, lab):
    H, P, A, M = polys(l, q)
    if q == 0:
        A = [1, 0, 0, -4 * l * l, 0, 0]
    Av, Pv, Mv = np.polyval(A, xs), np.polyval(P, xs), np.polyval(M, xs)
    C = (Av > 0) & (Pv > 0)
    st = C & (Mv > 0); un = C & (Mv < 0)
    for mask, col in [(st, '#74c476'), (un, '#fd8d3c')]:
        a1.fill_between(xs, y - 0.32, y + 0.32, where=mask, color=col, step='mid', lw=0)
    rA = sorted(r.real for r in np.roots(A) if abs(r.imag) < 1e-12 and r.real > 1e-9)
    rM = sorted(r.real for r in np.roots(M) if abs(r.imag) < 1e-12 and r.real > 1e-9)
    for r in rA:
        a1.plot(r, y + 0.45, 'v', color='#3182bd', ms=8)
    for r in rM:
        Ar, Pr = np.polyval(A, r), np.polyval(P, r)
        if Ar > 0 and Pr > 0:
            d = np.polyval(np.polyder(M), r)
            a1.plot(r, y - 0.45, '^' if d > 0 else 'X', color='#756bb1', ms=8)
    a1.text(xs[0] * 0.92, y, lab, ha='right', va='center', fontsize=10)
row(1, 0.0, 'q = 0\n(Hayward)')
row(0, 0.3, 'q = 0.3')
a1.set_xscale('log'); a1.set_ylim(-0.8, 1.8); a1.set_yticks([]); a1.set_xlim(xs[0], xs[-1])
a1.set_xlabel('x = r/M（対数目盛）' if J else 'x = r/M (log scale)')
a1.set_title(('(b) ℓ = 1.1 で、x に沿って何があるか（q = 0 は a = 1、m₋ = 1。q = 0.3 は a = 2、m₋ = 2）' if J else '(b) What lies along x at ℓ = 1.1 (q = 0: a = 1, m₋ = 1; q = 0.3: a = 2, m₋ = 2)'), fontsize=11)
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
a1.legend(handles=[Patch(color='#74c476', label='C の中で円軌道が安定（M > 0）' if J else 'in C, circular orbits stable (M > 0)'),
                   Patch(color='#fd8d3c', label='C の中で円軌道が不安定（M < 0）' if J else 'in C, circular orbits unstable (M < 0)'),
                   Line2D([], [], marker='v', ls='', color='#3182bd', label='静止できる点（f′ = 0）' if J else 'static point (f′ = 0)'),
                   Line2D([], [], marker='^', ls='', color='#756bb1', label='m₊（外向きに安定が始まる）' if J else 'm₊ (stability begins outward)'),
                   Line2D([], [], marker='X', ls='', color='#756bb1', label='m₋（外向きに安定が終わる）' if J else 'm₋ (stability ends outward)')],
          fontsize=8.5, loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=3)
fig.text(0.5, 0.005, ('参考の図：監査が binary64 の浮動小数点で描いた。区画ごとの区間演算の結果ではなく、主張ではない。' if J else
                      'Reference figure: drawn by the audit in binary64 floating point. Not a result of the cell-wise interval computation, and not a claim.'),
         ha='center', fontsize=8.5)
plt.tight_layout(rect=[0.06, 0.02, 1, 1])
plt.savefig(out, dpi=130)
print('sA', sA, 'sM', sM)
