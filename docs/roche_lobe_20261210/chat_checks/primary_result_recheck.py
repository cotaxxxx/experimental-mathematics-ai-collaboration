"""chat の検査：実例 4 正の束の研究 PC の結果（GeoEnclosure f706bb2）の台帳を、作り手のコードを使わずに読み直す。
台帳の行：[深さ k, 添字 i, 種類 D/B/O…, 判定の回数, …]。根の箱は μ ∈ [0, 1/2]、箱は [i, i+1]·2^(−k)/2。
GE 版の D 行：[形 A/B, ℓ12, ℓ34, u34, ℓ23]。素朴版の D 行：[C1−C2 の下・上, C2−C3 の下・上, C3−C4 の下・上]。
(1) 敷き詰め：葉の区間を並べ、すき間も重なりもなく [0, 1/2] を覆うこと（有理数）。
(2) GE 版の DEC の葉すべてで、葉の中の 33 点（端の近くを含む）で、記録された下界が監査の mpmath（80 桁、保証なし）の差と矛盾しないこと：
    μ·ℓ12 ≤ C1−C2、μ·ℓ34 ≤ C3−C4 ≤ μ·u34、形 A：μ^(2/3)·ℓ23 ≤ C2−C3、形 B：(1−2μ)·ℓ23 ≤ C2−C3。
(3) 素朴版の DEC の葉から抜き出した葉で、葉の中点での差が、記録された区間に入ること（素朴版の区間は葉の全体の上の包み）。
使い方: python3 -I primary_result_recheck.py <runs ディレクトリ> <W|M> [素朴版で調べる葉の数]
"""
import gzip, json, random, sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
mp.mp.dps = 80
runs, case = Path(sys.argv[1]), sys.argv[2]
nsamp = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
hx = lambda s: mp.mpf(float.fromhex(s))
def dx(x, mu): r1 = x + mu; r2 = x - 1 + mu; return x - (1 - mu)*r1/abs(r1)**3 - mu*r2/abs(r2)**3
def V(x, mu): return x*x + 2*(1 - mu)/abs(x + mu) + 2*mu/abs(x - 1 + mu)
def bis(f, a, b):
    fa = f(a)
    if fa == 0: return a
    for _ in range(300):
        c = (a + b)/2; fc = f(c)
        if (fc < 0) == (fa < 0): a, fa = c, fc
        else: b = c
    return (a + b)/2
def diffs(mu):
    w = 1 - mu; tiny = mp.mpf(10)**-70
    L1 = bis(lambda x: dx(x, mu), w - mp.mpf(1)/2, w - tiny)
    L2 = bis(lambda x: dx(x, mu), w + tiny, mp.mpf(2))
    L3 = bis(lambda x: dx(x, mu), -mu - 1, -mu - mp.mpf(1)/2)
    C = [V(L1, mu), V(L2, mu), V(L3, mu), 3 - mu*w]
    return C[0] - C[1], C[1] - C[2], C[2] - C[3]
total = {}
for ver in ('naive', 'ge', 'naive-r1', 'ge-r1'):
    rows = [json.loads(l) for l in gzip.open(runs/f'lobe_{case}'/f'LEDGER_{case}_{ver}.jsonl.gz', 'rt')]
    iv = sorted((F(r[1], 2**r[0])/2, F(r[1] + 1, 2**r[0])/2, r) for r in rows)
    gaps = sum(1 for a, b in zip(iv, iv[1:]) if a[1] != b[0])
    tiled = iv[0][0] == 0 and iv[-1][1] == F(1, 2) and gaps == 0
    kinds = {}
    for _, _, r in iv: kinds[r[2]] = kinds.get(r[2], 0) + 1
    bad = 0; pts = 0
    dec = [x for x in iv if x[2][2] == 'D']
    if ver.startswith('ge'):
        for a, b, r in dec:
            form, l12, l34, u34, l23 = r[4], hx(r[5]), hx(r[6]), hx(r[7]), hx(r[8])
            for j in range(33):
                u = mp.mpf(j)/32
                mu = (mp.mpf(a.numerator)/a.denominator)*(1 - u) + (mp.mpf(b.numerator)/b.denominator)*u
                if mu == 0: continue
                d12, d23, d34 = diffs(mu); pts += 1
                lo23 = (mp.cbrt(mu)**2*l23) if form == 'A' else (1 - 2*mu)*l23
                ok = mu*l12 <= d12 and mu*l34 <= d34 <= mu*u34 and lo23 <= d23 + mp.mpf(10)**-60
                if not ok: bad += 1; print('合わない', ver, str(a), str(b), form, mp.nstr(mu, 10))
    else:
        rng = random.Random(20261210)
        for a, b, r in rng.sample(dec, min(nsamp, len(dec))):
            mu = (mp.mpf(a.numerator)/a.denominator + mp.mpf(b.numerator)/b.denominator)/2
            d = diffs(mu); pts += 1
            D = [hx(x) for x in r[4:10]]
            ok = all(D[2*k] <= d[k] <= D[2*k + 1] for k in range(3)) and all(D[2*k] > 0 for k in range(3))
            if not ok: bad += 1; print('合わない', ver, str(a), str(b), mp.nstr(mu, 10))
    lo = min((x[0] for x in dec), default=None); hi = max((x[1] for x in dec), default=None)
    print(f"{case} {ver}: 葉 {len(rows)} {kinds} 敷き詰め {'OK' if tiled else 'NG'}（すき間・重なり {gaps}）  DEC の範囲 [{float(lo) if lo is not None else None}, {float(hi) if hi is not None else None}]  調べた点 {pts} 合わない {bad}")
