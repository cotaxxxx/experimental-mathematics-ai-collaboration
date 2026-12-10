"""chat audit: the check bundle's 48 fixed points read against the primary GE ledger (both research-PC results).
For each point, every GE column whose closed box contains (a, alpha) and every leaf whose closed beta range contains
|beta| must agree: inside -> I or B, outside -> O or B, horizon line -> O or B (closed interval: 2 roots)."""
import gzip, json, sys
from fractions import Fraction as Fr
ge_run, check_run = sys.argv[1], sys.argv[2]
AMAX = Fr(1023, 1024)
def bnd(dim, k, j):
    lo, hi = ((Fr(0), AMAX), (Fr(-8), Fr(8)))[dim]
    w = (hi - lo) / (1 << k); return lo + j*w, lo + (j+1)*w
cols = {}
with gzip.open(f"{ge_run}/LEDGER_ge.jsonl.gz", "rt") as f:
    for line in f:
        r = json.loads(line)
        cols.setdefault(tuple(r[1:5]), []).append((r[0], Fr(float.fromhex(r[7])), Fr(float.fromhex(r[8]))))
boxes = [(bnd(0, k[0], k[1]), bnd(1, k[2], k[3]), k) for k in cols]
pts = [json.loads(l) for l in open(f"{check_run}/shadow_solver/ledger.jsonl")]
pts = [p for p in pts if p.get("kind") == "point"]
rows = []; bad = 0
for p in pts:
    j, al, be = (Fr(x) for x in p["coordinates"])
    a = 2*j/(1 + j*j); b = abs(be)
    want = {"inside": "I", "outside": "O", "horizon": "O"}[p["side"]]
    kinds = set()
    for (a0, a1), (l0, l1), key in boxes:
        if a0 <= a <= a1 and l0 <= al <= l1:
            for k, b1, b2 in cols[key]:
                if b1 <= b <= b2: kinds.add(k)
    out_of_range = a > AMAX            # the primary computation stops at a = 1023/1024
    ok = None if out_of_range else (bool(kinds) and kinds <= {want, "B"})
    bad += (ok is False)
    rows.append({"point": p["coordinates"], "a": str(a), "check_side": p["side"], "check_count": p["count"],
                 "ge_leaf_kinds": sorted(kinds), "outside_primary_range": out_of_range, "agree": ok})
print(json.dumps({"points": len(rows), "compared": sum(r["agree"] is not None for r in rows),
                  "outside_primary_range": sum(r["outside_primary_range"] for r in rows), "disagreements": bad,
                  "in_band": sum(r["ge_leaf_kinds"] == ["B"] for r in rows), "rows": rows}, indent=1))
