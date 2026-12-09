"""chat の検査：実例 3 の二つの束の研究 PC の結果を突き合わせる。
(1) 検算の束の 64 点（solver の台帳）を、chat の有理数の判定（星形・円の内外から表の値）と数値の像の数で読み直す。
(2) そのうち正の束の場合 M の根の箱に入る点を、正の束の DEC の葉（GE 版・素朴版）と照合する（点を閉じた葉の箱に含む葉すべて）。
使い方: python3 -I cross_primary_check_recheck.py <正の束の runs> <検算の束の runs>
"""
import gzip, json, sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def star_side(g, y1, y2):
    a = (1 + g) * y1 / (2 * g); b = (1 - g) * y2 / (2 * g)
    t1 = 1 - a * a - b * b; L = t1 ** 3 - 27 * a * a * b * b
    if t1 > 0 and L > 0: return 'in'
    if L == 0 and t1 >= 0: return 'on'
    return 'out'
def cut_side(y1, y2):
    s = y1 * y1 + y2 * y2
    return 'in' if s < 1 else 'out' if s > 1 else 'on'
def numeric_count(g, y1, y2):
    a, b, d = 1 - g, 1 + g, 2 * g
    c = [a * y2, -2 * d + 2 * b * y1, 0, 2 * d + 2 * b * y1, -a * y2]
    while c and abs(c[0]) == 0: c = c[1:]
    n = 0
    for t in np.roots(c):
        if abs(t.imag) < 1e-9:
            t = t.real
            if (1 + y1) + 2 * y2 * t + (1 - y1) * t * t > 1e-12: n += 1
    if y2 == 0 and 1 - y1 > 0: n += 1
    return n

prim, chk = Path(sys.argv[1]), Path(sys.argv[2])
pts = [json.loads(l) for l in open(chk / 'lens_solver' / 'ledger.jsonl')]
pts = [r for r in pts if r['role'] == 'point']
inp = json.loads((prim / 'lens_M' / 'INPUTS.json').read_text())
root = {k: tuple(map(F, v)) for k, v in inp['cases']['M']['root_box'].items()}
def side(lo, hi, k, i):
    w = (hi - lo) / 2 ** k; return lo + w * i, lo + w * (i + 1)
leaves = {}
for ver in ('ge', 'naive'):
    leaves[ver] = []
    for l in gzip.open(prim / 'lens_M' / f'LEDGER_M_{ver}.jsonl.gz', 'rt'):
        L = json.loads(l)
        if L[6] != 'D': continue
        leaves[ver].append((side(*root['gamma'], L[0], L[1]), side(*root['y1'], L[2], L[3]), side(*root['y2'], L[4], L[5]), L[7]))
bad = 0; in_root = 0; matched = {'ge': 0, 'naive': 0}
for r in pts:
    g, u, v = map(F, r['coordinates']); u, v = abs(u), abs(v)
    st, ci = star_side(g, u, v), cut_side(u, v)
    exp = None if 'on' in (st, ci) else 1 + int(ci == 'in') + 2 * int(st == 'in')
    ok = (r['star'], r['circle'], r['count']) == (st, ci, exp)
    num = numeric_count(float(g), float(u), float(v)) if exp is not None else None
    ok = ok and (num == exp)
    if not ok: bad += 1; print('違い', r['coordinates'], (r['star'], r['circle'], r['count']), (st, ci, exp), num)
    if root['gamma'][0] <= g <= root['gamma'][1] and u <= root['y1'][1] and v <= root['y2'][1]:
        in_root += 1
        for ver in ('ge', 'naive'):
            for (g0, g1), (a0, a1), (b0, b1), N in leaves[ver]:
                if g0 <= g <= g1 and a0 <= u <= a1 and b0 <= v <= b1:
                    matched[ver] += 1
                    if N != exp: bad += 1; print('正の束の葉と違う', ver, r['coordinates'], N, exp)
print('検算の 64 点', len(pts), '違い', bad)
print('正の束 M の根の箱に入る点', in_root, '点を含む DEC の葉（重複を含む）', matched)
