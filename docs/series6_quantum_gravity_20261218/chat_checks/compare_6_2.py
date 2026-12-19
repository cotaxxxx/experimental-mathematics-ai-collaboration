"""Comparison for Experiment 6-2 (chat, committed before any production result).
Usage: python3 -I compare_6_2.py PRIMARY.csv CHECK.csv [KEY.csv]
Each CSV has columns i,j,status,n,r_pp,r_pm,r_mm,c_p,c_m,W,reason (4,096 rows; status COUNTED or UNDECIDED; W may be empty).
Prints JSON: cells counted by both and whether the six counts agree, cells counted by one only, undecided by both,
internal consistency (n = r_pp + r_pm + r_mm + c_p + c_m; all counts >= 0), the index identity
r_pp + r_mm + c_p + c_m - r_pm = W where W is given, W agreement between the bundles, tuple counts,
undecided reasons, and, with KEY, agreement with the sealed answer (overclaims = counted where the key is undecided
or differs)."""
import csv, json, sys
from collections import Counter
COLS = ('n', 'r_pp', 'r_pm', 'r_mm', 'c_p', 'c_m')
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
        W = int(r['W']) if r.get('W', '') not in ('', None) else None
        rows[k] = (t, W, r.get('reason', ''))
    if set(rows) != {(i, j) for i in range(64) for j in range(64)}: sys.exit(f'{path}: not 4,096 cells')
    return rows
def bad(t):
    n, a, b, c, d, e = t
    return min(t) < 0 or n != a + b + c + d + e
P, C = load(sys.argv[1]), load(sys.argv[2])
K = load(sys.argv[3]) if len(sys.argv) > 3 else None
out = {'both_counted': 0, 'conflicts': [], 'primary_only': 0, 'check_only': 0, 'neither': 0, 'W_conflicts': []}
for k in sorted(P):
    p, c = P[k][0], C[k][0]
    if p and c:
        out['both_counted'] += 1
        if p != c: out['conflicts'].append([*k, p, c])
    elif p: out['primary_only'] += 1
    elif c: out['check_only'] += 1
    else: out['neither'] += 1
    if P[k][1] is not None and C[k][1] is not None and P[k][1] != C[k][1]:
        out['W_conflicts'].append([*k, P[k][1], C[k][1]])
for name, T in (('primary', P), ('check', C)):
    out[name + '_tuples'] = {'/'.join(map(str, t)): n for t, n in sorted(Counter(v[0] for v in T.values() if v[0]).items())}
    out[name + '_inconsistent'] = [[*k, v[0]] for k, v in sorted(T.items()) if v[0] and bad(v[0])]
    out[name + '_identity_violations'] = [[*k, v[0], v[1]] for k, v in sorted(T.items())
                                          if v[0] and v[1] is not None and v[0][1] + v[0][3] + v[0][4] + v[0][5] - v[0][2] != v[1]]
    out[name + '_W_given'] = sum(1 for v in T.values() if v[0] and v[1] is not None)
    out[name + '_undecided_reasons'] = dict(Counter(v[2] for v in T.values() if not v[0]))
if K:
    for name, T in (('primary', P), ('check', C)):
        agree = over = extra = 0
        for k, (t, _, _) in T.items():
            kt = K[k][0]
            if t is None:
                if kt is not None: extra += 1
            elif kt is not None and t == kt: agree += 1
            else: over += 1
        out[name + '_vs_key'] = {'agree_counted': agree, 'overclaims': over, 'undecided_where_key_counts': extra,
                                 'key_counted': sum(1 for v in K.values() if v[0])}
print(json.dumps(out, indent=1))
