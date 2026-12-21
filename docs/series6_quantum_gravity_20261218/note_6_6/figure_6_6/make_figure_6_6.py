"""Figure 1 of note 6-6: union of the two bundles' counted cells (main model and RN check)."""
import csv, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib import font_manager as fm
import numpy as np

for f in fm.findSystemFonts():
    if "NotoSansCJK-Regular" in f:
        fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK JP"
R = sys.argv[1]  # result_6_6 directory
LANG = sys.argv[3] if len(sys.argv) > 3 else "ja"
CATS = ["2,1,0,+,+,+", "2,1,0,+,-,+", "0,1,1,+,-,+", "0,0,0,none,none,none"]
T = {
 "ja": dict(lab=["地平線あり：振動は速く、減衰も速い", "地平線あり：振動は速く、減衰は遅い",
                 "地平線なし・安定な光の輪あり：振動は速く、減衰は遅い", "光の輪なし"],
            und="未決（二つの束のどちらも数えなかった）",
            t0="本題（6-1 の量子補正の模型）", t1="答え合わせ（Reissner–Nordström）",
            xl="w（量子補正の強さ／RN では電荷の 2 乗）",
            note="二つの束の和（共に数えた区画で食い違い 0）。光の輪があると判定した区画はすべて Q > 1/2。RN は γ に依らない。右の破線は封をした答えの境 w ≈ 0.814、1、9/8。"),
 "en": dict(lab=["horizon: faster oscillation, faster damping", "horizon: faster oscillation, slower damping",
                 "no horizon, stable light ring: faster oscillation, slower damping", "no light ring"],
            und="undecided (counted by neither bundle)",
            t0="Main model (quantum-corrected model of 6-1)", t1="Check model (Reissner–Nordström)",
            xl="w (strength of the correction / squared charge for RN)",
            note="Union of the two bundles (0 disagreements where both counted). Every cell judged to have a light ring has Q > 1/2.\nRN does not depend on γ. Dashed lines: sealed-answer boundaries w ≈ 0.814, 1, 9/8."),
}[LANG]
LABEL = T["lab"]
cols = ["#6a4ce2", "#08306b", "#ee7fac", "#00b894", "#c6dbef"]
UND = 4

def load(p):
    d = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        d[(int(r["i"]), int(r["j"]))] = None if r["status"] != "COUNTED" else ",".join(
            [r["h"], r["L"], r["t"], r["s_Omega"], r["s_lambda"], r["s_Q"]])
    return d

def grid(a, b):
    A = np.full((64, 64), UND)
    for (i, j), v in a.items():
        u = v or b[(i, j)]
        if u:
            assert b[(i, j)] in (None, u) and (v in (None, u))
            A[j, i] = CATS.index(u)
    return A

M = grid(load(f"{R}/primary_cells_main.csv"), load(f"{R}/muse_cells_main.csv"))
C = grid(load(f"{R}/primary_cells_check.csv"), load(f"{R}/muse_cells_check.csv"))
EXT = [0, 1.6, 0, 8]
fig, axs = plt.subplots(1, 2, figsize=(9.2, 4.6), dpi=200, sharey=True)
for ax, A, t in ((axs[0], M, T["t0"]), (axs[1], C, T["t1"])):
    ax.imshow(A, origin="lower", cmap=ListedColormap(cols), vmin=-0.5, vmax=4.5, extent=EXT,
              aspect="auto", interpolation="nearest")
    ax.set_title(t, fontsize=10)
    ax.set_xlabel(T["xl"], fontsize=9)
    ax.tick_params(labelsize=8)
axs[0].set_ylabel("γ", fontsize=9)
for wv, lab in ((0.8144166, "λ = λ_S"), (1.0, "地平線が消える"), (1.125, "光の輪が消える")):
    axs[1].axvline(wv, color="#222222", lw=0.6, ls=(0, (3, 2)))
handles = [Patch(color=cols[k], label=LABEL[k]) for k in range(4)] + [Patch(color=cols[UND], label=T["und"])]
fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=8, frameon=False, bbox_to_anchor=(0.5, 0.045 if LANG == "ja" else 0.065))
fig.text(0.5, 0.005, T["note"],
         ha="center", fontsize=7.5, color="#555555")
fig.tight_layout(rect=(0, 0.2 if LANG == "ja" else 0.22, 1, 1))
fig.savefig(sys.argv[2], dpi=200)
