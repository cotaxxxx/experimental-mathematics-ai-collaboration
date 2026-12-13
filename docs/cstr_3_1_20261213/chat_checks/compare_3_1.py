"""Audit (chat): compare the positive and check bundles of Experiment 3-1 cell by cell.
Committed before any full-range result. Reads only the two cells.csv files (design §3).
usage: python3 -I compare_3_1.py positive_cells.csv check_cells.csv > compare.json"""
import csv, json, sys
from collections import Counter
def load(p):
    rows = list(csv.DictReader(open(p, newline='', encoding='utf-8')))
    assert len(rows) == 4096, (p, len(rows))
    d = {}
    for r in rows:
        k = (int(r['i']), int(r['j']))
        assert k not in d
        d[k] = r
    assert set(d) == {(i, j) for i in range(64) for j in range(64)}
    return d
def main(a, b):
    A, B = load(a), load(b)
    for k in A:
        for f in ('t_lo', 't_hi', 'beta_lo', 'beta_hi'):
            assert A[k][f] == B[k][f], ('cell bounds differ', k, f)
    out = {'both': Counter(), 'conflict': [], 'only_positive': Counter(), 'only_check': Counter(),
           'neither': 0, 'positive_hist': Counter(), 'check_hist': Counter(),
           'positive_reasons': Counter(), 'check_reasons': Counter()}
    for k in sorted(A):
        ra, rb = A[k], B[k]
        ca, cb = ra['status'] == 'COUNTED', rb['status'] == 'COUNTED'
        if ca: out['positive_hist'][ra['count']] += 1
        else: out['positive_reasons'][ra['reason']] += 1
        if cb: out['check_hist'][rb['count']] += 1
        else: out['check_reasons'][rb['reason']] += 1
        if ca and cb:
            if ra['count'] == rb['count']: out['both'][ra['count']] += 1
            else: out['conflict'].append([k[0], k[1], ra['count'], rb['count']])
        elif ca: out['only_positive'][ra['count']] += 1
        elif cb: out['only_check'][rb['count']] += 1
        else: out['neither'] += 1
    out = {k: (dict(v) if isinstance(v, Counter) else v) for k, v in out.items()}
    json.dump(out, sys.stdout, indent=1, sort_keys=True); print()
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
