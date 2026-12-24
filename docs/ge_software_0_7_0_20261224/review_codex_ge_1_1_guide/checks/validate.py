"""Pinned examples and diagnostic checks for the Japanese guide, December 2026.

python -I -S validate.py /path/to/guide.md /path/to/geoenclosure-1.1.0.zip
Only the four reviewed Python examples are run. No AI prompts are executed.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from fractions import Fraction as Q
from itertools import pairwise
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
guide, package = (Path(s).resolve() for s in sys.argv[1:])


def digest(data):
    return hashlib.sha256(data).hexdigest()


assert (
    digest(guide.read_bytes())
    == "0765537654f22499bad575f0bc5d2d072b60c964c812dd4677652f6ede3f95d2"
)
assert (
    digest(package.read_bytes())
    == "36f9244589fe8f142aa7dab48f05539364b6072b8a6b31335dde5a8252d580f9"
)
print("python", sys.version.split()[0], sys.platform)
print("guide", digest(guide.read_bytes()))
print("package", digest(package.read_bytes()))
source = guide.read_text(encoding="utf-8")
examples = re.findall(r"^```python\n(.*?)^```$", source, re.DOTALL | re.MULTILINE)
expected = re.findall(r"^```text\n(.*?)^```$", source, re.DOTALL | re.MULTILINE)
assert len(examples) == 4 and len(expected) == 5


def execute(*args, exit_status=0):
    env = {
        "PYTHONPATH": str(package),
        "PATH": os.defpath,
        "PYTHONUTF8": "1",
        "HOME": str(home),
        "TMPDIR": str(home),
        "LC_ALL": "C.UTF-8",
    }
    run = subprocess.run(
        [sys.executable, "-B", "-S", *args],
        env=env,
        check=False,
        cwd=home,
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=90,
    )
    assert run.returncode == exit_status, (
        args,
        run.returncode,
        run.stdout[-500:],
        run.stderr[-500:],
    )
    return run


def cli(*args, rc=0):
    case = execute("-m", "geoenclosure.check", *args, exit_status=rc)
    print("check", *args, "->", case.returncode)
    if case.returncode:
        print(case.stderr.strip().splitlines()[-1])
    return case.stdout


def table(data):
    raw = data.splitlines()
    assert len(raw) == 9
    cells = []
    for line in raw[1:]:
        leaf = json.loads(line)
        lo, hi = map(Q, leaf["box"][0])
        D_lo, D_hi = map(Q, leaf["observed"][0])
        assert (D_lo, D_hi) == (lo**2 - 4, hi**2 - 4)
        label = "0" if D_hi < 0 else "2" if D_lo > 0 else "U"
        assert {"0": "NO_SOLUTION", "2": "DECIDED", "U": "UNDECIDED"}[label] == leaf["decision"]
        if label == "2":
            assert leaf["label"] == "roots=2"
        print("cell", lo, hi, "D", D_lo, D_hi, "label", label)
        cells.append((lo, hi, label))
    assert cells[0][0] == 0 and cells[-1][1] == 4
    assert all(right == next_left for (_, right, _), (next_left, _, _) in pairwise(cells))
    return cells


def compare(cells):
    # The fine grid is a worked example for the comparison method.
    # Its labels come directly from the quadratic discriminant on 0 <= b <= 4.
    totals = Counter()
    points = Counter()
    for i in range(32):
        u, v = Q(i, 8), Q(i + 1, 8)
        matches = [label for a, b, label in cells if a <= u and v <= b]
        assert len(matches) == 1
        B = matches[0]
        C = "0" if v < 2 else "2" if u > 2 else "U"
        key = (
            "both-U"
            if C == B == "U"
            else "B-only-U"
            if B == "U"
            else "C-only-U"
            if C == "U"
            else "agree"
            if B == C
            else "disagree"
        )
        totals[key] += (v - u) / 4
        points[key] += 1
    assert totals == {"agree": Q(7, 8), "B-only-U": Q(1, 16), "both-U": Q(1, 16)}
    print("comparison by length, no exclusions; 32 subintervals")
    for k in ["agree", "disagree", "B-only-U", "C-only-U", "both-U"]:
        print(k, points[k], totals[k])
    print("B at 7/4 (two adjacent closed cells)", [c for a, b, c in cells if a <= Q(7, 4) <= b])
    print("B at 2 (two adjacent closed cells)", [c for a, b, c in cells if a <= 2 <= b])


supplement = """
from geoenclosure import enclose as en, roots1d
from geoenclosure.read import sign
with en.precision(128,backend="stdlib"):
    for a,b in [(-1,0),(0,1),(0,0)]:
        print("sign",a,b,sign(en.interval(a,b)).value)
    print("rounded -1/3",en.decimals(en.point("-1/3"),2))
    p=lambda x: en.horner([0,"1/2",1],x)
    dp=lambda x: en.horner(["1/2",2],x)
    for a,b in [(0,1),(-1,1)]:
        r=roots1d.isolate(a,b,p,dp,max_depth=12,max_evals=2000)
        print("x*(x+1/2)",a,b,"complete",r.complete,"reason",r.reason,"windows",len(r.windows))
        if a==0:
            assert not r.complete
        else:
            assert r.complete and len(r.windows)==2
"""
header_test = """
from itertools import pairwise
from pathlib import Path
from dataclasses import replace
pre=ledger.header_bytes(header)
def first_line(path):
    with Path(path,"ledger.jsonl").open("rb") as f:
        return f.readline()
assert first_line("result")==pre
print("first line incl LF matches planned header",True)
header=replace(header,precision_bits=64)
cover.run(header,classify,out="other-precision")
print("other-precision matches 128-bit plan",first_line("other-precision")==pre)
assert first_line("other-precision")!=pre
"""
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    st = execute("-m", "geoenclosure.selftest", "--backend", "stdlib")
    result = st.stdout + st.stderr
    assert "FAILURES 0" in result and "Ran 106 tests" in result
    print("self-test 106, FAILURES 0")
    for idx, (example, k) in enumerate(zip(examples, [0, 1, 3, 4]), 1):
        run = execute("-c", example)
        assert run.stdout == expected[k], (idx, run.stdout, expected[k])
        print("example", idx, "stdout OK")
        print(run.stdout, end="")
        if run.stderr:
            print(run.stderr.strip())
    raw = (home / "result/ledger.jsonl").read_bytes()
    out = cli("result")
    print(out, end="")
    assert out == cli("result", "--leaves", "all", "--backend", "stdlib")
    template = expected[2].replace("ledger_sha256: …", "ledger_sha256: " + digest(raw))
    differences = [
        (x, y) for x, y in zip(template.splitlines(), out.splitlines(), strict=True) if x != y
    ]
    print("guide vs earlier ZIP", differences)
    assert differences == [("claimed leaves with a recomputed cover: 0", "covers recomputed: 0")]
    cli(rc=2)
    cli("result/ledger.jsonl", rc=1)
    cli("result", "--leaves", "all", "--backend", "arb", rc=1)
    rerun = execute("-c", examples[1], exit_status=1)
    assert "FileExistsError" in rerun.stderr
    print("reusing result", rerun.stderr.strip().splitlines()[-1].replace(str(home), "[tmp]"))
    assert (home / "result/ledger.jsonl").read_bytes() == raw
    print(execute("-c", supplement).stdout, end="")
    print(execute("-c", examples[1].split("summary = cover.run")[0] + header_test).stdout, end="")
    other = cli("other-precision", "--leaves", "all", "--backend", "stdlib")
    assert "64 bits" in other and "\nPASS\n" in other
    print("64-bit run passed independently of 128-bit plan")
    compare(table(raw))
print("All observations reproduced on the earlier ZIP.")
