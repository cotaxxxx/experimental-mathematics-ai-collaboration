"""Extra counts for the 6-3 note (audit, after both runs and the unsealing). Run: python3 -I stats_6_3.py RESULT_DIR"""
import csv, sys, collections, json
D = sys.argv[1]
K = ["h","p_u","p_s","a","m_plus","m_minus"]
def load(fn):
    out = {}
    for r in csv.DictReader(open(f"{D}/{fn}", newline="")):
        k = (int(r["i"]), int(r["j"]))
        out[k] = ("/".join(r[x] for x in K)) if r["status"] == "COUNTED" else None
    return out
P = {m: load(f) for m, f in [("main","primary_main_cells.csv"),("check","primary_check_cells.csv"),("hay","primary_hayward_cells.csv"),("bar","primary_bardeen_cells.csv")]}
M = {m: load(f) for m, f in [("main","checker_cells_main.csv"),("check","checker_cells_check.csv"),("hay","checker_cells_lines_hayward.csv"),("bar","checker_cells_lines_bardeen.csv")]}
KEY = {m: load(f"answer_key/{f}") for m, f in [("check","ANSWER_KEY_6_3_CHECK_PLANE.csv"),("hay","ANSWER_KEY_6_3_HAYWARD_LINE.csv"),("bar","ANSWER_KEY_6_3_BARDEEN_LINE.csv")]}
res = {}
# union in main
u = collections.Counter(); who = collections.Counter()
for k in P["main"]:
    a, b = P["main"][k], M["main"][k]
    v = b or a
    u[v or "UNDECIDED"] += 1
    who["both" if a and b else "primary_only" if a else "checker_only" if b else "neither"] += 1
res["main_union_tuples"] = dict(u); res["main_who"] = dict(who)
# union by tuple and who
bt = collections.defaultdict(collections.Counter)
for k in P["main"]:
    a, b = P["main"][k], M["main"][k]
    if a and b: bt[a]["both"] += 1
    elif a: bt[a]["primary_only"] += 1
    elif b: bt[b]["checker_only"] += 1
res["main_tuple_by_who"] = {t: dict(c) for t, c in bt.items()}
# main q=0 row and i=0 column
res["main_row_j0_primary"] = {i: P["main"][(i,0)] for i in range(64) if P["main"][(i,0)]}
res["main_row_j0_checker_counted"] = sum(1 for i in range(64) if M["main"][(i,0)])
res["main_col_i0_counted"] = [sum(1 for j in range(64) if X["main"][(0,j)]) for X in (P, M)]
# compare j=0 row with Hayward line key
res["main_row_j0_vs_hayward_key"] = {i: (P["main"][(i,0)], KEY["hay"][(i,0)]) for i in range(64) if P["main"][(i,0)] and P["main"][(i,0)] != KEY["hay"][(i,0)]}
# key undecided positions
for m in ("check","hay","bar"):
    und = sorted(k for k, v in KEY[m].items() if v is None)
    res[f"key_undecided_{m}"] = sorted(set(k[1] for k in und)) if m == "check" else [k[0] for k in und]
    res[f"primary_undecided_{m}"] = sorted(set(k[1] for k, v in P[m].items() if v is None)) if m == "check" else [k[0] for k, v in sorted(P[m].items()) if v is None]
    res[f"checker_undecided_{m}"] = sorted(set(k[1] for k, v in M[m].items() if v is None)) if m == "check" else [k[0] for k, v in sorted(M[m].items()) if v is None]
# RN key rows by tuple
res["key_check_rows"] = {j: KEY["check"][(0,j)] for j in range(64)}
res["key_check_row_runs"] = []
prev = object()
for j in range(64):
    v = KEY["check"][(0,j)]
    if v != prev: res["key_check_row_runs"].append((j, v)); prev = v
for m in ("hay","bar"):
    runs, prev = [], object()
    for i in range(64):
        v = KEY[m][(i,0)]
        if v != prev: runs.append((i, v)); prev = v
    res[f"key_{m}_runs"] = runs
# check plane: does each bundle's value vary with i in a row? (should not)
for name, X in (("primary", P), ("checker", M)):
    bad = 0
    for j in range(64):
        vals = set(X["check"][(i,j)] for i in range(64) if X["check"][(i,j)])
        bad += len(vals) > 1
    res[f"{name}_check_rows_with_two_values"] = bad
# main plane: per row, last counted horizon cell (boundary location of h=2) for checker/primary
for name, X in (("primary", P), ("checker", M)):
    edge = {}
    for j in (1, 16, 32, 40, 48):
        hs = [i for i in range(64) if X["main"][(i,j)] and X["main"][(i,j)].startswith("2/")]
        edge[j] = max(hs) if hs else None
    res[f"{name}_main_last_h2_i"] = edge
# undecided reasons, check plane per bundle
print(json.dumps(res, indent=1, default=str))
