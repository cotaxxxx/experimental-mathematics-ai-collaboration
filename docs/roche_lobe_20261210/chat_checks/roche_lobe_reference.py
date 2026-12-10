"""chat の検査（数値、保証なし）：制限三体問題で、釣り合い点 L1〜L5 のヤコビ定数 C_i = 2Ω(L_i) の大小。
Ω(x, y) = (x² + y²)/2 + (1−μ)/r1 + μ/r2、重い星を (−μ, 0)、軽い星を (1−μ, 0) に置く。
L1：二つの星の間、L2：軽い星の外側、L3：重い星の外側、L4・L5：正三角形の頂点（C = 3 − μ + μ²）。
小さい μ での展開（設計の目安、文献で要確認）：C1 ≈ 3 + 3^(4/3) μ^(2/3) − 10μ/3、C2 ≈ 3 + 3^(4/3) μ^(2/3) − 14μ/3、C3 ≈ 3 + μ。
使い方: python3 -I roche_lobe_reference.py
"""
import mpmath as mp
mp.mp.dps = 50

def omega(x, mu):
    r1 = abs(x + mu); r2 = abs(x - 1 + mu)
    return x * x / 2 + (1 - mu) / r1 + mu / r2

def dx(x, mu):
    r1 = x + mu; r2 = x - 1 + mu
    return x - (1 - mu) * r1 / abs(r1) ** 3 - mu * r2 / abs(r2) ** 3

def lpoints(mu):
    h = mp.cbrt(mu / 3)
    a = mp.findroot(lambda x: dx(x, mu), (-mu + 1e-30 + mp.mpf('1e-40'), 1 - mu - mp.mpf('1e-40')), solver='anderson') if False else None
    L1 = mp.findroot(lambda x: dx(x, mu), [1 - mu - h * 1.5, 1 - mu - h * 0.5], solver='bisect') if mu < 0.4 else mp.findroot(lambda x: dx(x, mu), [-mu + mp.mpf('1e-6'), 1 - mu - mp.mpf('1e-6')], solver='bisect')
    L2 = mp.findroot(lambda x: dx(x, mu), [1 - mu + h * 0.3, 1 - mu + 2 * h + mp.mpf('0.5')], solver='bisect')
    L3 = mp.findroot(lambda x: dx(x, mu), [-mu - 2, -mu - mp.mpf('1e-6')], solver='bisect')
    return L1, L2, L3

worst = {}
grid = [mp.mpf(10) ** (-k) for k in range(12, 1, -1)] + [mp.mpf(i) / 100 for i in range(2, 50)] + [mp.mpf('0.499'), mp.mpf('0.49999'), mp.mpf('0.5')]
ok = True
for mu in grid:
    L1, L2, L3 = lpoints(mu)
    assert -mu < L1 < 1 - mu < L2 and L3 < -mu
    C = [2 * omega(L, mu) for L in (L1, L2, L3)] + [3 - mu + mu * mu]
    d12, d23, d34 = C[0] - C[1], C[1] - C[2], C[2] - C[3]
    good = d12 > 0 and (d23 > 0 if mu < 0.5 else abs(d23) < mp.mpf('1e-40')) and d34 > 0
    ok &= good
    print(f"mu={mp.nstr(mu, 6):>10}  C1={mp.nstr(C[0], 12)}  C2={mp.nstr(C[1], 12)}  C3={mp.nstr(C[2], 12)}  C4={mp.nstr(C[3], 12)}  C1-C2={mp.nstr(d12, 4)}  C2-C3={mp.nstr(d23, 4)}  C3-C4={mp.nstr(d34, 4)}  {'OK' if good else 'NG'}")
    if mu < mp.mpf('1e-6'):
        e1 = 3 + mp.cbrt(3) ** 4 * mu ** (mp.mpf(2) / 3) - 10 * mu / 3
        e2 = 3 + mp.cbrt(3) ** 4 * mu ** (mp.mpf(2) / 3) - 14 * mu / 3
        print('   展開との差', mp.nstr(C[0] - e1, 3), mp.nstr(C[1] - e2, 3), '  (C1−C2)/μ =', mp.nstr(d12 / mu, 6))
print('全点で順番が成り立つ' if ok else '成り立たない点がある')
