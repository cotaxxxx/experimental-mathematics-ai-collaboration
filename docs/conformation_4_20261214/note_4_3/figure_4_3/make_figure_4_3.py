"""Figure 1 of GeoEnclosure Experiment 4-3 (audit). Usage: python3 make_figure_4_3.py RESULTS_DIR OUT.png"""
import csv, sys, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mpatches
R, out = sys.argv[1], sys.argv[2]
ncol = ["#f4f1ea", "#cfe0f0", "#8fbde0", "#4d8fc4", "#24609b", "#173e6e"]
undec = "#3a3a3a"
cmap = ListedColormap(ncol + [undec])
def load(f):
    M = np.zeros((64, 64)); S = {}
    for r in csv.DictReader(open(f"{R}/{f}")):
        i, j = int(r["i"]), int(r["j"])
        M[j, i] = int(r["N"]) if r["status"] == "COUNTED" else 6
        S[(i, j)] = r["status"]
    return M, S
fig, ax = plt.subplots(1, 3, figsize=(14.2, 5.0), sharey=True)
Mf, _ = load("primary_bundle_flat_cells.csv")
Ms, Ps = load("primary_bundle_step_cells.csv")
_, Cs = load("check_bundle_step_cells.csv")
for a, M, t in ((ax[0], Mf, "(a) Answer check: no step (closed form)"), (ax[1], Ms, "(b) Main: step σ = 1/4 on the right half")):
    a.imshow(M, origin="lower", extent=[0, 16, 0, 1], aspect="auto", cmap=cmap, vmin=-0.5, vmax=6.5, interpolation="nearest")
    a.set_title(t, fontsize=10.5); a.set_xlabel("R  (strength; right wall height V)")
w = np.linspace(0.002, 0.999, 600)
for n in range(1, 7):
    Rn = ((n - 0.5) * math.pi - np.arcsin(w)) / w
    ax[0].plot(Rn, w, color="white", lw=0.9, ls="--")
ax[0].set_xlim(0, 16); ax[0].set_ylim(0, 1)
C = np.zeros((64, 64))
for (i, j), s in Ps.items():
    c = Cs[(i, j)]
    C[j, i] = 0 if (s == c == "COUNTED") else 1 if (s == "COUNTED") else 2 if (c == "COUNTED") else 3
ccol = ["#d9d9d9", "#3aa35b", "#e08a1e", undec]
ax[2].imshow(C, origin="lower", extent=[0, 16, 0, 1], aspect="auto", cmap=ListedColormap(ccol), vmin=-0.5, vmax=3.5, interpolation="nearest")
ax[2].set_title("(c) Main: the two bundles compared", fontsize=10.5); ax[2].set_xlabel("R  (strength; right wall height V)")
for a in ax: a.axhline(0.5, color="k", lw=0.5, ls=":")
ax[0].set_ylabel("w = √(V_left / V)")
h1 = [mpatches.Patch(color=ncol[k], label=f"N = {k}") for k in range(6)] + [mpatches.Patch(color=undec, label="undecided")]
h2 = [mpatches.Patch(color=ccol[0], label="same N in both"), mpatches.Patch(color=ccol[1], label="primary only"), mpatches.Patch(color=undec, label="undecided in both")]
fig.legend(handles=h1, loc="lower left", bbox_to_anchor=(0.06, 0.0), ncol=7, fontsize=9, frameon=False)
fig.legend(handles=h2, loc="lower right", bbox_to_anchor=(0.98, 0.0), ncol=3, fontsize=9, frameon=False)
fig.subplots_adjust(left=0.05, right=0.99, bottom=0.2, wspace=0.06)
fig.savefig(out, dpi=150)
