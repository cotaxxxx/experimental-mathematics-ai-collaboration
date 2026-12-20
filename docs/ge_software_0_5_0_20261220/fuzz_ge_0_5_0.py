"""Counterexample search for the additions of GeoEnclosure 0.5.0 (audit's script, version 2).

Version 2: rational inputs go to the package as strings (version 1 passed Fraction on arb);
the tamper step picks leaves only (version 1 could pick the header line).

Usage (GeoEnclosure 0.5.0 on the import path):
    python fuzz_ge_0_5_0.py BACKEND SEED N OUT_DIR
BACKEND is arb or stdlib. Writes OUT_DIR/fuzz_<backend>_<seed>.json and prints a summary.
Every check compares the package's claim with exact rational arithmetic at sampled points.
A violation is a claim that a sampled exact value contradicts. Errors are counted separately.
"""
import hashlib
import json
import random
import sys
import tempfile
import warnings
from fractions import Fraction as F
from pathlib import Path

from geoenclosure import box, check, cover, enclose as en, ledger, poly, roots1d
from geoenclosure.read import Sign

BACKEND, SEED, N, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
rng = random.Random(SEED)
stats = {}
examples = {}


def note(name, ok, detail=None):
    s = stats.setdefault(name, {"cases": 0, "violations": 0, "errors": 0, "undecided": 0})
    s["cases"] += 1
    if ok is None:
        s["undecided"] += 1
    elif ok == "error":
        s["errors"] += 1
        examples.setdefault(name + ":error", detail)
    elif not ok:
        s["violations"] += 1
        examples.setdefault(name + ":violation", detail)


def q(scale=4, den=16):
    return F(rng.randint(-scale * den, scale * den), rng.randint(1, den))


def fr(x):
    """Exact Fraction of a Q (Fraction or fmpq)."""
    return x if isinstance(x, F) else F(int(x.p), int(x.q))


def coef_intervals(deg):
    """Coefficients: point or short interval, lowest degree first; also the exact bounds."""
    out, exact = [], []
    for _ in range(deg + 1):
        a = q()
        b = a + (F(rng.randint(0, 4), 64) if rng.random() < 0.5 else 0)
        out.append(en.interval(str(a), str(b)) if a != b else en.point(str(a)))
        exact.append((a, b))
    return out, exact


def sample(lo, hi):
    return lo + (hi - lo) * F(rng.randint(0, 1000), 1000)


def peval(cs, x):
    return sum(c * x ** k for k, c in enumerate(cs))


def run_dyadic():
    for _ in range(N):
        x, bits = q(8, 97), rng.randint(0, 20)
        try:
            d, u = fr(en.dyadic(str(x), bits, "down")), fr(en.dyadic(str(x), bits, "up"))
            s = 2 ** bits
            ok = (d <= x <= u and (d * s).denominator == 1 and (u * s).denominator == 1
                  and u - d <= F(1, s) and ((d == x) == (u == x)))
            note("dyadic", ok, [str(x), bits, str(d), str(u)])
        except Exception as e:
            note("dyadic", "error", repr(e))


def run_poly_enclose():
    for _ in range(N):
        cs, exact = coef_intervals(rng.randint(0, 6))
        a = q(2, 8)
        b = a + F(rng.randint(1, 64), 64)
        try:
            lo, hi = map(fr, poly.enclose(cs, en.interval(str(a), str(b))).bounds())
            ok = True
            for _ in range(20):
                x = sample(a, b)
                v = peval([sample(*e) for e in exact], x)
                ok &= lo <= v <= hi
            note("poly.enclose", ok, [str(a), str(b)])
        except Exception as e:
            note("poly.enclose", "error", repr(e))


def run_near_zero_tail():
    for _ in range(N):
        cs, exact = coef_intervals(rng.randint(1, 6))
        m = rng.randint(0, len(cs) - 1)
        for k in range(m):  # make lower coefficients vanish sometimes
            if rng.random() < 0.7:
                cs[k], exact[k] = en.point(0), (F(0), F(0))
        eps = F(1, rng.randint(1, 64))
        try:
            s = poly.near_zero(cs, str(eps))
            if s is None:
                note("poly.near_zero", None)
            else:
                ok = True
                for _ in range(20):
                    x = eps * F(rng.randint(1, 1000), 1000)
                    v = peval([sample(*e) for e in exact], x)
                    ok &= (v > 0) if s == Sign.POS else (v < 0)
                note("poly.near_zero", ok, [str(eps), s.value])
        except Exception as e:
            note("poly.near_zero", "error", repr(e))
        X = F(rng.randint(1, 64), rng.randint(1, 8))
        try:
            s = poly.tail(cs, str(X))
            if s is None:
                note("poly.tail", None)
            else:
                ok = True
                for _ in range(20):
                    x = X * (1 + F(rng.randint(0, 10 ** 6), 1000))
                    v = peval([sample(*e) for e in exact], x)
                    ok &= (v > 0) if s == Sign.POS else (v < 0)
                note("poly.tail", ok, [str(X), s.value])
        except Exception as e:
            note("poly.tail", "error", repr(e))


def run_shrink_clear():
    """p(x) = (x - c)(x - d) with c in a short interval and d far below; one root window near c."""
    for _ in range(N):
        c0 = F(rng.randint(1, 255), 256)
        w = F(rng.randint(0, 8), 1024)
        c = en.interval(str(c0), str(c0 + w))
        d = F(-rng.randint(1, 4))
        p = lambda x: (x - c) * (x - en.point(str(d)))
        dp = lambda x: en.point(2) * x - c - en.point(str(d))
        try:
            r = roots1d.isolate(0, 2, p, dp, max_depth=12, max_evals=4000)
            if not r.complete:
                note("isolate", None)
                continue
            ok = len(r.windows) == 1
            win = r.windows[0]
            s, evals = roots1d.shrink(win, p, times=rng.randint(0, 16), max_evals=rng.randint(1, 40))
            lo, hi = fr(s.lo), fr(s.hi)
            for _ in range(20):
                ct = sample(c0, c0 + w)
                ok &= lo < ct < hi
            ok &= lo >= fr(win.lo) and hi <= fr(win.hi)
            note("roots1d.shrink", ok, [str(c0), str(w), str(lo), str(hi)])
            start = sample(c0, c0 + w)
            step = F(rng.choice([-1, 1]) * rng.randint(1, 64), 1024)
            x, sg, n = roots1d.clear_end(p, str(start), str(step), max_steps=rng.randint(1, 30))
            if x is None:
                note("roots1d.clear_end", None)
            else:
                xf, ok2 = fr(x), True
                for _ in range(20):
                    ct = sample(c0, c0 + w)
                    v = (xf - ct) * (xf - d)
                    ok2 &= (v > 0) if sg == Sign.POS else (v < 0)
                note("roots1d.clear_end", ok2, [str(c0), str(w), str(xf)])
        except Exception as e:
            note("roots1d.shrink", "error", repr(e))


def run_format_04():
    """Random linear zeros a*x - b on [0, 1] with witnesses and rules; verify, replay, tamper."""
    for t in range(max(1, N // 50)):
        a = F(rng.randint(1, 9), rng.randint(1, 4))
        r = F(rng.randint(1, 63), 64) + F(1, 1000)  # root inside (0, 1), off the dyadic grid
        b = a * r
        x, w = ["axis", 0], ["wit", 0]
        f = lambda u: ["sub", ["mul", ["q", str(a)], u], ["q", str(b)]]
        h = ledger.Header(
            problem=ledger.Problem("線形の零", ["x"], "a x - b", [f(x), f(["lo", w]), f(["hi", w])],
                                   [ledger.Witness("window", "根の窓")],
                                   [ledger.Rule("DECIDED", "roots=1", [(1, "NEG"), (2, "POS")]),
                                    ledger.Rule("NO_SOLUTION", None, [(0, "POS")]),
                                    ledger.Rule("DECIDED", "roots=0-", [(0, "NEG")])]),
            domain=box.Box([(0, 1)], backend=BACKEND), claim="区間ごとに零を数える。",
            excluded="なし", conventions=ledger.Conventions("閉区間。", "なし"),
            budget=rng.randint(3, 60), limits="なし", format=ledger.FORMAT4)

        def classify(bx):
            (lo, hi), = bx.bounds
            v = ledger.evaluate(h, bx)[0]
            vlo, vhi = map(fr, v.bounds())
            if vlo > 0:
                return cover.no_solution(note="正")
            if vhi < 0:
                return cover.DECIDED("roots=0-")
            if fr(hi) - fr(lo) < F(1, 8):
                return cover.DECIDED("roots=1", witness=[(lo, hi)])
            return cover.SPLIT(0)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "r"
            try:
                cover.run(h, classify, out=out)
                rep = check.verify(out, leaves=range(sum(1 for _ in open(out / "ledger.jsonl")) - 1))
                ok = all(v == "NOT_EVALUATED" or all(m in ("INTERVAL_MATCH", "STATE_MATCH") for m in v)
                         for v in rep.replay.values())
                # Every visited leaf is claimed and every claim has a rule.
                ok &= rep.ruled == sum(1 for line in open(out / "ledger.jsonl", encoding="utf-8")
                                       if '"calls":1' in line)
                note("format_0.4 run+verify", ok, [str(a), str(r)])
                # Tamper: flip the sign of one recorded lower-end observation of a roots=1 leaf.
                data = (out / "ledger.jsonl").read_bytes()
                lines = data.split(b"\n")
                # Leaves only: the header also names the label "roots=1" in its rules.
                idx = [i for i, ln in enumerate(lines) if b'"type":"leaf"' in ln and b'"roots=1"' in ln]
                if idx:
                    i = rng.choice(idx)
                    rec = json.loads(lines[i])
                    lo_v = rec["observed"][1]
                    rec["observed"][1] = [str(-F(lo_v[1])), str(-F(lo_v[0]))]
                    lines[i] = json.dumps(rec, ensure_ascii=False, separators=(",", ":")).encode()
                    new = b"\n".join(lines)
                    (out / "ledger.jsonl").write_bytes(new)
                    claims = (out / "CLAIMS.md").read_bytes().replace(
                        hashlib.sha256(data).hexdigest().encode(), hashlib.sha256(new).hexdigest().encode())
                    (out / "CLAIMS.md").write_bytes(claims)
                    try:
                        check.verify(out)
                        note("format_0.4 tamper rejected", False, [str(a), str(r), i])
                    except check.CheckError as e:
                        note("format_0.4 tamper rejected", "rule for DECIDED roots=1" in str(e), str(e)[:200])
            except Exception as e:
                note("format_0.4 run+verify", "error", repr(e)[:300])


warnings.simplefilter("ignore", cover.LedgerWarning)
with en.precision(128, backend=BACKEND):
    run_dyadic()
    run_poly_enclose()
    run_near_zero_tail()
    run_shrink_clear()
run_format_04()
OUT.mkdir(parents=True, exist_ok=True)
result = {"backend": BACKEND, "seed": SEED, "n": N, "stats": stats, "examples": examples}
(OUT / f"fuzz_{BACKEND}_{SEED}.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n")
bad = sum(s["violations"] + s["errors"] for s in stats.values())
for k, s in stats.items():
    print(f"{k:28s} cases {s['cases']:6d}  violations {s['violations']}  errors {s['errors']}  undecided {s['undecided']}")
print("TOTAL VIOLATIONS+ERRORS", bad)
sys.exit(1 if bad else 0)
