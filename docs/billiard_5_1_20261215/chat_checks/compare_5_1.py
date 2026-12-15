"""Comparison for Experiment 5-1 (chat, written before any full-run result).
Usage: python3 -I compare_5_1.py PRIMARY.csv CHECK.csv [KEY.csv]
Each CSV has columns i,j,status,n_e,n_h,n_i,reason (4,096 rows, status COUNTED or UNDECIDED).
Prints a JSON summary: cells counted by both and whether the triples agree, cells counted by one only, undecided by
both, the invariant n_h = n_e + n_i with n_h >= 1 on every counted cell of each table, triple counts, and, with KEY,
agreement of each table with the sealed answer (overclaims = counted where the key is undecided or differs)."""
import csv, json, sys
from collections import Counter
def load(path):
    rows = {}
    for r in csv.DictReader(open(path, newline='')):
        k = (int(r['i']), int(r['j']))
        if k in rows: sys.exit(f'duplicate cell {k} in {path}')
        if r['status'] == 'COUNTED':
            t = (int(r['n_e']), int(r['n_h']), int(r['n_i']))
        elif r['status'] == 'UNDECIDED':
            t = None
        else:
            sys.exit(f'bad status {r["status"]!r} in {path}')
        rows[k] = (t, r.get('reason', ''))
    if set(rows) != {(i, j) for i in range(64) for j in range(64)}: sys.exit(f'{path}: not 4,096 cells')
    return rows
P, C = load(sys.argv[1]), load(sys.argv[2])
K = load(sys.argv[3]) if len(sys.argv) > 3 else None
out = {'both_counted': 0, 'conflicts': [], 'primary_only': 0, 'check_only': 0, 'neither': 0}
for k in sorted(P):
    p, c = P[k][0], C[k][0]
    if p and c:
        out['both_counted'] += 1
        if p != c: out['conflicts'].append([*k, p, c])
    elif p: out['primary_only'] += 1
    elif c: out['check_only'] += 1
    else: out['neither'] += 1
for name, T in (('primary', P), ('check', C)):
    out[name + '_triples'] = {'/'.join(map(str, t)): n for t, n in sorted(Counter(v[0] for v in T.values() if v[0]).items())}
    out[name + '_invariant_violations'] = [[*k, v[0]] for k, v in sorted(T.items()) if v[0] and (v[0][1] != v[0][0] + v[0][2] or v[0][1] < 1)]
    out[name + '_undecided_reasons'] = dict(Counter(v[1] for v in T.values() if not v[0]))
if K:
    for name, T in (('primary', P), ('check', C)):
        agree = over = extra = 0
        for k in K:
            kt, t = K[k][0], T[k][0]
            if t and kt == t: agree += 1
            elif t: over += 1
            elif kt: extra += 1
        out[name + '_vs_key'] = {'agree_counted': agree, 'overclaims': over, 'undecided_where_key_counts': extra,
                                 'key_counted': sum(1 for v in K.values() if v[0])}
print(json.dumps(out, indent=1))
