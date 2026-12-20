"""Experiment 6-5: replay every DECIDED leaf of one ledger with GeoEnclosure 0.5.0.

Written by the audit (Claude). Run on the research PC only, with the
GeoEnclosure zip on PYTHONPATH.

    python verify_all_6_5.py LEDGER_DIR BACKEND REPORT.json

Prints one line that does not reveal any count of cells or tuples:
    PASS unruled=<n> replayed_all=<True|False>
or, if check.verify raises,
    FAIL <exception class>
The full report (leaf counts included) goes to REPORT.json, which the
operator must not open.
"""
import json
import sys
from pathlib import Path

from geoenclosure import check


def main():
    ledger_dir = Path(sys.argv[1])
    backend = sys.argv[2]
    report_path = Path(sys.argv[3])

    decided = []
    with open(ledger_dir / "ledger.jsonl", "r", encoding="utf-8") as f:
        f.readline()  # header
        for idx, line in enumerate(f):
            if json.loads(line)["decision"] == "DECIDED":
                decided.append(idx)

    try:
        rep = check.verify(ledger_dir, leaves=decided, backend=backend)
    except Exception as exc:  # noqa: BLE001 - report the class only
        report_path.write_text(
            json.dumps({"status": "FAIL", "error": type(exc).__name__,
                        "message": str(exc)}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
        print("FAIL", type(exc).__name__)
        return 1

    replayed = len(rep.replay)
    report_path.write_text(
        json.dumps({"status": "PASS", "backend": backend,
                    "decided_leaves": len(decided), "replayed": replayed,
                    "ruled": rep.ruled, "unruled": rep.unruled},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    print(f"PASS unruled={rep.unruled} replayed_all={replayed == len(decided)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
