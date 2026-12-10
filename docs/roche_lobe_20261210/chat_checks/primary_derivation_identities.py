"""chat の検査：Claude Code の正の束（実例 4、GeoEnclosure ee41074）の DERIVATION.md の恒等式と有理数を、記号計算で確かめる（q = 0 と一般の q）。
束のコードは読み込まない。
"""
import sympy as sp
m, t, e, s, sg, r, q, rho = sp.symbols('m t epsilon s sigma r q rho', positive=True)
w = 1 - m
fq = lambda x: x**2 + 2/x + q*(x - 1)**2
gq = lambda x: fq(x) - 3
ok = []
def chk(name, expr):
    v = sp.simplify(sp.together(expr)) == 0; ok.append(v); print(('OK ' if v else 'NG ') + name)
chk('g_q(r) = (r−1)²[(r+2)/r + q]', gq(r) - (r - 1)**2*((r + 2)/r + q))
chk("f_q'(r) = 2(r−1)k(r)、k = 1 + 1/r + 1/r² + q", sp.diff(fq(r), r) - 2*(r - 1)*(1 + 1/r + 1/r**2 + q))
# 補題 12：φ1(ρ) − φ2(ρ)（q によらない）
# 導出の φ_i は −μ(1−μ) を含まない（(2.1)：C_i + μ(1−μ) = min φ_i）。監査の最初の版は −μ(1−μ) を入れてしまい、(7.7) で NG を出した
phi1 = w*fq(1 - rho) + m*fq(rho)
phi2 = w*fq(1 + rho) + m*fq(rho)
chk('φ1(ρ) − φ2(ρ) = 4(1−μ)ρ³/(1−ρ²)（q = 0）', (phi1 - phi2).subs(q, 0) - 4*w*rho**3/(1 - rho**2))
print('   一般の q での φ1 − φ2 − 4(1−μ)ρ³/(1−ρ²) =', sp.simplify((phi1 - phi2) - 4*w*rho**3/(1 - rho**2)), '（q(r−1)² の項は r = 1±ρ で等しいので消える）')
# (7.5)
chk('μ Λ12(t, ε) = 4(1−μ)ρ³/(1−ρ²)（μ = ε³、ρ = εt）', (e**3*4*(1 - e**3)*t**3/(1 - e**2*t**2)) - (4*w*rho**3/(1 - rho**2)).subs({m: e**3, rho: e*t}))
# (7.6)
sig = 1 - m*s
C3mC4 = w*gq(sig) + m*gq(1 + sig)
Psi3 = (1 - m)*m*s**2*((3 - m*s)/(1 - m*s) + q) + (1 - m*s)**2*((4 - m*s)/(2 - m*s) + q)
chk('C3 − C4 = μ Ψ3(s, μ)（σ = 1 − μs）', C3mC4 - m*Psi3)
# (7.7)
Psi2 = (1 - e**3)*t**2*((3 + e*t)/(1 + e*t) + q) + 2/t + e**3*t**2 + e*(q*(1 - e*t)**2 - 3)
chk('φ2(εt) − 3 = ε² Ψ2(t, ε)（μ = ε³）', (phi2 - 3).subs({m: e**3}).subs(rho, e*t) - e**2*Psi2)
# (7.8)
chk('h(σ) = f(1+σ) − f(σ)', fq(1 + sg) - fq(sg) - (1 + 2*sg + q*(2*sg - 1) - 2/(sg*(1 + sg))))
# (5.3)
f0 = lambda x: x**2 + 2/x
fp = lambda x: 2*x - 2/x**2
s0 = sp.Rational(7, 12)
nu = -fp(s0)/(fp(1 + s0) - fp(s0)); mh = (1 - nu)*f0(s0) + nu*f0(1 + s0)
print('   ν̂ =', nu, ' m̂ =', mh, ' f(1+s0) − f(s0) =', f0(1 + s0) - f0(s0))
ok.append(nu == sp.Rational(499985, 751404) and mh == sp.Rational(33990659, 9016848) and f0(1 + s0) - f0(s0) == sp.Rational(1, 798))
print('   (m̂ − 3) − 2(1 − ν̂) =', mh - 3 - 2*(1 - nu), '> 0' if mh - 3 - 2*(1 - nu) > 0 else '≤ 0'); ok.append(mh - 3 - 2*(1 - nu) > 0)
print('   f\'(s0) < 0 < f\'(1+s0):', fp(s0) < 0 < fp(1 + s0)); ok.append(fp(s0) < 0 < fp(1 + s0))
# (7.1)〜(7.3) の μ=0 での形
d1 = (1 - e**3)*t**3*(3 - 3*e*t + e**2*t**2 + q*(1 - e*t)**2) - (1 - e*t)**3*(1 + e*t + (1 + q)*e**2*t**2)
chk('δ1(t, 0) = (3+q)t³ − 1', d1.subs(e, 0) - ((3 + q)*t**3 - 1))
# δ1 と φ1' の符号：φ1'(ρ) を ε, t で書き、δ1 との比が正であることを記号で
phi1p = sp.diff(phi1, rho).subs(m, e**3).subs(rho, e*t)
ratio = sp.factor(sp.together(phi1p/d1))
print('   φ1\'(εt) / δ1 =', ratio)
print('すべて OK' if all(ok) else '問題あり')
