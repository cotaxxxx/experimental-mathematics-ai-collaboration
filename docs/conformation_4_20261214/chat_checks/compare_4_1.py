"""Audit (chat): compare the positive and check bundles of Experiment 4-1 cell by cell.
Committed before any full-range result. Reads only cells.csv files (design §7) and, for kappa = 0,
the sealed answer key (CSV lines 'i,j,COUNT|BOUNDARY,minima,saddles,maxima').
usage: python3 -I compare_4_1.py positive_cells.csv check_cells.csv [answer_key.md] > compare.json
Checks: 4,096 distinct cells; status COUNTED/UNDECIDED; counted cells have integer counts with
minima - saddles + maxima = 0 (any violation is reported, not hidden)."""
import csv, json, sys
from collections import Counter
CELLS = {(i, j) for i in range(64) for j in range(64)}
def load(p):
    rows = list(csv.DictReader(open(p, newline='', encoding='utf-8')))
    assert len(rows) == 4096, (p, len(rows))
    d = {}
    for r in rows:
        k = (int(r['i']), int(r['j']))
        assert k not in d, ('duplicate', p, k)
        assert r['status'] in ('COUNTED', 'UNDECIDED'), (p, k, r['status'])
        if r['status'] == 'COUNTED':
            t = (int(r['minima']), int(r['saddles']), int(r['maxima']))
            r['triple'] = t
        d[k] = r
    assert set(d) == CELLS, p
    return d
def key(p):
    d = {}
    for line in open(p, encoding='utf-8'):
        f = line.strip().split(',')
        if len(f) == 6 and f[0].isdigit():
            d[(int(f[0]), int(f[1]))] = None if f[2] == 'BOUNDARY' else (int(f[3]), int(f[4]), int(f[5]))
    assert set(d) == CELLS
    return d
def s(t): return '%d/%d/%d' % t
def main(a, b, kp=None):
    A, B = load(a), load(b)
    K = key(kp) if kp else None
    out = {'both': Counter(), 'conflict': [], 'only_positive': Counter(), 'only_check': Counter(),
           'neither': 0, 'positive_hist': Counter(), 'check_hist': Counter(),
           'positive_reasons': Counter(), 'check_reasons': Counter(), 'euler_violations': []}
    if K is not None:
        out['key'] = {'positive_agree': 0, 'positive_disagree': [], 'positive_on_boundary': [],
                      'check_agree': 0, 'check_disagree': [], 'check_on_boundary': [],
                      'boundary_cells': sum(1 for v in K.values() if v is None)}
    for k in sorted(CELLS):
        ra, rb = A[k], B[k]
        ca, cb = ra['status'] == 'COUNTED', rb['status'] == 'COUNTED'
        for name, r, c in (('positive', ra, ca), ('check', rb, cb)):
            if c:
                out[name + '_hist'][s(r['triple'])] += 1
                m, sd, M = r['triple']
                if m - sd + M != 0: out['euler_violations'].append([name, k[0], k[1], s(r['triple'])])
                if K is not None:
                    if K[k] is None: out['key'][name + '_on_boundary'].append([k[0], k[1], s(r['triple'])])
                    elif K[k] == r['triple']: out['key'][name + '_agree'] += 1
                    else: out['key'][name + '_disagree'].append([k[0], k[1], s(r['triple']), s(K[k])])
            else:
                out[name + '_reasons'][r['reason']] += 1
        if ca and cb:
            if ra['triple'] == rb['triple']: out['both'][s(ra['triple'])] += 1
            else: out['conflict'].append([k[0], k[1], s(ra['triple']), s(rb['triple'])])
        elif ca: out['only_positive'][s(ra['triple'])] += 1
        elif cb: out['only_check'][s(rb['triple'])] += 1
        else: out['neither'] += 1
    out = {k: (dict(v) if isinstance(v, Counter) else v) for k, v in out.items()}
    json.dump(out, sys.stdout, indent=1, sort_keys=True); print()
if __name__ == '__main__': main(*sys.argv[1:])
