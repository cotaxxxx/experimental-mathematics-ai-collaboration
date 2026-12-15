"""Figure 1 of GeoEnclosure Experiment 4-2 (audit). Reads the primary bundle's cell tables (identical to the
check bundle's on every cell) and draws both models; on the check model, the closed-form boundaries are overlaid.
Usage: python3 make_figure_4_2.py RESULTS_DIR OUT.png"""
import csv, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mpatches
R, out = sys.argv[1], sys.argv[2]
code = {"SEP": 0, "ENT": 1, "BELL": 2, "": 3}
cols = ["#d6e6f4", "#f2c88a", "#b8322a", "#3a3a3a"]
cmap = ListedColormap(cols)
def grid(f):
    M = np.zeros((64, 64))
    for r in csv.DictReader(open(f"{R}/{f}")): M[int(r["j"]), int(r["i"])] = code[r["class"]]
    return M
fig, ax = plt.subplots(1, 2, figsize=(10.0, 5.2), sharey=True)
panels = ((ax[0], "primary_bundle_zero1_cells.csv", "(a) Answer check: noise |01⟩ (closed form)"),
          (ax[1], "primary_bundle_plus0_cells.csv", "(b) Main: noise |+0⟩"))
for a, f, t in panels:
    a.imshow(grid(f), origin="lower", extent=[0, 1, 0, 1], cmap=cmap, vmin=-0.5, vmax=3.5, interpolation="nearest")
    a.set_title(t, fontsize=10.5); a.set_xlabel("p  (weight of the Bell state |Φ⁺⟩)")
    a.set_xticks([0, 1 / 3, 0.5, 2 ** -0.5, 1]); a.set_xticklabels(["0", "1/3", "0.5", "1/√2", "1"])
    a.set_xlim(0, 1); a.set_ylim(0, 1)
a = ax[0]
q = np.linspace(0, 1, 801)
s = np.sqrt((1 + 3 * q) * (1 - q))
a.plot(s / (2 + s), q, color="white", lw=0.9, ls="--")          # 4p² = (1-p)²(1+3q)(1-q)
a.plot([2 ** -0.5] * 2, [0, 1], color="white", lw=0.9, ls="--")  # 2p² = 1
ax[0].set_ylabel("q  (share of coloured noise within the noise)")
labels = ["not entangled (SEP)", "entangled, no CHSH violation (ENT)", "violates CHSH (BELL)", "undecided"]
fig.legend(handles=[mpatches.Patch(color=c, label=l) for c, l in zip(cols, labels)], loc="lower center", ncol=4, fontsize=9, frameon=False)
fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, wspace=0.08)
fig.savefig(out, dpi=150)
