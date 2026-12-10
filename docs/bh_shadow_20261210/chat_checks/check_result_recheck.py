"""chat audit: compare Dig's research-PC check result (dig/bh-shadow-check-result-20261210 @ 581c601) with the
table chat computed before the run (astra_entry_recheck_output.json, 48 fixed points, exact root counts)."""
import json, sys
run = sys.argv[1]
pre = {(g["j"], g["alpha"], g["beta"]): g for g in json.load(open("astra_entry_recheck_output.json"))["grid"]}
out = {}
for role in ("solver", "reader"):
    pts = [json.loads(l) for l in open(f"{run}/shadow_{role}/ledger.jsonl")]
    pts = [p for p in pts if p.get("kind") in ("point", "reader_point")]
    bad = []
    for p in pts:
        g = pre[tuple(p["coordinates"])]
        want_side = "horizon" if g["horizon"] else g["side"]
        if p["count"] != g["count"] or p["side"] != want_side:
            bad.append([p["coordinates"], p["count"], p["side"], g["count"], want_side])
    sides = {}
    for p in pts: sides[p["side"]] = sides.get(p["side"], 0) + 1
    out[role] = {"points": len(pts), "sides": sides, "disagreements_with_chat_table": len(bad), "examples": bad[:5],
                 "result": json.load(open(f"{run}/shadow_{role}/result.json"))["status"]}
print(json.dumps(out, indent=1))
