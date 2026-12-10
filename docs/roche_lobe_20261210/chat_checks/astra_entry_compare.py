"""chat の検査：Astra の検算の束（実例 4、0bfc30d）の入口の原票 5 点の C の区間を、chat の mpmath 50 桁の値と比べる（数値、保証なし）。
使い方: python3 -I astra_entry_compare.py <束のディレクトリ>
"""
import json, sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
mp.mp.dps = 90
home = Path(sys.argv[1])
def dx(x, mu): r1 = x + mu; r2 = x - 1 + mu; return x - (1 - mu)*r1/abs(r1)**3 - mu*r2/abs(r2)**3
def V(x, mu): return x*x + 2*(1 - mu)/abs(x + mu) + 2*mu/abs(x - 1 + mu)
def bis(f, a, b):
    fa = f(a)
    if fa == 0: return a   # μ = 1/2 では L1 = 0 が区間の端にある（監査の最初の版はここで誤った値を出した）
    for _ in range(260):
        c = (a + b)/2; fc = f(c)
        if (fc < 0) == (fa < 0): a, fa = c, fc
        else: b = c
    return (a + b)/2
def ref(mu):
    w = 1 - mu
    L1 = bis(lambda x: dx(x, mu), w - mp.mpf(1)/2, w - mp.mpf(10)**-50)
    L2 = bis(lambda x: dx(x, mu), w + mp.mpf(10)**-50, mp.mpf(2))
    L3 = bis(lambda x: dx(x, mu), -mu - 1, -mu - mp.mpf(1)/2)
    return [V(L1, mu), V(L2, mu), V(L3, mu), 3 - mu*w, 3 - mu*w]
bad = 0
for i in range(5):
    r = json.loads((home/'entry_results'/f'point_{i}.json').read_text())
    mu = F(r['mass']); R = ref(mp.mpf(mu.numerator)/mu.denominator)
    for role in ('solver', 'reader'):
        C = r[role]['data']['C']
        for k, (lo, hi) in enumerate(C):
            lo, hi = F(lo), F(hi)
            inside = mp.mpf(lo.numerator)/lo.denominator - mp.mpf(10)**-45 <= R[k] <= mp.mpf(hi.numerator)/hi.denominator + mp.mpf(10)**-45
            if not inside: bad += 1; print('外れ', i, role, k, mp.nstr(R[k], 30))
    print(f"μ={mu}  C={[mp.nstr(c, 18) for c in R]}  {r['status']}")
print('chat の値が両系の区間に入らない箇所', bad)
