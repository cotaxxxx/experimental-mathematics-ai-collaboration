"""Cross-check new and old archives. Run first with v060 and then v110."""

import hashlib
import io
import json
import sys
import warnings
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from geoenclosure import __version__ as ver
from geoenclosure import box, check, cover, ledger
from geoenclosure import selftest as st

if not __debug__:
    raise RuntimeError("enable assertions")
print("version", ver, "Python", sys.version)
warnings.simplefilter("ignore", cover.LedgerWarning)
root = Path(sys.argv[1])
root.mkdir(exist_ok=True, parents=True)


def write(name, h, cl):
    path = root / (name + "_" + ver)
    cover.run(h, cl, out=path)
    return path


def get(p):
    return (p / "ledger.jsonl").read_bytes(), (p / "CLAIMS.md").read_bytes()


def digest(d):
    return hashlib.sha256(d).hexdigest().encode()


def make(directory, raw, claims):
    directory.mkdir(exist_ok=True)
    (directory / "ledger.jsonl").write_bytes(raw)
    (directory / "CLAIMS.md").write_bytes(claims)
    return directory


def call(p, *args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        try:
            rc = check.main([str(p), *args])
        except SystemExit as stop:
            rc = stop.code
    return rc, out.getvalue(), err.getvalue()


def show(p, *args):
    rc, out, err = call(p, *args)
    print("CLI", p.name, *args, rc, out.strip(), err.strip(), sep="\n")
    return rc


def scan_h(k=1, counts=False):
    scans = [
        ledger.Scan("s" + str(i), "positive on [1,2]", ("var",), start=("q", "1"), end=("q", "2"))
        for i in range(k)
    ]
    rule = (
        ledger.Rule("NO_SOLUTION", None, [], [(0, 0)])
        if counts
        else ledger.Rule("NO_SOLUTION", None, [(0, "POS")])
    )
    return ledger.Header(
        problem=ledger.Problem("example", ["x"], "u", [("axis", 0)], rules=[rule], scans=scans),
        domain=box.Box([(1, 2)], backend="stdlib"),
        claim="zero count",
        excluded="なし",
        conventions=ledger.Conventions("closed", "none"),
        budget=1,
        limits="none",
        format=ledger.FORMAT5,
    )


def replay(path, count):
    if ver == "1.1.0":
        r = check.verify(path, leaves="all")
        assert r == check.verify(path, leaves=range(count))
        return r
    return check.verify(path, leaves=range(count))


old = "0.6.0"
t = st.Tests()
t.backend = "stdlib"
v5 = t._v5()
paths = {}
for i, h, f in [
    (3, st._example("stdlib"), st._classify),
    (4, t._v4(), t._classify_v4),
    (5, v5, t._rings(v5)),
]:
    p = paths[i] = write(str(i), h, f)
    raw, claims = get(p)
    print("format", i, "leaves", raw.count(b"\n") - 1, "digest", digest(raw).decode())
    replay(p, raw.count(b"\n") - 1)
    if ver != old:
        z = root / (str(i) + "_" + old)
        a, b = get(z)
        assert raw.replace(ver.encode(), old.encode(), 1) == a
        assert claims.replace(digest(raw), digest(a)) == b
        assert replay(z, a.count(b"\n") - 1).summary.ledger_sha256 == digest(a).decode()
        print("real old bytes, summary except hash, read-back and all/range equality OK")
sign = [("SIGN", 1, 2, "POS")]
for name, k, entries in [
    ("none", 1, None),
    ("empty", 1, {}),
    ("one", 1, {"s0": sign}),
    ("two", 2, {"s0": sign, "s1": sign}),
]:
    path = write(name, scan_h(k), lambda tile: cover.no_solution(cover=entries))
    r = replay(path, 1)
    pieces = json.loads(get(path)[0].splitlines()[1])["cover"]
    print("cover", name, repr(pieces), "covered", r.covered)
    if ver != old and name in ("empty", "two"):
        show(path)
try:
    write("counts_empty", scan_h(1, True), lambda tile: cover.no_solution(cover={}))
except ValueError as ex:
    print("required missing cover correctly rejected", ex)
else:
    raise AssertionError("missing required cover")
big = write("big", replace(st._example("stdlib"), precision_bits=10**4500), st._classify)
print("huge precision verified", len(replay(big, 4).replay))
if ver == old:
    sys.exit(0)
try:
    show(big)
except Exception as ex:
    print("huge precision uncaught in CLI:", type(ex).__name__, str(ex)[:170])
allowed = {
    1: ("0.1.0",),
    2: ("0.2.0",),
    3: ("0.3.0", "0.3.1", "0.3.2", "0.4.0", "0.5.0", old, ver),
    4: ("0.5.0", old, ver),
    5: (old, ver),
}
versions = sorted(set().union(*allowed.values()) | {"0.7.0"})
ok = bad = 0
for i in range(1, 6):
    src = max(i, 3)
    a, b = get(paths[src])
    cnt = a.count(b"\n") - 1
    for v in versions:
        raw = a.replace(
            ("geoenclosure/0." + str(src)).encode(), ("geoenclosure/0." + str(i)).encode(), 1
        ).replace(ver.encode(), v.encode(), 1)
        claims = b.replace(digest(a), digest(raw)).replace(
            ("GeoEnclosure 0." + str(src)).encode(), ("GeoEnclosure 0." + str(i)).encode(), 1
        )
        path = make(root / "versions", raw, claims)
        try:
            rep = replay(path, cnt)
        except check.CheckError as ex:
            assert v not in allowed[i] and "wrong package_version" in str(ex), (v, ex)
            bad += 1
        else:
            assert v in allowed[i]
            ok += 1
print("synthetic format/version OK", ok, "correctly rejected", bad)
sample = paths[3]
show(sample)
assert call(sample, "--leaves", "none")[0] == 0
assert call(sample, "--backend", "arb")[0] == 1
assert call(sample, "--leaves", "some")[0] == 2
a, b = get(sample)


def change(name, raw, claims=None):
    return make(root / name, raw, b.replace(digest(a), digest(raw)) if claims is None else claims)


for i in (1, 2, 3):
    lines = a.splitlines(keepends=True)
    row = json.loads(lines[i])
    row["observed"] = [["100", "200"]]
    lines[i] = (json.dumps(row, separators=(",", ":")) + "\n").encode()
    p = change("mismatch" + str(i), b"".join(lines))
    assert check.verify(p).replay == {}
    rc, out, err = call(p)
    assert rc == 1 and not out and "observed mismatch" in err
    assert call(p, "--leaves", "none")[0] == 0
    print("changed observation", i, rc, err.strip())
for name, data in [
    ("truncated", a[:-1]),
    ("no-leaves", a.splitlines(True)[0]),
    ("bad-utf8", b"\xff\n"),
    ("missing-field", b"{}\n"),
    ("duplicate", a.replace(b'{"type":', b'{"type":"header","type":', 1)),
    ("bool", a.replace(b'"calls":1', b'"calls":true', 1)),
    ("broken", b"{a}\n"),
]:
    p = change(name, data)
    rc, out, err = call(p)
    assert rc == 1 and err.startswith("FAIL ") and err.count("\n") == 1 and not out
    print(name, rc, err.strip()[:170])
# A fixed-memory simulation of a concurrent publisher changing the file between reads.
# No file is actually changed. The second header is for a different environment.
original = Path.open
opens = 0


def changed(p, *args, **kwargs):
    global opens
    if p == sample / "ledger.jsonl":
        opens += 1
        if opens == 2:
            return io.BytesIO(a.replace(b'"precision_bits":128', b'"precision_bits":256', 1))
    return original(p, *args, **kwargs)


with patch.object(Path, "open", changed):
    print("simulated header swap, first precision 128")
    show(sample)
print("CLI ledger opens", opens)


# Corruption during the second read should not cause a traceback.
def replaced(p, *args, **kwargs):
    global opens
    if p == sample / "ledger.jsonl":
        opens += 1
        if opens == 2:
            return io.BytesIO(b"{}\n")
    return original(p, *args, **kwargs)


opens = 0
with patch.object(Path, "open", replaced):
    try:
        call(sample)
    except Exception as ex:
        print("second header key missing: uncaught", repr(ex))
