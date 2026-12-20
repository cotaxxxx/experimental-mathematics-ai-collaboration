"""Read existing ledgers with one GeoEnclosure version and record what check.verify reports (audit's script).

Usage (the GeoEnclosure version under test on the import path):
    python compat_ge_0_5_0.py OUT_JSON ROOT [ROOT ...]
Every directory under a ROOT that holds ledger.jsonl and CLAIMS.md is verified twice: structure
and accounting only, then with every leaf replayed when the ledger's backend is available here.
Run it once with 0.4.0 and once with 0.5.0, in the same environment, and compare the two JSON
files: they must be identical.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import geoenclosure
from geoenclosure import check

out, roots = Path(sys.argv[1]), [Path(a) for a in sys.argv[2:]]
dirs = sorted({p.parent for r in roots for p in r.rglob("ledger.jsonl") if (p.parent / "CLAIMS.md").is_file()})
result = {}
for d in dirs:
    entry = {}
    try:
        rep = check.verify(d)
        s = rep.summary
        entry["structure"] = {
            "sha256": s.ledger_sha256, "calls": s.calls, "budget": s.budget,
            "totals": [[t.leaves, str(t.volume)] for t in (s.claimed, s.excluded, s.undecided, s.total)],
            "tiling": [rep.tiling.leaves, rep.tiling.splits, str(rep.tiling.volume)]}
        n = s.total.leaves
        try:
            rep = check.verify(d, leaves=range(n))
            c = Counter()
            for v in rep.replay.values():
                for m in ([v] if isinstance(v, str) else v):
                    c[m] += 1
            entry["replay"] = dict(sorted(c.items()))
        except check.CheckError as e:
            entry["replay"] = "CheckError: " + str(e).split(":")[-1].strip()[:120]
    except Exception as e:
        entry["structure"] = f"{type(e).__name__}: {str(e)[:200]}"
    result[str(d)] = entry
out.write_text(json.dumps({"dirs": len(dirs), "ledgers": result}, indent=1, sort_keys=True) + "\n")
print(geoenclosure.__version__, "ledgers", len(dirs),
      "structure errors", sum(isinstance(e["structure"], str) for e in result.values()))
