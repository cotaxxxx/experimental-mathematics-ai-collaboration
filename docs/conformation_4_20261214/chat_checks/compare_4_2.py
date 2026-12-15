"""Comparison for Experiment 4-2 (chat, written before any full-run result).
Usage: python3 -I compare_4_2.py MODEL ASTRA_STDLIB.csv ASTRA_ARB.csv MUSE.csv [KEY.csv]
MODEL is plus0 (main) or zero1 (check). Each CSV has columns i,j,status,class,reason (4,096 rows).
Prints a JSON summary: backend agreement, primary vs check agreement on cells both counted,
cells counted by one only, undecided by both, key agreement (zero1), and the fixed boundary cells."""
import csv, json, sys
from collections import Counter
def load(path):
    rows = {}
    for r in csv.DictReader(open(path, newline="")):
        k = (int(r["i"]), int(r["j"]))
        assert k not in rows, ("duplicate", path, k)
        assert r["status"] in ("COUNTED", "UNDECIDED"), (path, r)
        if r["status"] == "COUNTED": assert r["class"] in ("SEP", "ENT", "BELL"), (path, r)
        else: assert r["class"] == "", (path, r)
        rows[k] = (r["status"], r["class"], r["reason"])
    assert set(rows) == {(i, j) for i in range(64) for j in range(64)}, ("cells", path)
    return rows
model, a_s, a_a, mu = sys.argv[1:5]
key = load(sys.argv[5]) if len(sys.argv) > 5 else None
S, A, M = load(a_s), load(a_a), load(mu)
cells = sorted(S)
out = {"model": model}
out["backend_status_class_differ"] = [k for k in cells if S[k][:2] != A[k][:2]]
out["backend_reason_differ"] = len([k for k in cells if S[k][2] != A[k][2]])
P = S  # primary = stdlib (identical to arb if the list above is empty)
both = [k for k in cells if P[k][0] == "COUNTED" and M[k][0] == "COUNTED"]
out["both_counted"] = len(both)
out["conflicts"] = [(k, P[k][1], M[k][1]) for k in both if P[k][1] != M[k][1]]
out["primary_only"] = Counter(P[k][1] for k in cells if P[k][0] == "COUNTED" and M[k][0] != "COUNTED")
out["check_only"] = Counter(M[k][1] for k in cells if M[k][0] == "COUNTED" and P[k][0] != "COUNTED")
out["neither"] = len([k for k in cells if P[k][0] != "COUNTED" and M[k][0] != "COUNTED"])
out["classes_both_counted"] = Counter(P[k][1] for k in both)
for name, R in (("primary", P), ("check", M)):
    out[f"{name}_class_counts"] = Counter(R[k][1] or "UNDECIDED" for k in cells)
    out[f"{name}_reasons_undecided"] = Counter(R[k][2] for k in cells if R[k][0] == "UNDECIDED")
out["fixed_boundary_cells"] = {f"{k}": {"primary": P[k][:2], "check": M[k][:2]} for k in ((21, 0), (45, 0), (0, 63))}
if key:
    for name, R in (("primary", P), ("check", M)):
        wrong = [(k, R[k][1], key[k][:2]) for k in cells if R[k][0] == "COUNTED" and (key[k][0] != "COUNTED" or key[k][1] != R[k][1])]
        missed = len([k for k in cells if key[k][0] == "COUNTED" and R[k][0] != "COUNTED"])
        out[f"{name}_vs_key_wrong_or_overclaim"] = wrong
        out[f"{name}_vs_key_key_counted_but_undecided"] = missed
print(json.dumps(out, indent=1, default=lambda c: dict(c) if isinstance(c, Counter) else str(c)))
