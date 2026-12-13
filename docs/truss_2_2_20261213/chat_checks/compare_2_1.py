"""chat audit script: compare per-cell counts of Experiment 2-2 ledgers with published 2-1 results.

Usage: python3 -I compare_2_1.py <ledger.jsonl> <region 1|2> <published results dir> [<published dir> ...]
Published dirs contain solver/cells.csv (columns i,j,state,k,...; state C = counted).
Reads the ledger with json only (no package code). Prints a JSON summary.
"""
import csv, json, sys
from fractions import Fraction
from collections import Counter

ledger, region, pubs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
WX = {1: Fraction(3, 10), 2: Fraction(3, 2)}[region]
WY = {1: Fraction(3, 400), 2: Fraction(3, 2)}[region]

new = {}
with open(ledger, encoding="utf-8") as f:
    head = json.loads(f.readline())
    for line in f:
        leaf = json.loads(line)
        (px0, px1), (py0, py1) = [[Fraction(v) for v in ax] for ax in leaf["box"]]
        assert px1 - px0 == WX / 32 and py1 - py0 == WY / 32, "cell size"
        i = 32 + 32 * px0 / WX; j = 32 + 32 * py0 / WY
        assert i.denominator == 1 and j.denominator == 1
        i, j = int(i), int(j)
        d, lab = leaf["decision"], leaf["label"]
        if d == "DECIDED":
            assert lab.startswith("roots="); k = int(lab[6:])
        elif d == "NO_SOLUTION":
            k = 0
        else:
            k = None
        assert (i, j) not in new
        new[(i, j)] = (d, k, leaf["reason_code"])
assert len(new) == 4096, len(new)

pub = {}
for p in pubs:
    with open(p + "/solver/cells.csv", newline="") as f:
        for r in csv.DictReader(f):
            if r["state"] == "C":
                key = (int(r["i"]), int(r["j"])); k = int(r["k"])
                if key in pub and pub[key] != k:
                    raise SystemExit(f"published tracks disagree at {key}")
                pub[key] = k

both = conflicts = new_only = pub_only = neither = 0
bad = []
for key, (d, k, _) in new.items():
    if k is not None and key in pub:
        both += 1
        if pub[key] != k:
            conflicts += 1; bad.append([key, k, pub[key]])
    elif k is not None:
        new_only += 1
    elif key in pub:
        pub_only += 1
    else:
        neither += 1

out = {
    "ledger_problem": head["problem"]["name"], "region": region, "published_dirs": pubs,
    "new_counts": dict(sorted(Counter(k for _, k, _ in new.values() if k is not None).items())),
    "new_undecided_reasons": dict(Counter(r for d, k, r in new.values() if k is None)),
    "published_counted_union": len(pub),
    "published_counts": dict(sorted(Counter(pub.values()).items())),
    "both_counted": both, "conflicts": conflicts, "conflict_cells": bad[:20],
    "new_only": new_only, "published_only": pub_only, "neither": neither,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
