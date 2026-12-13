import os
import shutil
import subprocess
import sys
from fractions import Fraction

# Ensure the ZIP package is on sys.path (stdlib backend, no external deps)
ZIP_NAME = "geoenclosure-0.2.0(2).zip"
sys.path.insert(0, os.path.abspath(ZIP_NAME))

from geoenclosure import box, check, cover, enclose as en, krawczyk as k, ledger, read


def run_selftest():
    print("=" * 60)
    print("STEP 0: Running package self-test (backend=stdlib)")
    print("=" * 60)
    env = os.environ.copy()
    env["PYTHONPATH"] = os.path.abspath(ZIP_NAME)
    proc = subprocess.run(
        [sys.executable, "-S", "-m", "geoenclosure.selftest", "--backend", "stdlib"],
        env=env,
        capture_output=True,
        text=True,
    )
    print(proc.stdout)
    if proc.stderr:
        print("STDERR:", proc.stderr)
    print("Self-test exit code:", proc.returncode)
    if proc.returncode != 0:
        raise RuntimeError("Self-test failed!")


def widest_axis(tile: box.Box) -> int:
    widths = [hi - lo for lo, hi in tile.bounds]
    best = 0
    for i in range(1, len(widths)):
        if widths[i] > widths[best]:
            best = i
    return best


def run_single_task(task_id: str, header: ledger.Header, classify, out_dir: str):
    print("\n" + "=" * 60)
    print(f"{task_id}: {header.problem.name}")
    print("=" * 60)

    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)

    # Write header before computing
    header_file = f"{task_id}_header.jsonl"
    with open(header_file, "wb") as f:
        f.write(ledger.header_bytes(header))
    print(f"Wrote pre-computation header to {header_file}")

    # Run cover
    summary = cover.run(header, classify, out=out_dir)

    # Count leaves and verify with full replay of all leaves
    total_leaves = summary.total.leaves
    leaf_indices = list(range(total_leaves))
    report = check.verify(out_dir, leaves=leaf_indices, backend=header.domain.backend)

    # Copy ledger.jsonl and CLAIMS.md to CWD with task prefix
    shutil.copyfile(os.path.join(out_dir, "ledger.jsonl"), f"{task_id}_ledger.jsonl")
    shutil.copyfile(os.path.join(out_dir, "CLAIMS.md"), f"{task_id}_CLAIMS.md")

    print(f"Calls used: {summary.calls} / {summary.budget}")
    print(f"Claimed:   leaves={summary.claimed.leaves} ({summary.claimed.leaf_fraction}), "
          f"vol={summary.claimed.volume} ({summary.claimed.volume_fraction})")
    print(f"Excluded:  leaves={summary.excluded.leaves} ({summary.excluded.leaf_fraction}), "
          f"vol={summary.excluded.volume} ({summary.excluded.volume_fraction})")
    print(f"Undecided: leaves={summary.undecided.leaves} ({summary.undecided.leaf_fraction}), "
          f"vol={summary.undecided.volume} ({summary.undecided.volume_fraction})")
    print("Breakdown:")
    for key, totals in summary.breakdown.items():
        print(f"  {key}: leaves={totals.leaves}, vol={totals.volume} ({totals.volume_fraction})")

    # Verify replay summary
    replay_counts = {}
    for idx, res in report.replay.items():
        replay_counts[res] = replay_counts.get(res, 0) + 1
    print(f"Checker verification PASSED. Tiling: leaves={report.tiling.leaves}, "
          f"splits={report.tiling.splits}, volume={report.tiling.volume}")
    print(f"Replay results across all {len(leaf_indices)} leaves: {replay_counts}")

    print("\n--- CLAIMS.md ---")
    with open(os.path.join(out_dir, "CLAIMS.md"), "r", encoding="utf-8") as f:
        print(f.read().rstrip())


def main():
    run_selftest()

    # ------------------------------------------------------------------
    # Task 1: x^2 + y^2 = 4, xy = 1 in [-3, 3] x [-3, 3]
    # ------------------------------------------------------------------
    header1 = ledger.Header(
        problem=ledger.Problem(
            name="Task 1: x^2 + y^2 = 4, xy = 1",
            axes=["x", "y"],
            formula="F1(x,y) = x^2 + y^2 - 4, F2(x,y) = xy - 1",
            probes=[
                ["sub", ["add", ["sq", ["axis", 0]], ["sq", ["axis", 1]]], ["q", "4"]],
                ["sub", ["mul", ["axis", 0], ["axis", 1]], ["q", "1"]],
            ],
        ),
        domain=box.Box([(-3, 3), (-3, 3)], backend="stdlib"),
        claim="Count the solutions of x^2 + y^2 = 4, xy = 1 in [-3, 3] x [-3, 3].",
        excluded="なし",
        conventions=ledger.Conventions(
            boundaries="Closed box [-3, 3] x [-3, 3]. Krawczyk UNIQUE_ROOT certifies a unique root strictly in the interior of a leaf, so certified roots cannot lie on shared faces.",
            singularities="Jacobian determinant is 2(x^2 - y^2); non-singular at all roots of this system.",
        ),
        budget=5000,
        limits="Max box width threshold 1/1024 per axis (depth limit); no inner subsearch.",
        precision_bits=128,
    )

    def F1(z):
        x, y = z
        return (en.sq(x) + en.sq(y) - en.point(4), x * y - en.point(1))

    def J1(z):
        x, y = z
        two = en.point(2)
        return ((two * x, two * y), (y, x))

    def classify1(tile: box.Box):
        z = en.from_box(tile)
        fvals = F1(z)
        for fv in fvals:
            s = read.sign(fv)
            if s in (read.Sign.POS, read.Sign.NEG):
                return cover.NO_SOLUTION
        res = k.test(tile, F1, J1)
        if res.status == k.KStatus.NO_ROOT:
            return cover.NO_SOLUTION
        if res.status == k.KStatus.UNIQUE_ROOT:
            return cover.DECIDED("roots=1")
        ax = widest_axis(tile)
        lo, hi = tile.bounds[ax]
        if hi - lo <= Fraction(1, 1024):
            return cover.UNDECIDED("DEPTH")
        return cover.SPLIT(ax)

    run_single_task("task1", header1, classify1, "out_task1")

    # ------------------------------------------------------------------
    # Task 2: x^2 + y^2 = 2, xy = 1 in [-2, 2] x [-2, 2]
    # ------------------------------------------------------------------
    header2 = ledger.Header(
        problem=ledger.Problem(
            name="Task 2: x^2 + y^2 = 2, xy = 1",
            axes=["x", "y"],
            formula="F1(x,y) = x^2 + y^2 - 2, F2(x,y) = xy - 1",
            probes=[
                ["sub", ["add", ["sq", ["axis", 0]], ["sq", ["axis", 1]]], ["q", "2"]],
                ["sub", ["mul", ["axis", 0], ["axis", 1]], ["q", "1"]],
            ],
        ),
        domain=box.Box([(-2, 2), (-2, 2)], backend="stdlib"),
        claim="Count the solutions of x^2 + y^2 = 2, xy = 1 in [-2, 2] x [-2, 2].",
        excluded="なし",
        conventions=ledger.Conventions(
            boundaries="Closed box [-2, 2] x [-2, 2]. Shared faces are enclosed by both adjacent tiles; Krawczyk UNIQUE_ROOT only certifies interior roots.",
            singularities="Jacobian determinant 2(x^2 - y^2) vanishes on x = +-y, including the tangent intersections at (1, 1) and (-1, -1). Boxes reaching the width limit with singular Jacobian are marked UNDECIDED(SINGULARITY).",
        ),
        budget=5000,
        limits="Max box width threshold 1/64 per axis (depth limit); no inner subsearch.",
        precision_bits=128,
    )

    def F2(z):
        x, y = z
        return (en.sq(x) + en.sq(y) - en.point(2), x * y - en.point(1))

    def J2(z):
        x, y = z
        two = en.point(2)
        return ((two * x, two * y), (y, x))

    def classify2(tile: box.Box):
        z = en.from_box(tile)
        fvals = F2(z)
        for fv in fvals:
            s = read.sign(fv)
            if s in (read.Sign.POS, read.Sign.NEG):
                return cover.NO_SOLUTION
        res = k.test(tile, F2, J2)
        if res.status == k.KStatus.NO_ROOT:
            return cover.NO_SOLUTION
        if res.status == k.KStatus.UNIQUE_ROOT:
            return cover.DECIDED("roots=1")
        ax = widest_axis(tile)
        lo, hi = tile.bounds[ax]
        if hi - lo <= Fraction(1, 64):
            detJ = en.point(2) * (en.sq(z[0]) - en.sq(z[1]))
            if read.sign(detJ) in (read.Sign.CONTAINS_ZERO, read.Sign.EXACT_ZERO):
                return cover.UNDECIDED("SINGULARITY")
            return cover.UNDECIDED("KRAWCZYK")
        return cover.SPLIT(ax)

    run_single_task("task2", header2, classify2, "out_task2")

    # ------------------------------------------------------------------
    # Task 3: e^x = 3x in [0, 3]
    # ------------------------------------------------------------------
    header3 = ledger.Header(
        problem=ledger.Problem(
            name="Task 3: e^x = 3x",
            axes=["x"],
            formula="F(x) = exp(x) - 3x",
            probes=[
                ["sub", ["exp", ["axis", 0]], ["mul", ["q", "3"], ["axis", 0]]],
            ],
        ),
        domain=box.Box([(0, 3)], backend="stdlib"),
        claim="Count the solutions of e^x = 3x in [0, 3].",
        excluded="なし",
        conventions=ledger.Conventions(
            boundaries="Closed interval [0, 3]. Krawczyk UNIQUE_ROOT certifies a unique root strictly in the interior of a leaf, so certified roots cannot lie on shared endpoints.",
            singularities="F'(x) = exp(x) - 3 vanishes at x = ln(3), where F(ln(3)) < 0; roots are non-singular.",
        ),
        budget=500,
        limits="Max interval width threshold 1/1024 (depth limit); no inner subsearch.",
        precision_bits=128,
    )

    def F3(z):
        x = z[0]
        return (en.exp(x) - en.point(3) * x,)

    def J3(z):
        x = z[0]
        return ((en.exp(x) - en.point(3),),)

    def classify3(tile: box.Box):
        z = en.from_box(tile)
        fv = F3(z)[0]
        s = read.sign(fv)
        if s in (read.Sign.POS, read.Sign.NEG):
            return cover.NO_SOLUTION
        res = k.test(tile, F3, J3)
        if res.status == k.KStatus.NO_ROOT:
            return cover.NO_SOLUTION
        if res.status == k.KStatus.UNIQUE_ROOT:
            return cover.DECIDED("roots=1")
        lo, hi = tile.bounds[0]
        if hi - lo <= Fraction(1, 1024):
            return cover.UNDECIDED("DEPTH")
        return cover.SPLIT(0)

    run_single_task("task3", header3, classify3, "out_task3")


if __name__ == "__main__":
    main()
