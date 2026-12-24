"""Run the reviewed guide snippets and command-line checks using the offline helper.
Use only with the exact reviewed Guide. Does not change the input archive."""

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
guide = Path("GeoEnclosure_software_1.1_Guide_JA.md")
assert (
    hashlib.sha256(guide.read_bytes()).hexdigest()
    == "61d54ac75a43e1640077889920b4055d0a47874bfb98c49333770ed5d0cc77b6"
)
lines = guide.read_text().splitlines()
base = Path.cwd()


def command(p, *a):
    r = subprocess.run(
        [
            sys.executable,
            "-I",
            "-S",
            str(base / "review/offline.py"),
            str(base / "geoenclosure-1.1.0.zip"),
            *a,
        ],
        cwd=p,
        capture_output=True,
        text=True,
        timeout=15,
    )
    print("case", a, "exit", r.returncode)
    if r.stdout:
        print(r.stdout.strip())
    if r.stderr:
        print("stderr", r.stderr.strip().replace(str(base), "[base]"))
    return r


with tempfile.TemporaryDirectory(dir="isolated") as p:
    for a, b, v, w in [
        (45, 53, 57, 59),
        (73, 104, 108, 109),
        (151, 157, 161, 161),
        (169, 175, 179, 180),
    ]:
        snippet = "\n".join(lines[a - 1 : b]) + "\n"
        path = Path(p) / "example.py"
        path.write_text(snippet)
        r = command(p, "example.py")
        assert r.returncode == 0 and r.stdout.strip() == "\n".join(lines[v - 1 : w]), (v, w)
    r = command(p, "-m", "geoenclosure.check", "result")
    expected = "\n".join(lines[130:139]).replace(
        "ledger_sha256: …",
        "ledger_sha256: "
        + hashlib.sha256((Path(p) / "result/ledger.jsonl").read_bytes()).hexdigest(),
    )
    assert r.returncode == 0 and r.stdout.strip() == expected
    for flags, code in [
        (("result", "--leaves", "none"), 0),
        (("result", "--backend", "arb"), 1),
        (("result", "--leaves", "other"), 2),
        (("missing",), 1),
    ]:
        r = command(p, "-m", "geoenclosure.check", *flags)
        assert r.returncode == code and ("Traceback" not in r.stderr)
    r = command(p, "-m", "geoenclosure.check", str(base / "isolated/r312/big_1.1.0"))
    print("traceback seen for precision integer", "Traceback" in r.stderr)
    r = command(p, str(base / "fuzz_ge_1_1_0.py"), "stdlib", "20261224", "0")
    print("no trials returns", r.returncode)
