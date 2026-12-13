"""Figure 1 of Experiment 2-2: range (2) maps. Usage: python3 -I make_figure_2_2.py <r2 ledger.jsonl> <2-1 results dir> <out.png>"""
import csv, json, sys
from fractions import Fraction
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

led, res, out = sys.argv[1:4]
W = Fraction(3, 2)
new = {}
with open(led, encoding="utf-8") as f:
    f.readline()
    for l in f:
        x = json.loads(l)
        i = int(32 + 32 * Fraction(x["box"][0][0]) / W); j = int(32 + 32 * Fraction(x["box"][1][0]) / W)
        new[(i, j)] = int(x["label"][6:]) if x["decision"] == "DECIDED" else (0 if x["decision"] == "NO_SOLUTION" else None)
pub = {}
for d in ["rematch/global_naive", "rematch/global_domain", "rematch/global_geo",
          "first_round/global_naive", "first_round/global_domain", "first_round/global_geo"]:
    for r in csv.DictReader(open(f"{res}/{d}/solver/cells.csv")):
        if r["state"] == "C":
            pub[(int(r["i"]), int(r["j"]))] = int(r["k"])

# count maps: 0 undecided, 1..4 counts (k=1,2,4 present)
kcol = {None: 0, 1: 1, 2: 2, 4: 3}
A = np.zeros((64, 64)); B = np.zeros((64, 64)); Cm = np.zeros((64, 64))
for i in range(64):
    for j in range(64):
        A[j, i] = kcol[pub.get((i, j))]
        B[j, i] = kcol[new[(i, j)]]
        p, n = pub.get((i, j)), new[(i, j)]
        Cm[j, i] = 1 if (p is not None and n is not None) else 2 if n is not None else 3 if p is not None else 0
kmap = ListedColormap(["#d9d9d9", "#4c78a8", "#f58518", "#b279a2"])
cmap = ListedColormap(["#d9d9d9", "#9ecae9", "#e45756", "#54a24b"])
fig, ax = plt.subplots(1, 3, figsize=(15, 6.4), constrained_layout=True)
ext = [-1.5, 1.5, -1.5, 1.5]
for a, M, cm, title in [(ax[0], A, kmap, "Experiment 2-1 (union of six published runs)"),
                        (ax[1], B, kmap, "Experiment 2-2 (one projective parameter)"),
                        (ax[2], Cm, cmap, "Comparison (0 disagreements)")]:
    a.imshow(M, origin="lower", extent=ext, cmap=cm, vmin=-0.5, vmax=3.5, interpolation="nearest")
    a.set_title(title, fontsize=11); a.set_xlabel("Px"); a.set_ylabel("Py"); a.set_aspect("equal")
leg1 = [Patch(color=c, label=l) for c, l in zip(kmap.colors, ["undecided", "1 equilibrium", "2 equilibria", "4 equilibria"])]
ax[1].legend(handles=leg1, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=9, frameon=False)
n_both = int((Cm == 1).sum()); n_new = int((Cm == 2).sum()); n_old = int((Cm == 3).sum()); n_nei = int((Cm == 0).sum())
leg2 = [Patch(color=cmap.colors[1], label=f"both counted, same k ({n_both})"),
        Patch(color=cmap.colors[2], label=f"only 2-2 ({n_new})"),
        Patch(color=cmap.colors[3], label=f"only 2-1 ({n_old})"),
        Patch(color=cmap.colors[0], label=f"neither ({n_nei})")]
ax[2].legend(handles=leg2, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=9, frameon=False)
fig.suptitle("Range (2): |Px|, |Py| <= 3/2, 64 x 64 closed load cells", fontsize=12)
fig.savefig(out, dpi=150)
print(n_both, n_new, n_old, n_nei)
