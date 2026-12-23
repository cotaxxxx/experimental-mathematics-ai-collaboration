# 7-3 comparison, fixed before either production result was opened. Exact decimal arithmetic.
# usage: python3 -I compare_7_3.py PRIMARY_DIR CHECK_DIR KEY_CHECK_CSV KEY_MAIN_FLOAT_CSV
import csv, sys, hashlib
from decimal import Decimal as D
from collections import Counter
P, C, KC, KM = sys.argv[1:]
SHA = {P+'/cells_main.csv':'d7aef798154a818ba95f88d437342c0e2bc258a0250faf3ece27a7eae5d326ae', P+'/cells_check.csv':'acf82b06ed35e12d2e0962d188057cab26057bf4eddbd4df96a1f5ab1d361768', P+'/edges_main.csv':'348201667caa37acbc613b0d2213530d6289843654422ba71b93bbbb3834b548',
 C+'/cells_main.csv':'8fd2bcc8e5ceaaa2f2d8aa8dbf2f2e06277f59f87ec23fa4138dbbb6f9c30abd', C+'/cells_check.csv':'b1e737825966c0425e657924a7bae7e08930ae0e485104a7d3f31f47e437a2b3', C+'/edges_main.csv':'8415a8584d89fad8324bbe00ff55cafea8b244802e2911e7a1d454a602ff222a',
 KC:'758a9760b46d1a2ab8b9b87a96408a8e3c63ec2a3add5cad0282dca0975c2fd0', KM:'24831d175336826433517a1358892af5313bc615821f43dba7d4b366e4df6427'}
for f, h in SHA.items(): assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == h, f
print('hashes OK', len(SHA))
grid = [(i, j) for i in range(22) for j in range(184)]
def cells(f):
    r = {(int(x['i']), int(x['j'])): x for x in csv.DictReader(open(f, encoding='utf-8'))}
    assert sorted(r) == grid; return r
def sign_ok(x):
    lo, hi = x['v_lo'], x['v_hi']
    if x['status'] in 'PN':
        a, b = D(lo), D(hi); return a <= b and (a > 0 if x['status'] == 'P' else b < 0)
    return True
stop = 0
for m in ('main', 'check'):
    p, c = cells(f'{P}/cells_{m}.csv'), cells(f'{C}/cells_{m}.csv')
    print(f'\n== {m}'); print('primary', dict(Counter(x['status'] for x in p.values()))); print('checker', dict(Counter(x['status'] for x in c.values())))
    print('U reasons primary', dict(Counter(x['reason'][:60] for x in p.values() if x['status'] == 'U'))); print('U reasons checker', dict(Counter(x['reason'][:60] for x in c.values() if x['status'] == 'U')))
    bad = [k for k in grid if not sign_ok(p[k]) or not sign_ok(c[k])]
    pair = Counter((p[k]['status'], c[k]['status']) for k in grid); print('pairs (primary, checker)', dict(sorted(pair.items())))
    pn = [k for k in grid if {p[k]['status'], c[k]['status']} == {'P', 'N'}]
    dis = [k for k in grid if p[k]['status'] == c[k]['status'] in ('P', 'N') and (D(p[k]['v_lo']) > D(c[k]['v_hi']) or D(c[k]['v_lo']) > D(p[k]['v_hi']))]
    vx = [k for k in grid if (p[k]['status'] in 'PN' and c[k]['status'] == 'X') or (c[k]['status'] in 'PN' and p[k]['status'] == 'X')]
    print('rule 1: P/N conflicts', len(pn), pn[:5], '| disjoint V intervals', len(dis), dis[:5], '| sign/interval inconsistencies', len(bad)); stop += len(pn) + len(dis) + len(bad)
    print('rule 3: valley vs X', len(vx), vx)
    for lab in 'PN': print(f'{lab}: at least one', sum(lab in (p[k]['status'], c[k]['status']) for k in grid), 'both', sum(p[k]['status'] == c[k]['status'] == lab for k in grid))
    if m == 'check':
        key = {(int(x['i']), int(x['j'])): x['label'] for x in csv.DictReader(open(KC))}
        for n, r in (('primary', p), ('checker', c)):
            t = Counter((key[k], r[k]['status']) for k in grid); print('key vs', n, dict(sorted(t.items())))
            w = [k for k in grid if r[k]['status'] != 'U' and r[k]['status'] != key[k]]; print('rule 4: wrong', len(w), w[:5]); stop += len(w)
            print('   undecided although the key is P/N/X', [k for k in grid if r[k]['status'] == 'U' and key[k] in 'PNX'][:20])
    else:
        key = {(int(x['i']), int(x['j'])): x for x in csv.DictReader(open(KM))}
        for n, r in (('primary', p), ('checker', c)):
            t = Counter((key[k]['label'], r[k]['status']) for k in grid); print('float key (reference only) vs', n, dict(sorted(t.items())))
        d = [(abs(float(key[k]['v_e-36']) - float((D(p[k]['v_lo']) + D(p[k]['v_hi'])) / 2)), k) for k in grid if p[k]['status'] in 'PN' and key[k]['v_e-36']]
        print('max |float key - primary midpoint|', max(d) if d else None)
def edges(f): return {int(x['i']): x for x in csv.DictReader(open(f, encoding='utf-8'))}
a, b = edges(P+'/edges_main.csv'), edges(C+'/edges_main.csv'); assert sorted(a) == sorted(b) == list(range(22)); print('\n== g_zero')
for i in range(22):
    x, y = a[i], b[i]
    if x['zero_lo'] and y['zero_lo']:
        dj = D(x['zero_lo']) > D(y['zero_hi']) or D(y['zero_lo']) > D(x['zero_hi']); stop += dj; r = 'DISJOINT' if dj else 'overlap'
    else: r = 'one or both blank'
    print(i, x['zero_lo'], x['zero_hi'], '|', y['zero_lo'], y['zero_hi'], '|', r, '|', y['reason'][-90:])
print('\nSTOP: disagreements' if stop else '\nNO DISAGREEMENT', stop)
