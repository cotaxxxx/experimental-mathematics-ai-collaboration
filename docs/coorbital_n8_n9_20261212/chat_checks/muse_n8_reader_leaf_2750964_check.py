r"""chat audit: the one excluded reader leaf of Muse N=8 (id 2750964) that the streaming re-reading could not re-exclude
(muse/coorbital-n8-check-20261212 @ 5d77f71, n8_chat_ledger_recheck_reader.txt). Its three ledger lines (parent,
leaf, sibling) were extracted on the research PC (@ 7fdbbda, runs/n8_reader_leaf_2750964.jsonl).

Uses the auditor's own functions of muse_cutaway_recheck.py (SHA-256 308b1900...), loaded without running its main.
  1. where the regular octagon (angles k*pi/4) lies relative to the leaf and its certified sibling;
  2. the sibling E is re-certified by the auditor (unique zero in E);
  3. the leaf is settled: pieces are excluded, or the hull with E (widened) has a unique zero (so the zero of the
     piece, if any, is E's zero, kept in the cover), bisecting up to 60 levels.
Floating point with margins plus mpmath intervals: an audit check, NOT a proof.
usage: python3 -I muse_n8_reader_leaf_2750964_check.py <muse_cutaway_recheck.py> <n8_reader_leaf_2750964.jsonl>"""
import importlib.util, json, sys
import numpy as np
spec = importlib.util.spec_from_file_location("cw", sys.argv[1]); cw = importlib.util.module_from_spec(spec); spec.loader.exec_module(cw)
R = {r["id"]: r for r in (json.loads(l) for l in open(sys.argv[2]))}
N = 8; kind = "reader"
L = R[2750964]; E = R[2751890]; P = R[2748842]
assert L["status"] == "excluded" and E["status"] == "certified" and L["parent"] == E["parent"] == P["id"]
llo, lhi = np.array(L["lo"]), np.array(L["hi"]); elo, ehi = np.array(E["lo"]), np.array(E["hi"])
oct_ = np.array([k*np.pi/4 for k in range(1, N)])
print("regular octagon point (k*pi/4, k=1..7):")
print("  in the leaf (closed):", bool(np.all(oct_ >= llo) and np.all(oct_ <= lhi)),
      "| on a face of the leaf:", [int(i) for i in np.where(np.isclose(oct_, llo, rtol=0, atol=1e-15) | np.isclose(oct_, lhi, rtol=0, atol=1e-15))[0]],
      "| distance outside the leaf per coordinate:", np.maximum(0, np.maximum(llo - oct_, oct_ - lhi)).tolist())
print("  in the certified sibling:", bool(np.all(oct_ >= elo) and np.all(oct_ <= ehi)))
print("leaf widths:", (lhi - llo).tolist())
okE = cw.own_certify(kind, N, elo, ehi)
print("sibling E re-certified by the auditor (unique zero in E):", bool(okE))
cw.CERT_BOXES = [(elo, ehi)] if okE else []
direct = bool(cw.own_exclude(kind, N, llo[None], lhi[None])[0])
print("leaf excluded directly:", direct)
settled = direct or cw.settle_leftover(kind, N, llo, lhi, elo, ehi, extra=[(elo, ehi)] if okE else None)
print("leaf settled (excluded, or its only possible zero is E's zero):", bool(settled))
print("\nproblems:", int(not (okE and settled)))
