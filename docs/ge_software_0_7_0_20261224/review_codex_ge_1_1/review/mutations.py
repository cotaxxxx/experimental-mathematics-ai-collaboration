"""Introduce faults only in fresh disposable copies, run the 106 self-tests and the supplied search."""

import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
changes = [
    ("group sign", "matrix", "c += S[m][i] * S[k][j]", "c -= S[m][i] * S[k][j]"),
    ("strict positive", "matrix", "return self.margin > 0", "return self.margin >= 0"),
    (
        "drop later columns",
        "matrix",
        "for j in range(i):\n            size =",
        "for j in range(min(i, 1)):\n            size =",
    ),
    (
        "break downward rounding",
        "enclose",
        'a // b if direction == "down"',
        '-(-a // b) if direction == "down"',
    ),
    (
        "no coarsening of positive point",
        "enclose",
        'return interval(significant(lo, bits, "down"), significant(hi, bits, "up"))',
        'return x if lo == hi and lo > 0 else interval(significant(lo, bits, "down"), significant(hi, bits, "up"))',
    ),
    (
        "swap decimals endpoints",
        "enclose",
        'return decimal(lo, places, "down"), decimal(hi, places, "up")',
        'return decimal(hi, places, "down"), decimal(lo, places, "up")',
    ),
    ("ignore all", "check", "selected = None\n", "selected = set()\n"),
    ("omit replay of covers", "check", "ledger.check_cover(h, leaf)", "pass"),
    ("skip CLI backend", "check", "backend=args.backend)", "backend=None)"),
    (
        "reverse division",
        "expr",
        'return _node("div", other, self)',
        'return _node("div", self, other)',
    ),
    (
        "reverse multiplication",
        "expr",
        'return _node("mul", self, other)',
        'return _node("mul", other, self)',
    ),
    (
        "loose range check",
        "expr",
        'require(fraction(low) <= fraction(high), "reversed range")',
        "pass",
    ),
]
stats = Counter()


def run(root, args):
    return subprocess.run(
        [sys.executable, "-I", "-S", "review/offline.py", str(root), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=90,
    )


for i, (name, mod, orig, repl) in enumerate(changes, 1):
    with tempfile.TemporaryDirectory(dir="isolated") as d:
        work = Path(d) / "mutant"
        shutil.copytree("v110", work)
        p = work / "geoenclosure" / (mod + ".py")
        src = p.read_text()
        assert src.count(orig) == 1, (orig, src.count(orig))
        p.write_text(src.replace(orig, repl))
        r = run(work, ["-m", "geoenclosure.selftest", "--backend", "stdlib"])
        assert "Ran 106 tests" in r.stdout, r.stdout[-800:]
        hit = re.findall(r"^(?:FAIL|ERROR): (\w+)", r.stdout, re.M)
        summary = "miss" if r.returncode == 0 else "hit"
        stats[summary] += 1
        extra = "NA"
        if mod in ("matrix", "enclose"):
            f = run(work, ["fuzz_ge_1_1_0.py", "stdlib", "20261224", "180"])
            assert "TOTAL VIOLATIONS+ERRORS" in f.stdout
            extra = "hit" if f.returncode else "miss"
            stats["fuzz_" + extra] += 1
        if summary == "miss":
            target = run(work, ["review/regression.py"])
            assert target.returncode != 0 and "AssertionError" in target.stdout, target.stdout
            print(
                "extra check for mutant",
                i,
                "detected by",
                [ln.strip() for ln in target.stdout.splitlines() if "in check_" in ln],
            )
        print(
            i,
            name,
            "suite:",
            summary,
            "fuzz:",
            extra,
            "failures:",
            ",".join(sorted(set(hit))),
            flush=True,
        )
print(dict(stats))
