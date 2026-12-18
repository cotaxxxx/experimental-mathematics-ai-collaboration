"""Comparison for Experiment 6-1 (chat, committed before any full-run result).
Usage: python3 -I compare_6_1.py PRIMARY.csv CHECK.csv [KEY.csv]
Each CSV has columns i,j,status,h,p_u,p_s,a,m_plus,m_minus,reason (4,096 rows, status COUNTED or UNDECIDED).
Prints a JSON summary: cells counted by both and whether the six numbers agree, cells counted by one only, undecided by
both, the light-ring identity (h = 2: p_u - p_s = 1; h = 0: p_u - p_s = 0; h = 1 never counted) on every counted cell
of each table, tuple counts, undecided reasons, and, with KEY, agreement of each table with the sealed answer
(overclaims = counted where the key is undecided or differs)."""
import csv, json, sys
from collections import Counter
COLS = ('h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus')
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
    if set(rows) != {(i, j) for i in range(64) for j in range(64)}: sys.exit(f'{path}: not 4,096 cells')
    return rows
def bad(t):
    h, pu, ps, a, mp, mm = t
    if min(t) < 0: return True
    if h == 2: return pu - ps != 1
    if h == 0: return pu - ps != 0
    return True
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
    out[name + '_tuples'] = {'/'.join(map(str, t)): n for t, n in sorted(Counter(v[0] for v in T.values() if v[0]).items())}
    out[name + '_identity_violations'] = [[*k, v[0]] for k, v in sorted(T.items()) if v[0] and bad(v[0])]
    out[name + '_undecided_reasons'] = dict(Counter(v[1] for v in T.values() if not v[0]))
if K:
    for name, T in (('primary', P), ('check', C)):
        agree = over = extra = 0
        for k, (t, _) in T.items():
            kt = K[k][0]
            if t is None:
                if kt is not None: extra += 1
            elif kt is not None and t == kt: agree += 1
            else: over += 1
        out[name + '_vs_key'] = {'agree_counted': agree, 'overclaims': over, 'undecided_where_key_counts': extra,
                                 'key_counted': sum(1 for v in K.values() if v[0])}
print(json.dumps(out, indent=1))
