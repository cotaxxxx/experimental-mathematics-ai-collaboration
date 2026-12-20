"""Comparison for Experiment 6-5 (audit; committed before any full-run result). Adapted from compare_6_4.py.
Usage:
  python3 -I compare_6_5.py PRIMARY.csv CHECK.csv [KEY.csv]     (a plane of 4,096 cells)
Bundle CSVs: columns i,j,status,h,p_plus,p_minus,i_plus,i_minus,reason; status COUNTED (five numbers) or UNDECIDED
(numbers empty). The key (make_answer_key_6_5.py) has the same columns; its UNDECIDED rows carry a reason
KEY_TUPLES (two points of the closed cell have different tuples: proved), KEY_DEGENERATE (a degenerate point within the
tolerances) or KEY_SPECIAL (numbers = the tuple of 5 x 5 exact interior samples and of the four edges; not claimed for the
whole cell).
Prints a JSON summary: cells counted by both and whether the five numbers agree, cells counted by one only, undecided by
both, tuple counts, undecided reasons, values that are not non-negative integers, and, with KEY, per bundle:
  agree_counted / differs_from_key            bundle COUNTED, key COUNTED
  counted_where_key_tuples                    bundle COUNTED where the key proves the tuple is not constant (an error)
  counted_where_key_degenerate                bundle COUNTED where the key found a degenerate point (to examine)
  counted_where_key_special_same / _differs   bundle COUNTED where the key is KEY_SPECIAL (_differs is an error: the
                                              key's exact samples contradict the bundle's claim)
  undecided_where_key_counts
'overclaims' = differs_from_key + counted_where_key_tuples + counted_where_key_special_differs (proved errors)."""
import csv, json, sys
from collections import Counter
COLS = ('h', 'p_plus', 'p_minus', 'i_plus', 'i_minus')
PLANE = {(i, j) for i in range(64) for j in range(64)}
def load(path, key=False):
    rows = {}
    for r in csv.DictReader(open(path, newline='')):
        k = (int(r['i']), int(r['j']))
        if k in rows: sys.exit(f'duplicate cell {k} in {path}')
        st, reason = r['status'], r.get('reason', '') or ''
        has = all(r[c] != '' for c in COLS)
        if st == 'COUNTED':
            if not has: sys.exit(f'{path}: COUNTED cell {k} without numbers')
            t = tuple(int(r[c]) for c in COLS)
        elif st == 'UNDECIDED':
            if has and not (key and reason == 'KEY_SPECIAL'):
                sys.exit(f'{path}: UNDECIDED cell {k} with numbers')
            t = tuple(int(r[c]) for c in COLS) if has else None
        else:
            sys.exit(f'bad status {st!r} in {path}')
        rows[k] = (st, t, reason)
    if set(rows) != PLANE: sys.exit(f'{path}: not 4,096 plane cells')
    return rows
P, C = load(sys.argv[1]), load(sys.argv[2])
K = load(sys.argv[3], key=True) if len(sys.argv) > 3 else None
out = {'cells': len(P), 'both_counted': 0, 'conflicts': [], 'primary_only': 0, 'check_only': 0, 'neither': 0}
for k in sorted(P):
    p = P[k][1] if P[k][0] == 'COUNTED' else None
    c = C[k][1] if C[k][0] == 'COUNTED' else None
    if p and c:
        out['both_counted'] += 1
        if p != c: out['conflicts'].append([*k, p, c])
    elif p: out['primary_only'] += 1
    elif c: out['check_only'] += 1
    else: out['neither'] += 1
for name, T in (('primary', P), ('check', C)):
    cnt = [v[1] for v in T.values() if v[0] == 'COUNTED']
    out[name + '_counted'] = len(cnt)
    out[name + '_tuples'] = {'/'.join(map(str, t)): n for t, n in sorted(Counter(cnt).items())}
    out[name + '_bad_values'] = [[*k, v[1]] for k, v in sorted(T.items()) if v[0] == 'COUNTED' and min(v[1]) < 0]
    out[name + '_undecided_reasons'] = dict(Counter(v[2] for v in T.values() if v[0] == 'UNDECIDED'))
if K:
    out['key_status'] = dict(Counter(v[0] if v[0] == 'COUNTED' else v[2] for v in K.values()))
    for name, T in (('primary', P), ('check', C)):
        r = Counter(); lists = {'differs_from_key': [], 'counted_where_key_tuples': [], 'counted_where_key_special_differs': [],
                                'counted_where_key_degenerate': []}
        for k, (st, t, _) in sorted(T.items()):
            kst, kt, kr = K[k]
            if st != 'COUNTED':
                if kst == 'COUNTED': r['undecided_where_key_counts'] += 1
                continue
            if kst == 'COUNTED':
                if t == kt: r['agree_counted'] += 1
                else: r['differs_from_key'] += 1; lists['differs_from_key'].append([*k, t, kt])
            elif kr == 'KEY_TUPLES':
                r['counted_where_key_tuples'] += 1; lists['counted_where_key_tuples'].append([*k, t])
            elif kr == 'KEY_DEGENERATE':
                r['counted_where_key_degenerate'] += 1; lists['counted_where_key_degenerate'].append([*k, t])
            elif kr == 'KEY_SPECIAL':
                if t == kt: r['counted_where_key_special_same'] += 1
                else: r['counted_where_key_special_differs'] += 1; lists['counted_where_key_special_differs'].append([*k, t, kt])
            else:
                sys.exit(f'unknown key reason {kr!r}')
        res = {x: r[x] for x in ('agree_counted', 'differs_from_key', 'counted_where_key_tuples', 'counted_where_key_degenerate',
                                 'counted_where_key_special_same', 'counted_where_key_special_differs', 'undecided_where_key_counts')}
        res['overclaims'] = res['differs_from_key'] + res['counted_where_key_tuples'] + res['counted_where_key_special_differs']
        res['lists'] = lists
        out[name + '_vs_key'] = res
print(json.dumps(out, indent=1))
