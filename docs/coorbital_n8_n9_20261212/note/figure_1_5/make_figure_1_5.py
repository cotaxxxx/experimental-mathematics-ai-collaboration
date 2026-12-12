"""Figure of GeoEnclosure Experiment 1-5: decisions against N for the coorbital series.

All numbers are copied from the published notes 1-1 to 1-4 (no new computation).
Usage: python3 make_figure_1_5.py   (writes figure_1_5_{ja,en}.{svg,png} next to this file)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
CAP = 524_288  # decision cap of the primary bundle (both versions)

# (N, decisions, finished?) ; None = no count (out of memory)
NAIVE = [(4, 2_396, True), (6, 139_715, True), (7, CAP, False), (8, CAP, False), (9, CAP, False)]
GEO = [(4, 253, True), (6, 1_890, True), (7, 6_765, True), (8, 12_750, True), (9, 6_207, True)]
GAP = [(4, 2_049, True), (6, 258_505, True), (7, 18_270_811, False), (8, 11_141_435, True)]
ANGLE = [(4, 1_059, True), (6, 85_137, True), (7, 10_353_213, True), (8, 2_756_061, True), (9, 6_978_421, True)]

COL = {"naive": "#257de0", "geo": "#f47230", "gap": "#00b894", "angle": "#f2a600"}
MARK = {"naive": "o", "geo": "s", "gap": "^", "angle": "D"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
# Segments drawn solid: no untreated N in between and no change of the main search method or range.
# 4-6 skips N = 5, 7-8 switches to candidate-free, 8-9 changes range and gap bound.
SOLID = {(6, 7)}

LABELS = {
    "ja": dict(
        font="Noto Sans CJK JP",
        naive="正の束・素朴版", geo="正の束・GeoEnclosure 版",
        gap="検算の束・隙間の実装", angle="検算の束・角度の実装",
        cap="正の束の上限 524,288", xlab="衛星の数 N", ylab="判定の回数（対数）",
        theorem="鏡映対称の定理の支え（N ≤ 8）", nocand="候補なし（N ≥ 8）",
        unfinished="白抜き＝上限・停止で未了\n破線＝未実施の N をまたぐ区間、または探索の方式・範囲が変わる区間", oom="メモリの壁（26 GiB で停止）\n判定の回数なし。× の高さは値ではない",
        no5="N = 5 は扱っていない",
        zsym="N = 9 の GeoEnclosure 版は\n鏡映対称な解 Z_sym だけ",
        title="共軌道衛星の系列：設定を変えた版と検算の、判定の回数",
    ),
    "en": dict(
        font="DejaVu Sans",
        naive="primary, naive version", geo="primary, GeoEnclosure version",
        gap="check, gap implementation", angle="check, angle implementation",
        cap="primary cap 524,288", xlab="number of satellites N", ylab="decisions (log scale)",
        theorem="supported by the reflection-symmetry theorem (N ≤ 8)", nocand="candidate-free (N ≥ 8)",
        unfinished="hollow = stopped at cap or limit, unfinished\ndashed = spans an untreated N, or the search method or range changes", oom="memory wall (stopped at 26 GiB)\nno decision count; height of × is not a value",
        no5="N = 5 not treated",
        zsym="for N = 9 the GeoEnclosure version\ncovers only symmetric solutions Z_sym",
        title="Coorbital series: decisions of the two setups and of the check",
    ),
}


LABEL_OFFSET = {"naive": (10, 11), "geo": (10, 0), "gap": (0, 16), "angle": (10, 0)}
LABEL_HA = {"naive": "left", "geo": "left", "gap": "center", "angle": "left"}


def series(ax, key, data, label):
    xs = [n for n, v, _ in data]
    ys = [v for _, v, _ in data]
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        solid = (x0, x1) in SOLID
        ax.plot([x0, x1], [y0, y1], color=COL[key], lw=2, zorder=3,
                ls="-" if solid else (0, (5, 3)))
    for n, v, done in data:
        ax.plot([n], [v], marker=MARK[key], ms=9, zorder=4,
                mfc=COL[key] if done else "white", mec=COL[key], mew=2)
    n, v, _ = data[-1]
    ax.annotate(label, (n, v), xytext=LABEL_OFFSET[key], textcoords="offset points",
                ha=LABEL_HA[key], va="center", fontsize=9, color=TEXT,
                bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))


def make(lang):
    L = LABELS[lang]
    plt.rcParams["font.family"] = L["font"]
    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_yscale("log")
    ax.set_xlim(3.6, 11.4)
    ax.set_ylim(1e2, 1e9)
    ax.set_xticks([4, 5, 6, 7, 8, 9])
    ax.grid(axis="y", color=GRID, lw=0.8, zorder=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(TEXT2)
    ax.tick_params(colors=TEXT2)

    ax.axvspan(3.6, 8.5, color="#f4f4f4", zorder=0)
    ax.text(3.7, 5e8, L["theorem"], fontsize=9, color=TEXT2, va="center")
    ax.axvline(8.5, color=TEXT2, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.axvline(7.5, color=GRID, lw=1, zorder=1)
    ax.text(8.45, 1.35e2, L["nocand"], fontsize=8.5, color=TEXT2, va="bottom", ha="right")
    ax.text(5, 1.35e2, L["no5"], fontsize=8.5, color=TEXT2, ha="center")
    ax.axhline(CAP, color=TEXT2, lw=1, ls=(0, (2, 2)), zorder=1)
    ax.text(3.7, CAP * 1.25, L["cap"], fontsize=9, color=TEXT2)

    series(ax, "naive", NAIVE, L["naive"])
    series(ax, "geo", GEO, L["geo"])
    series(ax, "gap", GAP, L["gap"])
    series(ax, "angle", ANGLE, L["angle"])

    ax.plot([9], [4.0e7], marker="x", ms=11, mew=2.5, color=COL["gap"], zorder=4)
    ax.annotate(L["oom"], (9, 4.0e7), xytext=(10, 0), textcoords="offset points",
                va="center", fontsize=9, color=TEXT)
    ax.annotate(L["zsym"], (9, 6_207), xytext=(14, -26), textcoords="offset points",
                ha="left", va="top", fontsize=8.5, color=TEXT2)
    ax.text(3.7, 2.4e8, L["unfinished"], fontsize=9, color=TEXT2, va="top", linespacing=1.5)

    ax.set_xlabel(L["xlab"], color=TEXT)
    ax.set_ylabel(L["ylab"], color=TEXT)
    ax.set_title(L["title"], color=TEXT, fontsize=12, loc="left")
    fig.tight_layout()
    for ext in ("svg", "png"):
        fig.savefig(HERE / f"figure_1_5_{lang}.{ext}", dpi=200 if ext == "png" else None,
                    metadata={"Date": None} if ext == "svg" else None)
    plt.close(fig)


if __name__ == "__main__":
    for lang in ("ja", "en"):
        make(lang)
