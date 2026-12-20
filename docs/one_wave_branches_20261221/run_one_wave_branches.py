"""Count the branches of the One_Wave matching condition with GeoEnclosure 0.6.0 covers.

One_Wave research note (Furuta, DAYBREAK, 2026-12-21 rev.), §4-§6 and Appendix A.1: for the
momentum ratio q = |p|/(mc) > 0 the step z = |p|h/(2ħ) must satisfy

    S(z)^2 = T(q),   S(z) = sin z / z,   T(q) = 2 / (1 + sqrt(1 + q^2)),

equivalently  f(z; q) = sin(z)^2 (1 + R) - 2 z^2 = 0  with  R = sqrt(1 + q^2),  z > 0.

The ledger (format 0.5) counts the roots of f in z ∈ [1/32, 12] for every q in [1/8, 256],
box by box in q, with a cover of the scan on every decided leaf. Outside that z-range:
- no root in (0, 1/32): S decreases on (0, π) (note §5), and observation 0,
  sin(1/32)^2 (1 + R) - 1/512 > 0, i.e. S(1/32)^2 > T(q), is required on every decided leaf;
- no root above 12: sin^2 <= 1 gives z <= sqrt((1 + R)/2) <= 11.34 for q <= 256.

Independent truth (not from the package): on each hump (kπ, (k+1)π), k >= 1, S^2 is
unimodal with maximum 1/(1 + a_k^2) at tan a_k = a_k, so the hump holds two roots when
q > q_k = 2 a_k sqrt(1 + a_k^2), none when q < q_k; with the main root on (0, π):
count(q) = 1 + 2 #{k : q_k < q}.  q_1 ≈ 41.369, q_2 ≈ 120.355, q_3 ≈ 238.798.
A decided leaf whose box contains some q_k, or whose count differs, is a VIOLATION.
A float grid count (40,000 steps) at the midpoint of each decided leaf is a second, numerical check.

Usage (GeoEnclosure 0.6.0 on the import path; standard library otherwise):
    python run_one_wave_branches.py BACKEND OUTDIR
Writes OUTDIR/ledger (ledger.jsonl, CLAIMS.md) and OUTDIR/one_wave_branches_<backend>.json;
prints `TOTAL VIOLATIONS n`.
"""
import json
import math
import sys
import warnings
from fractions import Fraction as F
from pathlib import Path

from geoenclosure import box, check, cover, enclose as en, ledger, roots1d

backend, outdir = sys.argv[1], Path(sys.argv[2])
outdir.mkdir(parents=True, exist_ok=True)
warnings.simplefilter("ignore", cover.LedgerWarning)

QLO, QHI = F(1, 8), F(256)
ZLO, ZHI = "1/32", "12"
MAXROOTS = 7
MINW = F(1, 1024)          # a q-box narrower than this is left UNDECIDED instead of split
BUDGET = 6000

q = ["axis", 0]
one_r = ["add", ["q", "1"], ["sqrtp", ["add", ["q", "1"], ["sq", q]]]]          # 1 + R
z = ["var"]
f = ["sub", ["mul", ["sq", ["sin", z]], one_r], ["mul", ["q", "2"], ["sq", z]]]
df = ["sub", ["mul", ["sin", ["mul", ["q", "2"], z]], one_r], ["mul", ["q", "4"], z]]
lemma = ["sub", ["mul", ["sq", ["sin", ["q", ZLO]]], one_r], ["q", "1/512"]]   # S(1/32)^2 > T(q)

scan = ledger.Scan("F", "sin(z)^2 (1 + sqrt(1 + q^2)) - 2 z^2 の根（One_Wave の一致条件）",
                   f, df, ["q", ZLO], ["q", ZHI], roots=tuple(range(MAXROOTS)))
rules = [ledger.Rule("DECIDED", f"roots={n}", [(0, "POS")], counts=[(0, n)])
         for n in range(MAXROOTS + 1)]
h = ledger.Header(
    problem=ledger.Problem(
        "One_Wave の枝の数", ["q"], "S(z)^2 = 2/(1 + sqrt(1 + q^2)), S(z) = sin z / z", [lemma],
        [ledger.Witness(f"w{k}", f"根の窓 {k}（左から {k + 1} 番目の解）") for k in range(MAXROOTS)],
        rules, [scan]),
    domain=box.Box([(str(QLO), str(QHI))], backend=backend),
    claim="q ∈ [1/8, 256] の各点で、z ∈ [1/32, 12] にある sin(z)^2 (1 + sqrt(1 + q^2)) = 2 z^2 の"
          "解の個数を数える。(0, 1/32) に解がないことは S の (0, π) での減少（One_Wave §5）と観測式 0 の正から、"
          "12 より上に解がないことは sin^2 <= 1 から従う。",
    excluded="なし", conventions=ledger.Conventions("閉区間。", "なし"), budget=BUDGET,
    limits=f"q の箱の幅が 1/1024 未満なら分けずに未決。isolate max_depth 20、max_evals 40000",
    undecided_codes=[ledger.UndecidedCode("U_TOO_MANY", f"解が {MAXROOTS} 個を超える")],
    format=ledger.FORMAT5)


def classify(tile):
    p, dp, _ = ledger.scan_functions(h, "F", tile)
    r = roots1d.isolate(ZLO, ZHI, p, dp, max_depth=20, max_evals=40000)
    (a, b), = tile.bounds
    if not r.complete:
        if en.fraction(b) - en.fraction(a) >= MINW:
            return cover.SPLIT(0)
        return cover.UNDECIDED(r.reason)
    if len(r.windows) > MAXROOTS:
        return cover.UNDECIDED("U_TOO_MANY")
    pieces = roots1d.to_cover(r, list(range(len(r.windows))), merge=p)
    wit = [(w.lo, w.hi) for w in r.windows] + [None] * (MAXROOTS - len(r.windows))
    return cover.DECIDED(f"roots={len(r.windows)}", witness=wit, cover={"F": pieces})


led = outdir / f"ledger_{backend}"
summary = cover.run(h, classify, out=led)
lines = (led / "ledger.jsonl").read_text(encoding="utf-8").splitlines()
n_leaves = len(lines) - 1
rep = check.verify(led, leaves=range(n_leaves))

# Independent truth (standard library only). a_k: root of sin a - a cos a in (kπ, kπ + π/2),
# found by bisection in double precision; q_k = 2 a_k sqrt(1 + a_k^2). Reference values (40-digit
# computation by the audit): 41.369372641882226886, 120.35487757905484674, 238.79764451343415860.
def fold(k):
    lo, hi = k * math.pi + 0.1, k * math.pi + math.pi / 2 - 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2
        if (math.sin(mid) - mid * math.cos(mid)) * (math.sin(lo) - lo * math.cos(lo)) > 0:
            lo = mid
        else:
            hi = mid
    a = (lo + hi) / 2
    return 2 * a * math.sqrt(1 + a * a)


folds = [fold(k) for k in (1, 2, 3)]
REFERENCE = [41.369372641882226886, 120.35487757905484674, 238.79764451343415860]
assert all(abs(x - y) < 1e-9 for x, y in zip(folds, REFERENCE)), folds
NEAR = 1e-9                 # a box end this close to a fold is reported, not judged


def truth(qv):
    return 1 + 2 * sum(1 for qk in folds if qk < qv)


def grid_count(qv, n=40000):
    rr = 1 + math.sqrt(1 + qv * qv)
    lo, hi = 1 / 32, 12.0
    prev, cnt = None, 0
    for i in range(n + 1):
        zz = lo + (hi - lo) * i / n
        v = math.sin(zz) ** 2 * rr - 2 * zz * zz
        s = v > 0
        if prev is not None and s != prev:
            cnt += 1
        prev = s
    return cnt


stats = {"leaves": n_leaves, "decided": 0, "undecided": 0, "violations": 0, "grid_mismatch": 0,
         "replayed_covers": rep.covered, "ruled": rep.ruled, "unruled": rep.unruled}
by_label, undecided, examples = {}, [], []
for raw in lines[1:]:
    leaf = json.loads(raw)
    (lo, hi), = [(F(u), F(v)) for u, v in leaf["box"]]
    if leaf["decision"] == "UNDECIDED":
        stats["undecided"] += 1
        undecided.append([str(lo), str(hi), leaf["reason_code"]])
        continue
    stats["decided"] += 1
    n = sum(1 for x in leaf["cover"][0] if x[0] == "ROOT")
    lab = by_label.setdefault(n, {"leaves": 0, "length": F(0), "min": hi, "max": lo})
    lab["leaves"] += 1
    lab["length"] += hi - lo
    lab["min"], lab["max"] = min(lab["min"], lo), max(lab["max"], hi)
    flo, fhi = float(lo), float(hi)
    if any(abs(e - qk) < NEAR for e in (flo, fhi) for qk in folds):
        stats["too_close_to_fold"] = stats.get("too_close_to_fold", 0) + 1
        continue
    inside = [qk for qk in folds if flo <= qk <= fhi]
    want = truth(flo)
    if inside or n != want or truth(fhi) != want:
        stats["violations"] += 1
        examples.append({"box": [str(lo), str(hi)], "roots": n, "truth": want, "folds_inside": inside})
    mid = float((lo + hi) / 2)       # endpoints may sit next to a fold, where roots nearly meet
    g = grid_count(mid)
    if g != n:
        stats["grid_mismatch"] += 1
        if len(examples) < 40:
            examples.append({"grid_q": mid, "roots": n, "grid_count": g})

undecided.sort(key=lambda u: F(u[0]))
result = {
    "backend": backend,
    "domain_q": [str(QLO), str(QHI)],
    "folds_q": folds,
    "stats": stats,
    "by_count": {str(k): {"leaves": v["leaves"], "q_length": str(v["length"]),
                          "q_length_float": float(v["length"]),
                          "q_from": str(v["min"]), "q_to": str(v["max"])}
                 for k, v in sorted(by_label.items())},
    "undecided_boxes": undecided,
    "undecided_q_length_float": float(sum(F(u[1]) - F(u[0]) for u in undecided)),
    "calls": summary.calls,
    "ledger_sha256": summary.ledger_sha256,
    "examples": examples,
}
(outdir / f"one_wave_branches_{backend}.json").write_text(
    json.dumps(result, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
for k, v in stats.items():
    print(k, v)
for k, v in result["by_count"].items():
    print("roots", k, v["leaves"], "leaves, q from", v["q_from"], "to", v["q_to"])
print("undecided boxes", len(undecided), "q length", result["undecided_q_length_float"])
print("TOTAL VIOLATIONS", stats["violations"] + stats["grid_mismatch"])
