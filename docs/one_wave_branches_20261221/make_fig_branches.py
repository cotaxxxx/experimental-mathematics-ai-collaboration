import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

for f in fm.findSystemFonts():
    if "NotoSansCJK-Regular" in f:
        fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK JP"
plt.rcParams["svg.fonttype"] = "none"

INK, INK2, GRID, AXIS, SERIES = "#0b0b0b", "#555555", "#e7e7e7", "#c2c2c2", "#257de0"
# Decided ranges from the ledger (Dig, 2026-12-21, arb = stdlib).
ranges = [(1, 0.125, 41.3685235977), (3, 41.3704757690, 120.3543515205),
          (5, 120.3553276062, 238.7964901924), (7, 238.7984423637, 256.0)]
folds = [41.369372641882, 120.354877579055, 238.797644513434]

fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=300)
for n, a, b in ranges:
    ax.plot([a, b], [n, n], color=SERIES, lw=2, solid_capstyle="round")
    ax.text((a + b) / 2, n + 0.35, f"{n} 個", ha="center", va="bottom", color=INK, fontsize=9)
for k, q in enumerate(folds, 1):
    ax.vlines(q, 0, 8.0, color="#878787", lw=0.8, linestyles=(0, (3, 3)), zorder=0)
    ax.text(q, 8.25, rf"$q_{k}$ ≈ {q:.3f}", ha="center", va="bottom", color=INK2, fontsize=8)
ax.set_xlim(0, 260)
ax.set_ylim(0, 8.9)
ax.set_yticks([1, 3, 5, 7])
ax.set_xticks([0, 64, 128, 192, 256])
ax.set_xlabel("q = |p| / (mc)", color=INK, fontsize=9)
ax.set_ylabel("解の個数", color=INK, fontsize=9)
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(AXIS)
ax.tick_params(colors=INK2, labelsize=8)
fig.text(0.01, 0.01, "実線：保証つきで確定した区間（q の全長の 99.998%）。破線：折り目。そのまわりの幅 0.002 以下の帯だけが未決。",
         color=INK2, fontsize=7, ha="left", va="bottom")
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig("fig_C1_one_wave_branches.png", dpi=300)
fig.savefig("fig_C1_one_wave_branches.svg")
