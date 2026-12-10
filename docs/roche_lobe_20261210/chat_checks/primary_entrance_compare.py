"""chat の検査：Claude Code の正の束（実例 4、ee41074）の入口の原票 10 点を、chat の mpmath（90 桁、保証なし）の値と比べる。
GE 版（登録版と r1）：μ·l12 ≤ C1−C2、C3−C4 ∈ μ[l34, u34]、形 A：ε²·l23 ≤ C2−C3、形 B：(1−2μ)·l23 ≤ C2−C3。
素朴版（読めた点）：C の区間に参照値が入るか。
使い方: python3 -I primary_entrance_compare.py <束のディレクトリ>
"""
import json, sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
mp.mp.dps = 90
home = Path(sys.argv[1])
e = json.loads((home/'ENTRANCE_CHECK.json').read_text())
hx = lambda s: mp.mpf(float.fromhex(s))
def dx(x, mu): r1 = x + mu; r2 = x - 1 + mu; return x - (1 - mu)*r1/abs(r1)**3 - mu*r2/abs(r2)**3
def V(x, mu): return x*x + 2*(1 - mu)/abs(x + mu) + 2*mu/abs(x - 1 + mu)
def bis(f, a, b):
    fa = f(a)
    if fa == 0: return a
    for _ in range(320):
        c = (a + b)/2; fc = f(c)
        if (fc < 0) == (fa < 0): a, fa = c, fc
        else: b = c
    return (a + b)/2
def ref(mu):
    w = 1 - mu
    L1 = bis(lambda x: dx(x, mu), w - mp.mpf(1)/2, w - mu**2*mp.mpf(10)**-30 - mp.mpf(10)**-80)
    L2 = bis(lambda x: dx(x, mu), w + mu**2*mp.mpf(10)**-30 + mp.mpf(10)**-80, mp.mpf(2))
    L3 = bis(lambda x: dx(x, mu), -mu - 1, -mu - mp.mpf(1)/2)
    return [V(L1, mu), V(L2, mu), V(L3, mu), 3 - mu*w]
bad = 0
for k, p in e['points'].items():
    mu = mp.mpf(F(p['mu']).numerator)/F(p['mu']).denominator
    C = ref(mu); d12, d23, d34 = C[0] - C[1], C[1] - C[2], C[2] - C[3]
    line = f"{k} μ={mp.nstr(mu, 6)} 形{p['form']}  C1−C2={mp.nstr(d12, 8)} C2−C3={mp.nstr(d23, 8)} C3−C4={mp.nstr(d34, 8)}"
    for v in ('ge', 'ge-r1'):
        g = p[v]
        if not g.get('ok'): line += f" | {v} 読めず"; continue
        c1 = mu*hx(g['l12']) <= d12
        c3 = mu*hx(g['l34']) <= d34 <= mu*hx(g['u34'])
        lo23 = (mp.cbrt(mu)**2*hx(g['l23'])) if p['form'] == 'A' else (1 - 2*mu)*hx(g['l23'])
        c2 = lo23 <= d23 + mp.mpf(10)**-60
        if not (c1 and c2 and c3): bad += 1
        line += f" | {v} {'OK' if c1 and c2 and c3 else 'NG'}"
    for v in ('naive', 'naive-r1'):
        n = p[v]
        if not n.get('ok'): line += f" | {v} 読めず"; continue
        Cs = [hx(x) for x in n['C']]
        inside = all(Cs[2*i] <= C[i] <= Cs[2*i + 1] for i in range(4))
        if not inside: bad += 1
        line += f" | {v} {'OK' if inside else 'NG'}"
    print(line)
print('参照値と合わない記録', bad)
