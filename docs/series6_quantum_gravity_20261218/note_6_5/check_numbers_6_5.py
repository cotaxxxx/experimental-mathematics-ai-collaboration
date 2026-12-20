"""Audit: recompute every count quoted in the 6-5 JA draft from the result CSVs. Usage: python3 -I check_numbers_6_5.py RESULT_DIR"""
import csv, sys, collections
R = sys.argv[1]
F = ('h', 'p_plus', 'p_minus', 'i_plus', 'i_minus')
def load(p):
    return {(int(r['i']), int(r['j'])): r for r in csv.DictReader(open(p, newline=''))}
T = lambda r: tuple(int(r[k]) for k in F)
GM, GC = load(f'{R}/primary_cells_main.csv'), load(f'{R}/primary_cells_check.csv')
MM, MC = load(f'{R}/checker_cells_main.csv'), load(f'{R}/checker_cells_check.csv')
K = load(f'{R}/answer_key/ANSWER_KEY_6_5_CHECK_GAMMA0.csv')
FP = {(int(r['i']), int(r['j'])): tuple(int(r[k]) for k in F) for r in csv.DictReader(open(f'{R}/answer_key/FLOAT_PREVIEW_6_5_GAMMA9_2.csv'))}
C = lambda X: {c: T(X[c]) for c in X if X[c]['status'] == 'COUNTED'}
cGM, cGC, cMM, cMC, cK = C(GM), C(GC), C(MM), C(MC), C(K)
claims = []
def ok(name, got, want): claims.append((name, got, want, got == want))
ok('main both', len(set(cGM) & set(cMM)), 2536)
ok('main conflicts', sum(1 for c in set(cGM) & set(cMM) if cGM[c] != cMM[c]), 0)
ok('check both', len(set(cGC) & set(cMC)), 867)
ok('check conflicts', sum(1 for c in set(cGC) & set(cMC) if cGC[c] != cMC[c]), 0)
ok('primary main counted', len(cGM), 2539); ok('checker main counted', len(cMM), 3484)
ok('primary check counted', len(cGC), 871); ok('checker check counted', len(cMC), 3436)
ok('key counted', len(cK), 3773)
ok('key reasons', dict(collections.Counter(K[c]['reason'] for c in K if c not in cK)), {'KEY_TUPLES': 241, 'KEY_SPECIAL': 60, 'KEY_DEGENERATE': 22})
for nm, X in (('primary', cGC), ('checker', cMC)):
    ok(nm + ' differs from key', sum(1 for c in X if c in cK and X[c] != cK[c]), 0)
    ok(nm + ' counted where KEY_TUPLES', sum(1 for c in X if K[c]['reason'] == 'KEY_TUPLES'), 0)
    sp = [c for c in X if K[c]['reason'] == 'KEY_SPECIAL']
    ok(nm + ' special same', sum(1 for c in sp if T(K[c]) == X[c]), {'primary': 23, 'checker': 50}[nm])
    ok(nm + ' special count', len(sp), {'primary': 23, 'checker': 50}[nm])
    ok(nm + ' degenerate counted', sum(1 for c in X if K[c]['reason'] == 'KEY_DEGENERATE'), {'primary': 0, 'checker': 21}[nm])
    ok(nm + ' undecided where key counts', sum(1 for c in cK if c not in X), {'primary': 2925, 'checker': 408}[nm])
deg = [c for c in cMC if K[c]['reason'] == 'KEY_DEGENERATE']
ok('degenerate band tuples', {cMC[c] for c in deg}, {(0, 0, 2, 0, 1)})
ok('degenerate band i range', (min(c[0] for c in deg), max(c[0] for c in deg)), (4, 8))
ok('degenerate band j range', (min(c[1] for c in deg), max(c[1] for c in deg)), (47, 63))
for nm, X in (('primary', cGM), ('checker', cMM)):
    ok(nm + ' vs float preview', sum(1 for c in X if FP[c] != X[c]), 0)
U = {}
for c in GM:
    t = cGM.get(c) or cMM.get(c)
    if t: U[c] = t
ok('main union counted', len(U), 3487)
ok('main both undecided', 4096 - len(U), 609)
ok('main union tuples', dict(collections.Counter(U.values())), {(0,0,0,0,0): 1462, (0,0,0,0,2): 1063, (0,0,2,0,1): 743, (2,1,1,1,1): 189, (0,0,2,2,1): 14, (0,0,0,2,2): 12, (0,2,2,1,1): 4})
ok('main primary tuples', dict(collections.Counter(cGM.values())), {(2,1,1,1,1): 135, (0,2,2,1,1): 3, (0,0,2,0,1): 15, (0,0,0,2,2): 4, (0,0,0,0,2): 924, (0,0,0,0,0): 1458})
ok('main checker tuples', dict(collections.Counter(cMM.values())), {(2,1,1,1,1): 189, (0,2,2,1,1): 2, (0,0,2,2,1): 14, (0,0,2,0,1): 742, (0,0,0,2,2): 12, (0,0,0,0,2): 1063, (0,0,0,0,0): 1462})
ok('primary only main', sorted(c for c in cGM if c not in cMM), [(9, 0), (9, 1), (9, 20)])
ok('checker only main', sum(1 for c in cMM if c not in cGM), 948)
ok('key tuples', dict(collections.Counter(cK.values())), {(2,1,1,1,1): 1104, (0,2,2,1,1): 31, (0,0,2,2,1): 48, (0,0,2,0,1): 2494, (0,0,0,2,2): 12, (0,0,0,0,2): 77, (0,0,0,0,0): 7})
ok('check primary tuples', dict(collections.Counter(cGC.values())), {(2,1,1,1,1): 816, (0,2,2,1,1): 7, (0,0,0,2,2): 1, (0,0,0,0,2): 40, (0,0,0,0,0): 7})
ok('check checker tuples', dict(collections.Counter(cMC.values())), {(2,1,1,1,1): 1090, (0,2,2,1,1): 15, (0,0,2,2,1): 21, (0,0,2,0,1): 2218, (0,0,0,2,2): 11, (0,0,0,0,2): 74, (0,0,0,0,0): 7})
UC = {c: (cGC.get(c) or cMC.get(c)) for c in GC if (cGC.get(c) or cMC.get(c))}
ok('check union (2,1,1,1,1)', sum(1 for t in UC.values() if t == (2,1,1,1,1)), 1094)
ok('check union (0,0,2,0,1)', sum(1 for t in UC.values() if t == (0,0,2,0,1)), 2218)
h2 = [c for c in U if U[c][0] == 2]
ok('main horizon i max / j max', (max(c[0] for c in h2), max(c[1] for c in h2)), (7, 42))
h2c = [c for c in UC if UC[c][0] == 2]
ok('check horizon i max', max(c[0] for c in h2c), 38)
b = [c for c in U if U[c] == (0,0,2,0,1)]
ok('main (0,0,2,0,1) i/j range', (min(c[0] for c in b), max(c[0] for c in b), min(c[1] for c in b)), (2, 31, 10))
allc = list(cGM.items()) + list(cMM.items()) + list(cGC.items()) + list(cMC.items())
ok('parity: horizonless p even, horizon p=1', sum(1 for c, t in allc if (t[0] == 0 and (t[1] % 2 or t[2] % 2)) or (t[0] == 2 and (t[1], t[2]) != (1, 1))), 0)
ok('h values', sorted({t[0] for c, t in allc}), [0, 2])
ok('a=0 symmetric', sum(1 for c, t in allc if c[1] == 0 and (t[1] != t[2] or t[3] != t[4])), 0)
ok('kerr col counted (Gm,Gc,Mm,Mc)', (sum(1 for c in cGM if c[0] == 0), sum(1 for c in cGC if c[0] == 0), sum(1 for c in cMM if c[0] == 0), sum(1 for c in cMC if c[0] == 0)), (0, 9, 21, 36))
ok('kerr col tuples & a<1', all(t == (2,1,1,1,1) and c[1] <= 50 for c, t in allc if c[0] == 0), True)
ok('checker check cols 39-41 all undecided SIGN', all(MC[(i, j)]['status'] != 'COUNTED' and MC[(i, j)]['reason'] == 'SIGN' for i in (39, 40, 41) for j in range(64)), True)
ok('cols 39-41 key counted any', sum(1 for i in (39, 40, 41) for j in range(64) if (i, j) in cK) > 0, True)
row = [U.get((i, 0)) for i in range(64)]
seq = [t for n, t in enumerate(row) if t and (n == 0 or t != next((x for x in reversed(row[:n]) if x), None))]
ok('a=0 row sequence (main)', seq, [(2,1,1,1,1), (0,2,2,1,1), (0,0,0,2,2), (0,0,0,0,0)])
ok('undecided reasons primary main', dict(collections.Counter(GM[c]['reason'] for c in GM if c not in cGM)), {'SIGN': 1237, 'INNER_LIMIT': 286, 'DEPTH': 34})
ok('undecided reasons primary check', dict(collections.Counter(GC[c]['reason'] for c in GC if c not in cGC)), {'SIGN': 2828, 'INNER_LIMIT': 287, 'DEPTH': 110})
ok('undecided reasons checker main', dict(collections.Counter(MM[c]['reason'] for c in MM if c not in cMM)), {'SIGN': 585, 'LIMIT': 17, 'DOMAIN': 10})
ok('undecided reasons checker check', dict(collections.Counter(MC[c]['reason'] for c in MC if c not in cMC)), {'SIGN': 636, 'DOMAIN': 15, 'LIMIT': 9})
ok('percentages', [round(100 * x / 4096, 1) for x in (2539, 3484, 871, 3436)], [62.0, 85.1, 21.3, 83.9])

cols = [(i, j) for i in (39, 40, 41) for j in range(64)]
ok('cols 39-41 key counted', sum(1 for c in cols if c in cK), 169)
ok('cols 39-41 key undecided reasons', dict(collections.Counter(K[c]['reason'] for c in cols if c not in cK)), {'KEY_TUPLES': 18, 'KEY_SPECIAL': 4, 'KEY_DEGENERATE': 1})
ok('main horizonless among union', (sum(1 for t in U.values() if t[0] == 0), round(100 * sum(1 for t in U.values() if t[0] == 0) / len(U), 1)), (3298, 94.6))
ok('KEY_DEGENERATE not counted by checker', [c for c in K if K[c]['reason'] == 'KEY_DEGENERATE' and c not in cMC], [(40, 0)])
ok('primary/checker vs key COUNTED compared', (sum(1 for c in cGC if c in cK), sum(1 for c in cMC if c in cK)), (848, 3365))
ok('check union tuples', dict(collections.Counter(UC.values())), {(2,1,1,1,1): 1094, (0,2,2,1,1): 15, (0,0,2,2,1): 21, (0,0,2,0,1): 2218, (0,0,0,2,2): 11, (0,0,0,0,2): 74, (0,0,0,0,0): 7})
ok('check both undecided', 4096 - len(UC), 656)
ok('trivial share', round(100 * 1818 / 4908, 1), 37.0)
bad = [c for c in claims if not c[3]]
for c in claims: print('OK ' if c[3] else 'BAD', c[0], '' if c[3] else (c[1], c[2]))
print('claims', len(claims), 'bad', len(bad))
