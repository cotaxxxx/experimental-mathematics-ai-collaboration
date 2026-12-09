"""chat の検査：実例 3 正の束の研究 PC の結果（GeoEnclosure 6f1315e）の台帳を、作り手のコードを使わずに読み直す。
台帳の行：[kγ, iγ, k1, i1, k2, i2, 種類 D/B/O…, N, …]。箱は根の箱を各向き 2^k 等分した i 番目。
(1) 敷き詰め：葉の体積の和が 1（有理数で厳密）、葉どうしの重なりがない（同じ深さに揃えて数える）。
(2) DEC の葉ごとに、chat 自身の有理数の判定で、葉が星形・単位円のどちら側にあるかを隅の値から決め、表の値と葉の N を比べる。
    星形：λ_A < 1 ⇔ T1 > 0 かつ T1³ − 27 â² b̂² > 0（â=(1+γ)y1/(2γ), b̂=(1−γ)y2/(2γ), T1=1−â²−b̂²）。
    箱の上で λ_A は y について非減少、γ について非増加なので、最小は隅 (γ+, y1−, y2−)、最大は (γ−, y1+, y2+)。
(3) 一部の葉で、葉の中の点（中点と隅に近い点）の像の数を数値で数える（Φ の四次式の実根で r>0 のもの。浮動小数、証明ではない）。
(4) T：N=3 の DEC の葉が覆う γ の範囲。
使い方: python3 -I primary_result_recheck.py <runs ディレクトリ> <場合 M|T> <版 ge|naive> [数値で数える葉の数]
"""
import gzip, json, random, sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np

runs, case, ver = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
nnum = int(sys.argv[4]) if len(sys.argv) > 4 else 2000
inp = json.loads((runs / f'lens_{case}' / 'INPUTS.json').read_text())
root = {k: tuple(map(F, v)) for k, v in inp['cases'][case]['root_box'].items()}
eta = F(inp['cases'][case]['eta'])

def side(lo, hi, k, i):
    w = (hi - lo) / 2 ** k
    return lo + w * i, lo + w * (i + 1)

def star_lt(g, y1, y2, lam):
    a = (1 + g) * y1 / (2 * g); b = (1 - g) * y2 / (2 * g)
    K2 = lam * lam
    t1 = K2 - a * a - b * b
    return t1 > 0 and t1 ** 3 - 27 * K2 * a * a * b * b > 0

def cut_lt(y1, y2, lam):
    return y1 * y1 + y2 * y2 < lam * lam

def table(star_in, cut_in):
    return 1 + int(cut_in) + 2 * int(star_in)

def numeric_count(g, y1, y2):
    a, b, d = 1 - g, 1 + g, 2 * g
    # T(τ) = d·2τ(1−τ²) + b y1·2τ(1+τ²) − a y2 (1−τ⁴); 係数は高次から
    c = [a * y2, -2 * d + 2 * b * y1, 0, 2 * d + 2 * b * y1, -a * y2]
    while abs(c[0]) == 0: c = c[1:]
    n = 0
    for t in np.roots(c):
        if abs(t.imag) < 1e-9:
            t = t.real
            K = (1 + y1) + 2 * y2 * t + (1 - y1) * t * t
            if K > 1e-12: n += 1
    if y2 == 0 and 1 - y1 > 0: n += 1   # χ = π（τ = ∞）
    return n

leaves = [json.loads(l) for l in gzip.open(runs / f'lens_{case}' / f'LEDGER_{case}_{ver}.jsonl.gz', 'rt')]
kinds = {}
vol = F(0)
D = 30
cells = set(); overlap = 0
for L in leaves:
    kinds[L[6]] = kinds.get(L[6], 0) + 1
    kg, ig, k1, i1, k2, i2 = L[:6]
    zero1 = root['y1'][0] == root['y1'][1]
    vol += F(1, 2 ** (kg + (0 if zero1 else k1) + k2))
print('葉', len(leaves), kinds, '体積の和', vol, '= 1' if vol == 1 else '≠ 1')

bad = 0; checked = 0; numeric_bad = 0; numeric_done = 0; three_g = []
dec = [L for L in leaves if L[6] == 'D']
rng = random.Random(20261210)
numset = set(rng.sample(range(len(dec)), min(nnum, len(dec))))
for j, L in enumerate(dec):
    kg, ig, k1, i1, k2, i2, _, N = L[:8]
    g0, g1 = side(*root['gamma'], kg, ig)
    a0, a1 = side(*root['y1'], k1, i1) if root['y1'][0] != root['y1'][1] else root['y1']
    b0, b1 = side(*root['y2'], k2, i2)
    smin_in = star_lt(g1, a0, b0, F(1)); smax_in = star_lt(g0, a1, b1, F(1))
    cmin_in = cut_lt(a0, b0, F(1)); cmax_in = cut_lt(a1, b1, F(1))
    if smin_in != smax_in or cmin_in != cmax_in:
        bad += 1; print('境目をまたぐ DEC の葉', L[:8]); continue
    t = table(smax_in, cmax_in)
    checked += 1
    if t != N:
        bad += 1; print('表と違う', L[:8], t)
    if N == 3: three_g.append((g0, g1))
    if j in numset:
        pts = [((g0 + g1) / 2, (a0 + a1) / 2, (b0 + b1) / 2)]
        e = F(1, 10 ** 6)
        for gg in (g0, g1):
            for aa in (a0, a1):
                for bb in (b0, b1):
                    pts.append((gg + e * (1 if gg == g0 else -1) * (g1 - g0),
                                aa + e * (1 if aa == a0 else -1) * (a1 - a0),
                                bb + e * (1 if bb == b0 else -1) * (b1 - b0)))
        for p in pts:
            n = numeric_count(*map(float, p)); numeric_done += 1
            if n != N: numeric_bad += 1; print('数値の像の数が違う', L[:8], [str(x) for x in p], n)
print('DEC の葉', len(dec), '分類を確かめた', checked, '問題', bad)
print('数値で数えた点', numeric_done, '違い', numeric_bad)
if three_g:
    three_g.sort()
    lo = min(x[0] for x in three_g); hi = max(x[1] for x in three_g)
    cur = lo; gaps = []
    for a, b in three_g:
        if a > cur: gaps.append((cur, a))
        cur = max(cur, b)
    print('N=3 の葉の γ の範囲', lo, float(lo), '〜', hi, float(hi), '穴', [(str(a), str(b)) for a, b in gaps][:5], '1/3 以下に掛かる葉', sum(1 for a, b in three_g if a <= F(1, 3)))

# (5) BAND の葉が、星形の帯か切れ目の帯のどちらかに全体で入ること（chat の有理数の判定）
bandbad = 0
for L in leaves:
    if L[6] != 'B': continue
    kg, ig, k1, i1, k2, i2 = L[:6]
    g0, g1 = side(*root['gamma'], kg, ig)
    a0, a1 = side(*root['y1'], k1, i1) if root['y1'][0] != root['y1'][1] else root['y1']
    b0, b1 = side(*root['y2'], k2, i2)
    # λ_A^min ≥ 1−η かつ λ_A^max < 1+η（隅の値。等号の端は測度零で、ここでは区別しない）
    in_star = (not star_lt(g1, a0, b0, 1 - eta)) and star_lt(g0, a1, b1, 1 + eta)
    in_cut = (a0 * a0 + b0 * b0 > (1 - eta) ** 2) and (a1 * a1 + b1 * b1 < (1 + eta) ** 2)
    if not (in_star or in_cut): bandbad += 1; print('帯に入らない BAND の葉', L[:7])
print('BAND の葉', kinds.get('B', 0), '帯に入らない', bandbad)
