"""Comparison for Experiment 6-4 (chat, committed before any full-run result). Adapted from compare_6_3.py.
Usage:
  python3 -I compare_6_4.py PRIMARY.csv CHECK.csv [KEY.csv]     (a plane of 4,096 cells)
Each CSV has columns i,j,status,k,e90,e60,e45 (and optionally reason); status is COUNTED or UNDECIDED.
Prints a JSON summary: cells counted by both and whether the six numbers agree, cells counted by one only, undecided by
both, the identity of design section 3 item 7 (k in {0,1}, e in {0,1}, k = 0 => all e = 0, e45 <= e60 <= e90) on every
counted cell of each table, tuple counts, undecided reasons, and, with KEY, agreement with the sealed answer. Unlike 6-1, the
key comparison reports separately the cells counted with a value different from the key ('differs_from_key') and the
cells counted where the key is undecided ('counted_where_key_undecided'); 'overclaims' is their sum, as in 6-1 and 6-2."""
import csv, json, sys
from collections import Counter
COLS = ('k', 'e90', 'e60', 'e45')
PLANE = {(i, j) for i in range(64) for j in range(64)}
LINE = {(i, 0) for i in range(64)}
def load(path):
    rows = {}
    for r in csv.DictReader(open(path, newline='')):
        k = (int(r['i']), int(r['j']))
        if k in rows: sys.exit(f'duplicate cell {k} in {path}')
        if r['status'] == 'COUNTED':
            t = tuple(int(r[c]) for c in COLS)
        elif r['status'] == 'UNDECIDED':
            t = None
        else:
            sys.exit(f'bad status {r["status"]!r} in {path}')
        rows[k] = (t, r.get('reason', ''))
    if set(rows) != PLANE: sys.exit(f'{path}: not 4,096 plane cells')
    return rows
def bad(t):
    k, e90, e60, e45 = t
    if any(x not in (0, 1) for x in t): return True
    if k == 0 and (e90 or e60 or e45): return True
    return not (e45 <= e60 <= e90)
P, C = load(sys.argv[1]), load(sys.argv[2])
if set(P) != set(C): sys.exit('the two tables have different shapes')
K = load(sys.argv[3]) if len(sys.argv) > 3 else None
if K and set(K) != set(P): sys.exit('the key has a different shape')
out = {'cells': len(P), 'both_counted': 0, 'conflicts': [], 'primary_only': 0, 'check_only': 0, 'neither': 0}
for k in sorted(P):
    p, c = P[k][0], C[k][0]
    if p and c:
        out['both_counted'] += 1
        if p != c: out['conflicts'].append([*k, p, c])
    elif p: out['primary_only'] += 1
    elif c: out['check_only'] += 1
    else: out['neither'] += 1
for name, T in (('primary', P), ('check', C)):
    out[name + '_tuples'] = {'/'.join(map(str, t)): n for t, n in sorted(Counter(v[0] for v in T.values() if v[0]).items())}
    out[name + '_identity_violations'] = [[*k, v[0]] for k, v in sorted(T.items()) if v[0] and bad(v[0])]
    out[name + '_undecided_reasons'] = dict(Counter(v[1] for v in T.values() if not v[0]))
if K:
    for name, T in (('primary', P), ('check', C)):
        agree = differs = where_undecided = extra = 0
        for k, (t, _) in T.items():
            kt = K[k][0]
            if t is None:
                if kt is not None: extra += 1
            elif kt is None: where_undecided += 1
            elif t == kt: agree += 1
            else: differs += 1
        out[name + '_vs_key'] = {'agree_counted': agree, 'differs_from_key': differs,
                                 'counted_where_key_undecided': where_undecided,
                                 'overclaims': differs + where_undecided, 'undecided_where_key_counts': extra,
                                 'key_counted': sum(1 for v in K.values() if v[0])}
print(json.dumps(out, indent=1))
