"""GeoEnclosure 0.2.0 acceptance-style run for three small root-counting tasks.

Usage (package path is passed explicitly; run with python -I):
    python -I geo_tasks.py PKG register            # write taskN/header.jsonl (before any computation)
    python -I geo_tasks.py PKG run TASK REGISTRATION_COMMIT
PKG is the ZIP (or extracted directory) that contains geoenclosure/ at its root.
"""
import hashlib
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

PKG = sys.argv[1]
sys.path.insert(0, PKG)

from geoenclosure import box, check, cover, enclose as en, krawczyk as k, ledger, read  # noqa: E402

HERE = Path(__file__).resolve().parent
BACKEND = "stdlib"  # python-flint is not installed in this environment

# ---------------------------------------------------------------- common pieces

def depth_of(b, domain):
    """Number of bisections from the root, read exactly from the side-length ratios."""
    d = 0
    for (a, c), (lo, hi) in zip(domain.bounds, b.bounds):
        r = Fraction(c - a) / Fraction(hi - lo)
        assert r.denominator == 1 and r.numerator & (r.numerator - 1) == 0, "not a dyadic child"
        d += r.numerator.bit_length() - 1
    return d


def widest_axis(b):
    widths = [hi - lo for lo, hi in b.bounds]
    return widths.index(max(widths))  # ties -> lowest axis


def make_classify(domain, F, J, dmax):
    """Same decision procedure for every task:
    1. natural interval extension of F on the box: any component strictly signed -> NO_SOLUTION
    2. Krawczyk test: NO_ROOT -> NO_SOLUTION; UNIQUE_ROOT -> DECIDED roots=1
    3. otherwise split the widest axis, unless the depth limit is reached -> UNDECIDED DEPTH
    """
    def classify(b):
        X = en.from_box(b)
        if any(read.sign(v) in (read.Sign.POS, read.Sign.NEG) for v in F(X)):
            return cover.NO_SOLUTION
        r = k.test(b, F, J)
        if r.status == k.KStatus.NO_ROOT:
            return cover.NO_SOLUTION
        if r.status == k.KStatus.UNIQUE_ROOT:
            return cover.DECIDED("roots=1")
        if depth_of(b, domain) >= dmax:
            return cover.UNDECIDED("DEPTH")
        return cover.SPLIT(widest_axis(b))
    return classify


BOUNDARY_TEXT = (
    "The domain is closed and its boundary is included. Leaves are closed boxes and adjacent leaves "
    "share faces. NO_SOLUTION asserts no root in the whole closed leaf. A leaf is labelled roots=1 only "
    "when the Krawczyk image lies strictly inside the leaf with q<1, which places its unique root in the "
    "open interior of that leaf; a root on a shared face or on the outer boundary is therefore never "
    "counted, and no root is counted in two leaves."
)

# ---------------------------------------------------------------- the three problems

def two_circle(c, lo, hi, dmax, budget, name):
    two = en.point(2)

    def F(z):
        return (en.sq(z[0]) + en.sq(z[1]) - en.point(c), z[0] * z[1] - en.point(1))

    def J(z):
        return ((two * z[0], two * z[1]), (z[1], z[0]))

    domain = box.Box([(lo, hi), (lo, hi)], backend=BACKEND)
    header = ledger.Header(
        problem=ledger.Problem(
            name, ["x", "y"],
            f"F(x,y) = (x^2 + y^2 - {c}, x*y - 1)",
            [["sub", ["add", ["sq", ["axis", 0]], ["sq", ["axis", 1]]], ["q", str(c)]],
             ["sub", ["mul", ["axis", 0], ["axis", 1]], ["q", "1"]]]),
        domain=domain,
        claim=(f"Count the real solutions of x^2 + y^2 = {c}, xy = 1 in the closed box "
               f"[{lo},{hi}] x [{lo},{hi}]. The sum of roots=1 leaves is a total count only if the "
               "undecided volume is 0; otherwise it is a lower bound restricted to the claimed leaves."),
        excluded="なし",
        conventions=ledger.Conventions(
            BOUNDARY_TEXT,
            "The Jacobian ((2x,2y),(y,x)) has determinant 2(x^2-y^2) and is singular on |x|=|y|. "
            "No region is excluded; a box where Krawczyk is inconclusive is split, and at the depth "
            "limit it is recorded UNDECIDED with reason DEPTH."),
        budget=budget,
        limits=(f"Depth limit {dmax} bisections from the root (root depth 0), per box; inner call limit なし "
                "(one sign test and one Krawczyk test per classified box, no inner search)."),
    )
    return header, make_classify(domain, F, J, dmax)


def exp_line(dmax, budget):
    three = en.point(3)

    def F(z):
        return (en.exp(z[0]) - three * z[0],)

    def J(z):
        return ((en.exp(z[0]) - three,),)

    domain = box.Box([(0, 3)], backend=BACKEND)
    header = ledger.Header(
        problem=ledger.Problem(
            "Task 3: e^x = 3x on [0,3]", ["x"], "F(x) = exp(x) - 3x",
            [["sub", ["exp", ["axis", 0]], ["mul", ["q", "3"], ["axis", 0]]]]),
        domain=domain,
        claim=("Count the real solutions of e^x = 3x in the closed interval [0,3]. The sum of roots=1 "
               "leaves is a total count only if the undecided length is 0."),
        excluded="なし",
        conventions=ledger.Conventions(
            BOUNDARY_TEXT,
            "F'(x) = e^x - 3 vanishes at x = ln 3; no region is excluded; a box where Krawczyk is "
            "inconclusive is split, and at the depth limit it is recorded UNDECIDED with reason DEPTH."),
        budget=budget,
        limits=(f"Depth limit {dmax} bisections from the root (root depth 0), per box; inner call limit なし "
                "(one sign test and one Krawczyk test per classified box, no inner search)."),
    )
    return header, make_classify(domain, F, J, dmax)


TASKS = {
    "task1": lambda: two_circle(4, -3, 3, 24, 20000, "Task 1: x^2+y^2=4, xy=1 on [-3,3]^2"),
    "task2": lambda: two_circle(2, -2, 2, 24, 20000, "Task 2: x^2+y^2=2, xy=1 on [-2,2]^2"),
    "task3": lambda: exp_line(30, 2000),
}

# ---------------------------------------------------------------- driver

def selftest():
    cmd = [sys.executable, "-I", "-c",
           "import sys,runpy; sys.path.insert(0, sys.argv[1]); "
           "sys.argv=['geoenclosure.selftest','--backend','stdlib']; "
           "runpy.run_module('geoenclosure.selftest', run_name='__main__', alter_sys=True)", PKG]
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = (p.stdout + p.stderr).rstrip().splitlines()
    print("  selftest exit status:", p.returncode, "| last line:", out[-1] if out else "(none)")
    print("  selftest summary line:", next((l for l in out if l.startswith("Ran ")), "(none)"))
    if p.returncode != 0 or (out[-1] if out else "") != "FAILURES 0":
        print("\n".join(out))
        raise SystemExit("self-test failed; stopping before any computation")


def register():
    for name, build in TASKS.items():
        header, _ = build()
        d = HERE / name
        d.mkdir(exist_ok=True)
        with open(d / "header.jsonl", "xb") as f:
            f.write(ledger.header_bytes(header))
        print(name, "header written:", d / "header.jsonl")


def run(name, ref):
    print(f"=== {name} ===")
    selftest()
    header, classify = TASKS[name]()
    planned = ledger.header_bytes(header)
    registered = subprocess.check_output(["git", "-C", str(HERE), "show", f"{ref}:{name}/header.jsonl"])
    print("  registration commit:", ref)
    print("  registered header sha256:", hashlib.sha256(registered).hexdigest())
    if registered != planned:
        raise SystemExit("The registered header differs from the planned run")
    print("  registered header == planned header (byte for byte, incl. final LF)")

    out = HERE / name / "result"
    s = cover.run(header, classify, out=out)

    def show(tag, t):
        print(f"  {tag:<16} leaves={t.leaves}  leaf_fraction={t.leaf_fraction}  "
              f"volume={t.volume}  volume_fraction={t.volume_fraction}")
    print(f"  calls used {s.calls} / budget {s.budget}")
    show("claimed", s.claimed)
    show("excluded", s.excluded)
    show("undecided", s.undecided)
    show("total", s.total)
    for key, t in s.breakdown.items():
        print("   breakdown", key, f"leaves={t.leaves} volume={t.volume} fraction={t.volume_fraction}")
    print("  ledger_sha256", s.ledger_sha256)

    # Structure/accounting check, then replay of every visited leaf on the recorded backend.
    rep0 = check.verify(out)
    print("  check.verify structure-only: OK, tiling leaves =", rep0.tiling.leaves,
          "splits =", rep0.tiling.splits, "volume =", rep0.tiling.volume)
    n = rep0.tiling.leaves
    rep = check.verify(out, leaves=list(range(n)), backend=header.backend)
    kinds = {}
    for i, v in rep.replay.items():
        key = v if isinstance(v, str) else tuple(v)
        kinds[key] = kinds.get(key, 0) + 1
    print("  check.verify replay of all", n, "leaves:", kinds)

    # Undecided leaves with their boxes (reasons retained).
    for line in (out / "ledger.jsonl").read_text("utf-8").splitlines()[1:]:
        if '"UNDECIDED"' in line or '"DECIDED"' in line:
            print("   ", line)


if __name__ == "__main__":
    if sys.argv[2] == "register":
        register()
    else:
        run(sys.argv[3], sys.argv[4])
