"""Counterexample search for covers (ledger format 0.5) of GeoEnclosure 0.6.0 (audit's script).

Usage (GeoEnclosure 0.6.0 on the import path):
    python fuzz_ge_0_6_0_cover.py BACKEND SEED TRIALS OUTDIR

Each trial draws a polynomial in x whose coefficients depend linearly on one parameter a,
P(x; a) = c * prod(x - r_i) + a * (b0 + b1 x), a range [lo, hi] and a parameter box for a.
It declares one scan of P, runs cover.run with a classifier built from ledger.scan_functions,
roots1d.isolate and roots1d.to_cover, and then:

1. truth: for every DECIDED leaf, at 5 exact parameter points of its box, counts the distinct
   real roots of P in [lo, hi] with a Sturm sequence over Fractions (independent of the
   package) and compares with the number of ROOT pieces; a difference is a VIOLATION;
2. replay: check.verify with every leaf replayed must pass and recompute every cover;
3. tamper: for every DECIDED leaf, five tampered covers (a ROOT piece turned into SIGN,
   a ROOT piece removed, a gap, a flipped sign, a short end) must each be rejected by
   ledger.cover_structure, ledger.check_cover or ledger.check_rules; acceptance is a VIOLATION.

Prints one summary line per item and `TOTAL VIOLATIONS+ERRORS n`; writes OUTDIR/fuzz_060_<backend>_<seed>.json.
"""
import json
import random
import sys
import traceback
import warnings
from fractions import Fraction as F
from pathlib import Path

from geoenclosure import box, check, cover, enclose as en, ledger, roots1d

backend, seed, trials, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
outdir.mkdir(parents=True, exist_ok=True)
rng = random.Random(seed)
warnings.simplefilter("ignore", cover.LedgerWarning)
MAXROOTS = 6
stats = {"trials": 0, "decided_leaves": 0, "samples": 0, "violations": 0, "errors": 0,
         "undecided_leaves": 0, "tamper_attempted": 0, "tamper_rejected": 0, "tamper_accepted": 0,
         "replayed_covers": 0}
examples = []


def poly_mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def ev(p, x):
    v = F(0)
    for c in reversed(p):
        v = v * x + c
    return v


def rem(p, q):
    p, q = trim(p), trim(q)
    while len(p) >= len(q) and any(p):
        k = p[-1] / q[-1]
        shift = len(p) - len(q)
        for i, c in enumerate(q):
            p[i + shift] -= k * c
        p = trim(p)
        if len(p) < len(q):
            break
    return p


def sturm_count(p, lo, hi):
    """Distinct real roots of p in [lo, hi] (exact)."""
    p = trim(p)
    if len(p) == 1:
        return None if p[0] == 0 else 0
    chain = [p, trim([k * c for k, c in enumerate(p)][1:])]
    while len(chain[-1]) > 1:
        r = trim([-c for c in rem(chain[-2], chain[-1])])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append(r)

    def var(x):
        signs = [s for s in ((ev(q, x) > 0) - (ev(q, x) < 0) for q in chain) if s]
        return sum(1 for a, b in zip(signs, signs[1:]) if a != b)

    return var(lo) - var(hi) + (1 if ev(p, lo) == 0 else 0)


def qs(x):
    return str(x)


def draw():
    n = rng.randint(0, 4)
    roots = sorted({F(rng.randint(-12, 12), 4) for _ in range(n)})
    p0 = [F(rng.choice([-1, 1]))]
    for r in roots:
        p0 = poly_mul(p0, [-r, F(1)])
    b0, b1 = F(rng.randint(-2, 2), 4), F(rng.randint(-2, 2), 4)
    a0 = F(rng.randint(-8, 8), 8)
    width = F(1, rng.choice([8, 16, 32, 64]))
    lo = F(rng.randint(-16, 0), 4) - F(1, 7)
    hi = F(rng.randint(1, 16), 4) + F(1, 9)
    return p0, b0, b1, a0, width, lo, hi


def header(p0, b0, b1, a0, width, lo, hi):
    a = ["axis", 0]
    coeffs = []
    for k, c in enumerate(p0):
        e = ["q", qs(c)]
        if k == 0 and b0:
            e = ["add", e, ["mul", a, ["q", qs(b0)]]]
        if k == 1 and b1:
            e = ["add", e, ["mul", a, ["q", qs(b1)]]]
        coeffs.append(e)
    if len(p0) == 1:
        coeffs.append(["mul", a, ["q", qs(b1)]] if b1 else ["q", "0"])
    deriv = [["mul", ["q", str(k)], c] for k, c in enumerate(coeffs)][1:]
    f = ["poly_mv", ["var"], *coeffs]
    df = ["poly_mv", ["var"], *deriv] if len(deriv) > 1 else deriv[0]
    scan = ledger.Scan("P", "P(x; a) の根", f, df, ["q", qs(lo)], ["q", qs(hi)],
                       roots=tuple(range(MAXROOTS)))
    rules = [ledger.Rule("DECIDED", f"roots={n}", [], counts=[(0, n)]) for n in range(MAXROOTS + 1)]
    return ledger.Header(
        problem=ledger.Problem("fuzz", ["a"], "P(x; a)", [["axis", 0]],
                               [ledger.Witness(f"w{k}", f"根の窓 {k}") for k in range(MAXROOTS)],
                               rules, [scan]),
        domain=box.Box([(str(a0), str(a0 + width))], backend=backend), claim="根を数える。", excluded="なし",
        conventions=ledger.Conventions("閉区間。", "なし"), budget=15, limits="isolate depth 12",
        undecided_codes=[ledger.UndecidedCode("U_TOO_MANY", f"根が {MAXROOTS} 個を超える")],
        format=ledger.FORMAT5)


def classifier(h, lo, hi, width):
    def classify(tile):
        p, dp, _ = ledger.scan_functions(h, "P", tile)
        r = roots1d.isolate(str(lo), str(hi), p, dp, max_depth=12, max_evals=3000)
        (a, b), = tile.bounds
        if not r.complete:
            narrow = (en.fraction(b) - en.fraction(a)) * 8 <= width
            return cover.UNDECIDED(r.reason) if narrow else cover.SPLIT(0)
        if len(r.windows) > MAXROOTS:
            return cover.UNDECIDED("U_TOO_MANY")
        windows = list(r.windows)
        if windows and rng.random() < 0.5:
            windows = [roots1d.shrink(w, p, times=6, max_evals=40)[0] for w in windows]
        pieces = roots1d.to_cover(r, list(range(len(windows))), windows=windows,
                                  merge=p if rng.random() < 0.5 else None)
        wit = [(w.lo, w.hi) for w in windows] + [None] * (MAXROOTS - len(windows))
        return cover.DECIDED(f"roots={len(windows)}", witness=wit, cover={"P": pieces})
    return classify


def tampered(pieces):
    roots = [i for i, x in enumerate(pieces) if x[0] == "ROOT"]
    out = []
    if roots:
        i = roots[0]
        x = pieces[i]
        out.append(("root as sign", pieces[:i] + [["SIGN", x[1], x[2], "POS"]] + pieces[i + 1:]))
        out.append(("root removed", pieces[:i] + pieces[i + 1:]))
    if len(pieces) > 1:
        x = pieces[1]
        mid = str((F(x[1]) + F(x[2])) / 2)
        out.append(("gap", pieces[:1] + [[x[0], mid] + list(x[2:])] + pieces[2:]))
    for i, x in enumerate(pieces):
        if x[0] in ("SIGN", "MONO"):
            y = list(x)
            y[3] = "NEG" if y[3] == "POS" else "POS"
            out.append(("flipped", pieces[:i] + [y] + pieces[i + 1:]))
            break
    out.append(("short end", pieces[:-1]))
    return out


for t in range(trials):
    stats["trials"] += 1
    p0, b0, b1, a0, width, lo, hi = draw()
    out = outdir / f"run_{backend}_{seed}_{t}"
    try:
        h = header(p0, b0, b1, a0, width, lo, hi)
        cover.run(h, classifier(h, lo, hi, width), out=out)
        lines = (out / "ledger.jsonl").read_text(encoding="utf-8").splitlines()
        n_leaves = len(lines) - 1
        rep = check.verify(out, leaves=range(n_leaves))
        stats["replayed_covers"] += rep.covered
        for raw in lines[1:]:
            leaf = json.loads(raw)
            if leaf["decision"] != "DECIDED":
                stats["undecided_leaves"] += int(leaf["decision"] == "UNDECIDED")
                continue
            stats["decided_leaves"] += 1
            pieces = leaf["cover"][0]
            n = sum(1 for x in pieces if x[0] == "ROOT")
            (alo, ahi), = [(F(u), F(v)) for u, v in leaf["box"]]
            for s in (alo, ahi, alo + (ahi - alo) / 3, (alo + ahi) / 2, alo + 2 * (ahi - alo) / 3):
                poly = list(p0) + ([F(0)] if len(p0) == 1 else [])
                poly[0] += s * b0
                poly[1] += s * b1
                truth = sturm_count(poly, lo, hi)
                stats["samples"] += 1
                if truth != n:
                    stats["violations"] += 1
                    if len(examples) < 20:
                        examples.append({"kind": "count", "trial": t, "a": str(s), "truth": truth,
                                          "roots": n, "p0": [str(c) for c in p0], "b": [str(b0), str(b1)],
                                          "range": [str(lo), str(hi)]})
            b = box.Box(leaf["box"], backend=backend)
            for name, bad in tampered(pieces):
                stats["tamper_attempted"] += 1
                lf = ledger.Leaf(tuple(map(tuple, leaf["path"])), b, "DECIDED", leaf["label"], "ANSWER",
                                 1, tuple(x if isinstance(x, str) else tuple(x) for x in leaf["observed"]),
                                 tuple(None if w is None else tuple(w) for w in leaf["witness"]),
                                 None, (bad,))
                try:
                    with en.precision(h.precision_bits, backend=backend):
                        ledger.check_rules(h, lf)
                        ledger.check_cover(h, lf)
                except ValueError:
                    stats["tamper_rejected"] += 1
                    continue
                # Every tamper breaks a valid cover for sure (a strict sign cannot hold with
                # both signs, a root cannot sit in a strict-sign piece, a gap or a short end
                # fails the structure), so any acceptance is a violation (0.6.0 Codex review F-02).
                stats["tamper_accepted"] += 1
                stats["violations"] += 1
                if len(examples) < 20:
                    examples.append({"kind": "tamper accepted", "trial": t, "tamper": name})
    except Exception as e:
        stats["errors"] += 1
        if len(examples) < 20:
            examples.append({"kind": "error", "trial": t, "type": type(e).__name__,
                             "message": str(e)[:300], "trace": traceback.format_exc()[-1200:]})

for k, v in stats.items():
    print(k, v)
(outdir / f"fuzz_060_{backend}_{seed}.json").write_text(
    json.dumps({"backend": backend, "seed": seed, "stats": stats, "examples": examples},
               indent=1, sort_keys=True) + "\n", encoding="utf-8")
print("TAMPER attempted = rejected + accepted:",
      stats["tamper_attempted"] == stats["tamper_rejected"] + stats["tamper_accepted"])
print("TOTAL VIOLATIONS+ERRORS", stats["violations"] + stats["errors"])
