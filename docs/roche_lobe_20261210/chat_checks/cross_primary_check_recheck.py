"""chat の検査：実例 4 の二つの束の研究 PC の結果を突き合わせる。
検算の束の 16 点（solver と reader の台帳の C の有理区間）について：
(1) 監査の mpmath（80 桁、保証なし）の値が両系の区間に入ること。
(2) その μ を含む正の束（場合 W）の GE 版の葉の下界が、検算の区間から言える差の上端を超えないこと（矛盾しないこと）。
使い方: python3 -I cross_primary_check_recheck.py <正の束の runs> <検算の束の runs>
"""
import gzip, json, sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
mp.mp.dps = 80
prim, chk = Path(sys.argv[1]), Path(sys.argv[2])
hx = lambda s: F(float.fromhex(s))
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
def Cref(mu):
    w = 1 - mu; tiny = mp.mpf(10)**-70
    L1 = bis(lambda x: dx(x, mu), w - mp.mpf(1)/2, w - tiny); L2 = bis(lambda x: dx(x, mu), w + tiny, mp.mpf(2)); L3 = bis(lambda x: dx(x, mu), -mu - 1, -mu - mp.mpf(1)/2)
    return [V(L1, mu), V(L2, mu), V(L3, mu), 3 - mu*w, 3 - mu*w]
mpf = lambda q: mp.mpf(q.numerator)/q.denominator
ge = [json.loads(l) for l in gzip.open(prim/'lobe_W'/'LEDGER_W_ge.jsonl.gz', 'rt')]
bad = 0; npts = 0; nleaf = 0
for role in ('lobe_solver', 'lobe_reader'):
    for r in (json.loads(l) for l in open(chk/role/'ledger.jsonl')):
        if 'C' not in r: continue
        mu = F(r['mass'][0]) if isinstance(r['mass'], list) else F(r['mass'])
        C = [(F(a), F(b)) for a, b in r['C']]; R = Cref(mpf(mu)); npts += 1
        if not all(mpf(a) - mp.mpf(10)**-60 <= R[k] <= mpf(b) + mp.mpf(10)**-60 for k, (a, b) in enumerate(C)): bad += 1; print('参照値が区間の外', role, mu)
        if role == 'lobe_solver':
            hi12 = C[0][1] - C[1][0]; hi23 = C[1][1] - C[2][0]; hi34 = C[2][1] - C[3][0]; lo34 = C[2][0] - C[3][1]
            for g in ge:
                a, b = F(g[1], 2**g[0])/2, F(g[1] + 1, 2**g[0])/2
                if not (a <= mu <= b): continue
                form, l12, l34, u34, l23 = g[4], hx(g[5]), hx(g[6]), hx(g[7]), hx(g[8]); nleaf += 1
                lo23 = (mpf(mu)**(mp.mpf(2)/3))*mpf(l23) if form == 'A' else mpf((1 - 2*mu)*l23)
                ok = mu*l12 <= hi12 and mu*l34 <= hi34 and lo34 <= mu*u34 and lo23 <= mpf(hi23) + mp.mpf(10)**-60
                if not ok: bad += 1; print('正の束の葉と両立しない', mu, form)
print('検算の点（solver と reader の合計）', npts, '正の束の葉との照合', nleaf, '違い', bad)
