"""Figure 1 of note 7-1: (a) band types on the main plane, union of the two bundles;
(b) check model (gamma=0): width l1 of the inner band and gap g1, cell intervals of both bundles and exact curves."""
import csv, sys, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from matplotlib import font_manager as fm
import numpy as np

for f in fm.findSystemFonts():
    if "NotoSansCJK-Regular" in f:
        fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK JP"
R = sys.argv[1]; OUT = sys.argv[2]; LANG = sys.argv[3] if len(sys.argv) > 3 else "ja"
CATS = ["h=2,a=0,b=1,e=I-inf", "h=0,a=1,b=1,e=S-inf", "h=0,a=1,b=2,e=S-P|I-inf", "h=0,a=1,b=2,e=S-O|I-inf"]
T = {
 "ja": dict(lab=["地平線あり：帯 1 本 [I, ∞)", "地平線なし：帯 1 本 [S, ∞)",
                 "地平線なし：帯 2 本 [S, P) と (I, ∞)", "地平線なし：帯 2 本 [S, O) と (I, ∞)"],
            und="未決（二つの束のどちらも測らなかった）",
            t0="(a) 本題：安定な帯の型", t1="(b) 答え合わせ（γ = 0）：内側の帯の幅 $\\ell_1$ と隙間 $g_1$",
            xl="w（量子補正の強さ）", yl1="幅（x の差）",
            l1="$\\ell_1$（内側の帯の幅）", g1="$g_1$（帯の間の隙間）", ex="正確な値", bp="正の束の区間", bc="検算の束の区間",
            note="(a) 二つの束の和（共に測った区画で食い違い 0）。(b) 縦の棒は列ごとの区間（区画の全点で成り立つ）。\n破線：w = 1（地平線が消える）、w ≈ 1.2120（内側の帯の外端が P から O に替わる）、w = 3/4 + 1/√2 ≈ 1.4571（二つの帯がつながる）。"),
 "en": dict(lab=["horizon: one band [I, ∞)", "no horizon: one band [S, ∞)",
                 "no horizon: two bands [S, P) and (I, ∞)", "no horizon: two bands [S, O) and (I, ∞)"],
            und="undecided (measured by neither bundle)",
            t0="(a) Main model: type of the stable bands", t1="(b) Check model (γ = 0): inner width $\\ell_1$ and gap $g_1$",
            xl="w (strength of the correction)", yl1="width (difference in x)",
            l1="$\\ell_1$ (width of the inner band)", g1="$g_1$ (gap between the bands)", ex="exact value", bp="primary bundle interval", bc="checker bundle interval",
            note="(a) Union of the two bundles (0 disagreements where both measured). (b) Vertical bars: per-column intervals valid at every point of the cell.\nDashed: w = 1 (horizon disappears), w ≈ 1.2120 (outer end of the inner band changes from P to O), w = 3/4 + 1/√2 ≈ 1.4571 (the bands join)."),
}[LANG]
cols = ["#08306b", "#00b894", "#ee7fac", "#6a4ce2", "#d9d9d9"]; UND = 4

def cells(p):
    d = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        d[(int(r["i"]), int(r["j"]))] = None if r["status"] != "MEASURED" else f'h={r["h"]},a={r["a"]},b={r["b"]},e={r["e"]}'
    return d
def widths(p):
    d = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if int(r["j"]) == 0: d[(int(r["i"]), r["name"])] = (float(r["lo"]), float(r["hi"]))
    return d
a, b = cells(f"{R}/primary_cells_main.csv"), cells(f"{R}/checker_cells_main.csv")
A = np.full((64, 64), UND)
for k in a:
    u = a[k] or b[k]
    if u:
        assert a[k] in (None, u) and b[k] in (None, u)
        A[k[1], k[0]] = CATS.index(u)
wp, wc = widths(f"{R}/primary_widths_check.csv"), widths(f"{R}/checker_widths_check.csv")

def roots(c):  # ascending coefficients -> sorted positive real roots
    r = np.roots(c[::-1]); return sorted(x.real for x in r if abs(x.imag) < 1e-9 and x.real > 0)
WLR, WM = 1.212019052838329, 0.75 + 1 / math.sqrt(2)
ws = np.linspace(1.0005, WM - 1e-4, 1500); L1 = []; G1 = []
for w in ws:
    A1 = math.sqrt(w)
    P = [r for r in roots([w * w, -w, 2 * w, -3, 1]) if r > A1]          # x^4-3x^3+2wx^2-wx+w^2
    K = [r for r in roots([-3 * w * w, 2 * w, 6 * w, -6, 1]) if r > A1]  # x^4-6x^3+6wx^2+2wx-3w^2
    if w < WLR: L1.append(P[0] - A1); G1.append(K[-1] - P[0])
    else: L1.append(K[0] - A1); G1.append(K[-1] - K[0])

fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.8), dpi=200, gridspec_kw=dict(width_ratios=[1, 1.15]))
ax = axs[0]
ax.imshow(A, origin="lower", cmap=ListedColormap(cols), vmin=-0.5, vmax=4.5, extent=[0, 1.6, 0, 8], aspect="auto", interpolation="nearest")
ax.set_title(T["t0"], fontsize=10); ax.set_xlabel(T["xl"], fontsize=9); ax.set_ylabel("γ", fontsize=9); ax.tick_params(labelsize=8)
ax = axs[1]
for (nm, colr) in (("l1", "#d62728"), ("g1", "#1f77b4")):
    for i in range(64):
        w0 = i / 40
        for d, off, alpha, lw in ((wp, -0.004, 0.35, 2.2), (wc, 0.004, 0.95, 2.2)):
            if (i, nm) in d:
                lo, hi = d[(i, nm)]; ax.plot([w0 + 0.0125 + off] * 2, [lo, hi], color=colr, alpha=alpha, lw=lw, solid_capstyle="butt")
ax.plot(ws, L1, color="#222222", lw=0.9); ax.plot(ws, G1, color="#222222", lw=0.9)
for wv in (1.0, WLR, WM): ax.axvline(wv, color="#555555", lw=0.6, ls=(0, (3, 2)))
ax.set_xlim(0.98, 1.6); ax.set_ylim(0, 3.8)
ax.set_title(T["t1"], fontsize=10); ax.set_xlabel(T["xl"], fontsize=9); ax.set_ylabel(T["yl1"], fontsize=9); ax.tick_params(labelsize=8)
ax.text(1.10, 0.25, "$\\ell_1$", color="#d62728", fontsize=10); ax.text(1.10, 3.05, "$g_1$", color="#1f77b4", fontsize=10)
h1 = [Patch(color=cols[k], label=T["lab"][k]) for k in range(4)] + [Patch(color=cols[UND], label=T["und"])]
h2 = [Line2D([], [], color="#222222", lw=0.9, label=T["ex"]), Line2D([], [], color="#888888", alpha=0.35, lw=2.2, label=T["bp"]),
      Line2D([], [], color="#888888", lw=2.2, label=T["bc"])]
fig.legend(handles=h1 + h2, loc="lower center", ncol=3, fontsize=7.5, frameon=False, bbox_to_anchor=(0.5, 0.06))
fig.text(0.5, 0.005, T["note"], ha="center", fontsize=7.2, color="#555555")
fig.tight_layout(rect=(0, 0.2, 1, 1))
fig.savefig(OUT, dpi=200)
