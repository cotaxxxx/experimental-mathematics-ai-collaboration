import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "geoenclosure-0.3.2.zip")

from geoenclosure import box, check, cover, enclose as en, krawczyk as k, ledger
from geoenclosure.read import Sign, sign

MAX_DEPTH = 20


def depth(domain: box.Box, tile: box.Box) -> int:
    level = 0
    for (a, b), (lo, hi) in zip(domain.bounds, tile.bounds, strict=True):
        ratio = (b - a) / (hi - lo)
        n = int(ratio)
        if n < 1 or ratio != n or n & (n - 1):
            raise ValueError("Expected a power-of-two width ratio")
        level += n.bit_length() - 1
    return level


header = ledger.Header(
    problem=ledger.Problem(
        name="Solutions of sin(x) = x/3 on [-3, 4]",
        axes=["x"],
        formula="F(x) = sin(x) - x/3 (x in radians), F'(x) = cos(x) - 1/3",
        probes=[
            ["sub", ["sin", ["axis", 0]], ["div", ["axis", 0], ["q", "3"]]],
            ["sub", ["cos", ["axis", 0]], ["q", "1/3"]],
        ],
    ),
    domain=box.Box([(-3, 4)], backend="stdlib"),
    claim="Count the real solutions of sin(x) = x/3 (x in radians) in the closed interval [-3, 4].",
    excluded="なし",
    conventions=ledger.Conventions(
        boundaries=(
            "Closed domain [-3, 4]. Assign roots=1 only when Krawczyk certifies a strictly "
            "interior unique root (KStatus.UNIQUE_ROOT); assign NO_SOLUTION only when "
            "interval enclosure of F(x) excludes 0 or Krawczyk returns KStatus.NO_ROOT."
        ),
        singularities=(
            "No singular roots expected; any leaf still unresolved at max_depth=20 "
            "is left UNDECIDED with reason DEPTH."
        ),
    ),
    budget=200,
    limits="max_depth=20 (outer bisection depth)",
    precision_bits=128,
)


def F(z):
    return (en.sin(z[0]) - z[0] / en.point(3),)


def J(z):
    return ((en.cos(z[0]) - en.point("1/3"),),)


def classify(tile: box.Box):
    x = en.interval(*tile.bounds[0])
    fx = F((x,))[0]
    if sign(fx) in (Sign.POS, Sign.NEG):
        return cover.NO_SOLUTION

    res = k.test(tile, F, J)
    if res.status == k.KStatus.UNIQUE_ROOT:
        return cover.DECIDED("roots=1")
    if res.status == k.KStatus.NO_ROOT:
        return cover.NO_SOLUTION

    if depth(header.domain, tile) >= MAX_DEPTH:
        return cover.UNDECIDED("DEPTH")
    return cover.SPLIT(0)


def main():
    # 1. Run package self-test first
    print("=== 1. Package Self-Test (stdlib) ===")
    selftest = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import runpy, sys; "
                "sys.path.insert(0, 'geoenclosure-0.3.2.zip'); "
                "sys.argv = ['geoenclosure.selftest', '--backend', 'stdlib']; "
                "runpy.run_module('geoenclosure.selftest', run_name='__main__')"
            ),
        ],
        capture_output=True,
        text=True,
    )
    print(selftest.stdout, end="")
    if selftest.stderr:
        print(selftest.stderr, end="")
    if selftest.returncode != 0:
        raise RuntimeError(f"Self-test failed with exit code {selftest.returncode}")

    # 2. Write header before computing
    print("\n=== 2. Write Ledger Header Before Computing ===")
    header_path = Path("header.jsonl")
    hbytes = ledger.header_bytes(header)
    header_path.write_bytes(hbytes)
    hsha = hashlib.sha256(hbytes).hexdigest()
    print(f"Wrote {header_path} ({len(hbytes)} bytes), sha256={hsha}")

    # 3. Run the cover
    print("\n=== 3. Run Cover ===")
    out_dir = Path("result")
    if out_dir.exists():
        shutil.rmtree(out_dir)
    if header_path.read_bytes() != ledger.header_bytes(header):
        raise ValueError("Registered header differs from planned run")

    summary = cover.run(header, classify, out=out_dir)
    print(f"Calls used: {summary.calls} / {summary.budget} ({100 * summary.calls / summary.budget:.2f}%)")
    print(f"Claimed:   leaves={summary.claimed.leaves}, volume={summary.claimed.volume} ({summary.claimed.volume_fraction})")
    print(f"Excluded:  leaves={summary.excluded.leaves}, volume={summary.excluded.volume} ({summary.excluded.volume_fraction})")
    print(f"Undecided: leaves={summary.undecided.leaves}, volume={summary.undecided.volume} ({summary.undecided.volume_fraction})")
    print(f"Total:     leaves={summary.total.leaves}, volume={summary.total.volume}")
    print(f"Ledger SHA-256: {summary.ledger_sha256}")

    # Count roots from summary.breakdown
    roots = 0
    for (decision, reason, label), group in summary.breakdown.items():
        print(f"  Breakdown: decision={decision}, reason={reason}, label={label}, leaves={group.leaves}, volume={group.volume}")
        if decision == "DECIDED":
            m = re.fullmatch(r"roots=([1-9][0-9]*)", label)
            if m is None:
                raise ValueError(f"Unexpected label: {label}")
            roots += int(m[1]) * group.leaves
    complete = summary.excluded.leaves == 0 and summary.undecided.leaves == 0
    print(("Total roots:" if complete else "Lower bound from counted leaves:"), roots)

    # 4. Check the ledger with the package's own checker (structure + full leaf replay)
    print("\n=== 4. Verify Ledger (check.verify) ===")
    all_leaves = list(range(summary.total.leaves))
    report = check.verify(out_dir, leaves=all_leaves, backend=header.backend)
    print(f"Verified {len(report.replay)} leaves on backend={header.backend}")
    for idx, statuses in report.replay.items():
        print(f"  leaf {idx}: {statuses}")

    # Copy outputs to working directory for export
    shutil.copyfile(out_dir / "ledger.jsonl", "ledger.jsonl")
    shutil.copyfile(out_dir / "CLAIMS.md", "CLAIMS.md")
    print("\nCopied result/ledger.jsonl and result/CLAIMS.md to working directory.")


if __name__ == "__main__":
    main()
