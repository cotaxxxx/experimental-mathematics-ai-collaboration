"""Report the 0.6.0 rule counts of existing ledgers (audit's script).

Usage (GeoEnclosure 0.6.0 on the import path):
    python report_ge_0_6_0.py OUT_JSON LEDGER_DIR [LEDGER_DIR ...]
For each directory holding ledger.jsonl and CLAIMS.md: check.verify without replay, and the
report fields ruled, unruled, ruled_with_witness, ruled_without_witness.
"""
import json
import sys
from pathlib import Path

import geoenclosure
from geoenclosure import check

out = Path(sys.argv[1])
result = {}
for d in map(Path, sys.argv[2:]):
    try:
        r = check.verify(d)
        result[str(d)] = {"claimed": r.summary.claimed.leaves, "ruled": r.ruled, "unruled": r.unruled,
                          "ruled_with_witness": r.ruled_with_witness,
                          "ruled_without_witness": r.ruled_without_witness}
    except Exception as e:
        result[str(d)] = f"{type(e).__name__}: {str(e)[:200]}"
    print(d, result[str(d)])
out.write_text(json.dumps({"version": geoenclosure.__version__, "ledgers": result}, indent=1,
                          sort_keys=True) + "\n", encoding="utf-8")
