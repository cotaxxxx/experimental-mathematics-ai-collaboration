"""Comparison for Experiment 4-3 (chat; written before the check bundle's full run).
Usage: python3 -I compare_4_3.py MODEL PRIMARY.csv CHECK.csv [KEY.csv]
MODEL is step (sigma=1/4) or flat (sigma=0). Each CSV has columns i,j,status,N,reason (4,096 rows).
Prints JSON: cells both counted and conflicts in N, counted by one only, undecided by both,
monotonicity in R and in w among adjacent counted cells (each bundle), and key agreement (flat)."""
import csv, json, sys
from collections import Counter
def load(path):
    rows = {}
    for r in csv.DictReader(open(path, newline="")):
        k = (int(r["i"]), int(r["j"]))
        assert k not in rows, ("duplicate", path, k)
        assert r["status"] in ("COUNTED", "UNDECIDED"), (path, r)
        if r["status"] == "COUNTED": assert r["N"].isdigit(), (path, r)
        else: assert r["N"] == "", (path, r)
        rows[k] = (r["status"], r["N"], r["reason"])
    assert set(rows) == {(i, j) for i in range(64) for j in range(64)}, ("cells", path)
    return rows
model, pf, cf = sys.argv[1:4]
key = load(sys.argv[4]) if len(sys.argv) > 4 else None
P, C = load(pf), load(cf)
cells = sorted(P)
out = {"model": model}
both = [k for k in cells if P[k][0] == "COUNTED" and C[k][0] == "COUNTED"]
out["both_counted"] = len(both)
out["conflicts"] = [(k, P[k][1], C[k][1]) for k in both if P[k][1] != C[k][1]]
out["primary_only"] = Counter(P[k][1] for k in cells if P[k][0] == "COUNTED" and C[k][0] != "COUNTED")
out["check_only"] = Counter(C[k][1] for k in cells if C[k][0] == "COUNTED" and P[k][0] != "COUNTED")
out["neither"] = len([k for k in cells if P[k][0] != "COUNTED" and C[k][0] != "COUNTED"])
out["N_both_counted"] = Counter(P[k][1] for k in both)
for name, R in (("primary", P), ("check", C)):
    out[f"{name}_counts"] = Counter(R[k][1] or "UNDECIDED" for k in cells)
    out[f"{name}_reasons_undecided"] = Counter(R[k][2] for k in cells if R[k][0] == "UNDECIDED")
    viol = []
    for (i, j) in cells:
        if R[(i, j)][0] != "COUNTED": continue
        for di, dj in ((1, 0), (0, 1)):
            n = (i + di, j + dj)
            if n in R and R[n][0] == "COUNTED" and int(R[n][1]) < int(R[(i, j)][1]): viol.append(((i, j), n))
    out[f"{name}_monotone_violations"] = viol
if key:
    for name, R in (("primary", P), ("check", C)):
        out[f"{name}_vs_key_wrong_or_overclaim"] = [(k, R[k][1], key[k][:2]) for k in cells if R[k][0] == "COUNTED" and (key[k][0] != "COUNTED" or key[k][1] != R[k][1])]
        out[f"{name}_vs_key_key_counted_but_undecided"] = len([k for k in cells if key[k][0] == "COUNTED" and R[k][0] != "COUNTED"])
print(json.dumps(out, indent=1, default=lambda c: dict(c) if isinstance(c, Counter) else str(c)))
