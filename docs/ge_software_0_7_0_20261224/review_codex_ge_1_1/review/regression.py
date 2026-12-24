"""Five short tests for faults left undetected by the 106 tests. Runs on disposable ledgers."""

import io
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

from geoenclosure import box, check, cover, ledger
from geoenclosure import enclose as en
from geoenclosure import expr as e

if not __debug__:
    raise RuntimeError("Assertions required")


def check_matrix():
    H = [[en.point(v) for v in r] for r in [[1, 0, 0], [0, 1, 2], [0, 2, 1]]]
    from geoenclosure import matrix

    assert matrix.definite(H).margin == -1


def check_coarsen():
    assert en.coarsen(en.point("1/3"), 2).bounds() == (F(1, 4), F(3, 8))


def check_expr():
    assert (e.axis(0) * e.axis(1)).tree == ("mul", ("axis", 0), ("axis", 1))


def check_cli():
    with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
        assert check.main([str(out), "--backend", "arb"]) == 1


def check_pieces():
    data, summary = out / "ledger.jsonl", out / "CLAIMS.md"
    orig = data.read_bytes()
    assert orig.count(b'["SIGN","1","2","POS"]') == 1
    changed = orig.replace(b'["SIGN","1","2","POS"]', b'["SIGN","1","2","NEG"]')
    data.write_bytes(changed)
    summary.write_bytes(
        summary.read_bytes().replace(
            sha256(orig).hexdigest().encode(), sha256(changed).hexdigest().encode()
        )
    )
    assert check.verify(out).replay == {}
    try:
        check.verify(out, leaves="all")
    except check.CheckError as exc:
        assert "function not strictly NEG" in str(exc)
    else:
        raise AssertionError("an incorrect sign on a cover piece was missed")


with tempfile.TemporaryDirectory() as work, en.precision(128, backend="stdlib"):
    out = Path(work) / "simple"
    h = ledger.Header(
        problem=ledger.Problem(
            "test",
            ["x"],
            "u",
            [("axis", 0)],
            rules=[ledger.Rule("NO_SOLUTION", None, [], counts=[(0, 0)])],
            scans=[
                ledger.Scan(
                    "s", "u is positive on [1,2]", ("var",), start=("q", "1"), end=("q", "2")
                )
            ],
        ),
        domain=box.Box([(1, 2)], backend="stdlib"),
        claim="zero count",
        excluded="なし",
        conventions=ledger.Conventions("closed", "none"),
        budget=1,
        limits="none",
        format=ledger.FORMAT5,
    )
    cover.run(h, lambda b: cover.no_solution(cover={"s": [("SIGN", 1, 2, "POS")]}), out=out)
    assert check.verify(out, leaves="all").covered == 1
    for f in [check_matrix, check_coarsen, check_expr, check_cli, check_pieces]:
        f()
        print(f.__name__, "OK")
