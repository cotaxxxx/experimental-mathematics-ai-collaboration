"""Replay every leaf's probes of the 6-4 primary ledgers (chat; run by Dig on the research PC, never in chat).
Usage: PYTHONPATH=$GE python -I ledger_replay_6_4.py RESULT64_DIR OUT.json
Calls geoenclosure.check.verify(out, leaves=all, backend='stdlib') for ledger_prod_main and ledger_prod_check.
A mismatch raises CheckError (API.md section 7); the script records it and continues with the other ledger."""
import json, sys, time, hashlib
from collections import Counter
from pathlib import Path
from geoenclosure import check
root, outp = Path(sys.argv[1]), Path(sys.argv[2])
res = {}
for name in ('ledger_prod_main', 'ledger_prod_check'):
    d = root / name
    led = d / 'ledger.jsonl'
    n = sum(1 for line in led.open() if '"type":"leaf"' in line or '"type": "leaf"' in line)
    t0 = time.time()
    r = {'ledger_sha256': hashlib.sha256(led.read_bytes()).hexdigest(), 'leaves': n}
    try:
        rep = check.verify(d, leaves=list(range(n)), backend='stdlib')
        c = Counter()
        for k, v in rep.replay.items():
            if isinstance(v, str): c[v] += 1
            else:
                for x in v: c[str(x)] += 1
        r.update(ok=True, replayed_leaves=len(rep.replay), per_expression=dict(c))
    except Exception as e:
        r.update(ok=False, error=f'{type(e).__name__}: {e}'[:500])
    r['seconds'] = round(time.time() - t0, 2)
    res[name] = r
    print(name, r)
outp.write_text(json.dumps(res, indent=1) + '\n')
