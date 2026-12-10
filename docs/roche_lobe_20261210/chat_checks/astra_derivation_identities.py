"""chat の検査：Astra の検算の束（実例 4、GeoEnclosure 0bfc30d）の DERIVATION.md の恒等式と不等式を、記号計算で確かめる。
束のコードは読み込まない。V = 2Ω（軸の上、y = 0）、m = μ、w = 1 − m、重い星 −m、軽い星 w。
"""
import sympy as sp
m, t, x, s, d, r1, r2, X, Y = sp.symbols('m t x s d r1 r2 X Y', positive=True)
w = 1 - m
ok = []
def chk(name, expr):
    r = sp.simplify(expr) == 0
    ok.append(r); print(('OK ' if r else 'NG ') + name)
# L1 と L2：x = w − t（0<t<1）と x = w + t
V_L1side = (w - t)**2 + 2*w/(1 - t) + 2*m/t           # |x+m| = 1−t, |x−w| = t
V_L2side = (w + t)**2 + 2*w/(1 + t) + 2*m/t           # |x+m| = 1+t, |x−w| = t
chk('V(w−t) − V(w+t) = 4wt³/(1−t²)', V_L1side - V_L2side - 4*w*t**3/(1 - t**2))
Om_x_L1 = (w - t) - w/(1 - t)**2 + m/t**2              # Ωx at x = w − t
chk('Ωx(w−t)=0 ⇔ m/t³ = 1 + w(2−t)/(1−t)²', sp.solve(Om_x_L1, m)[0]/t**3 - (1 + w*(2 - t)/(1 - t)**2).subs(m, sp.solve(Om_x_L1, m)[0]))
chk('Ωx(w−1/2) = −7(1−2m)/2', Om_x_L1.subs(t, sp.Rational(1, 2)) + sp.Rational(7, 2)*(1 - 2*m))
g = 32*w*(1 - t) - (1 + t)*((1 - t)**2 + w*(2 - t))
gmin = sp.Min(*[g.subs(t, v) for v in (0, sp.Rational(1, 2))])
# g − (13w − 3/2) ≥ 0 on t ∈ [0,1/2], m ∈ [0,1/2]：格子と端点で確かめる（証明ではない。紙の論法は監査記録に書く）
worst = min((g - (13*w - sp.Rational(3, 2))).subs({t: sp.Rational(i, 64), m: sp.Rational(j, 64)}) for i in range(33) for j in range(33))
print('   g − (13w − 3/2) の格子上の最小', worst, float(worst)); ok.append(worst >= 0)
# L2 と L3：重心での反射
Vp = x**2 + 2*w/(x + m) + 2*m/(x - w)                   # x > w
Vm = x**2 + 2*w/(x - m) + 2*m/(x + w)                   # −x < −m
chk('V(x) − V(−x) = 4mw(1−2m)/((x²−w²)(x²−m²))', Vp - Vm - 4*m*w*(1 - 2*m)/((x**2 - w**2)*(x**2 - m**2)))
Om_x_2 = 2 - w/(2 + m)**2 - m/(2 - w)**2
print('   Ωx(2) の [0,1/2] 上の最小（格子）', min(float(Om_x_2.subs(m, sp.Rational(j, 256))) for j in range(129)))
P2 = sp.expand(256*w - 9*(4 - w**2)*(4 - m**2))
chk('P₂ = 148 − 328m + 63m² + 18m³ − 9m⁴', P2 - (148 - 328*m + 63*m**2 + 18*m**3 - 9*m**4))
chk('P₂(1/2) = 23/16', P2.subs(m, sp.Rational(1, 2)) - sp.Rational(23, 16))
dP2 = sp.diff(P2, m)
crit = [r for r in sp.Poly(dP2, m).nroots() if abs(sp.im(r)) < 1e-12 and 0 <= sp.re(r) <= 0.5]
print('   P₂′ の [0,1/2] 内の実根', crit, ' P₂′(0)=', dP2.subs(m, 0), ' P₂′(1/2)=', dP2.subs(m, sp.Rational(1, 2))); ok.append(not crit and dP2.subs(m, 0) < 0)
# L3 と L4
Vgen = X**2 + Y**2 + 2*w/r1 + 2*m/r2
chk('w r1² + m r2² = x² + y² + mw', (w*((X + m)**2 + Y**2) + m*((X - w)**2 + Y**2)) - (X**2 + Y**2 + m*w))
f = d**2 + 2/d - 3
chk('f(d) = (d−1)²(d+2)/d', f - (d - 1)**2*(d + 2)/d)
chk('V − C₄ = w f(r1) + m f(r2)（r1², r2² を代入）', (w*r1**2 + m*r2**2 - m*w + 2*w/r1 + 2*m/r2) - (3 - m*w) - (w*f.subs(d, r1) + m*f.subs(d, r2)))
chk('f(1+s) = s²(s+3)/(1+s)', f.subs(d, 1 + s) - s**2*(s + 3)/(1 + s))
Om_x_L3 = lambda sv: (-m - sv) + w/sv**2 + m/(1 + sv)**2   # x = −m − s：(x+m)/|x+m|³ = −1/s²、(x−w)/|x−w|³ = −1/(1+s)²
chk('Ωx(−m−1/2) = −m − 1/2 + 4w + 4m/9', Om_x_L3(sp.Rational(1, 2)) - (-m - sp.Rational(1, 2) + 4*w + 4*m/9))
chk('Ωx(−m−1) = −7m/4', Om_x_L3(1) + sp.Rational(7, 4)*m)
q = 4*s**2*(s + 3) - (1 + s)
v = q.subs(s, sp.Rational(1, 2)); dq = sp.diff(q, s)
print('   4s²(s+3) − (1+s) は s=1/2 で', v, '、導関数', sp.expand(dq), '（s>1/2 で正）'); ok.append(v >= sp.Rational(3, 2) and all(dq.subs(s, sp.Rational(k, 8)) > 0 for k in range(4, 9)))
# 監査の最初の版は、ここで「s=1/2 で 3/2 に等しい」を確かめようとして NG を出した。主張は「≥ 3/2」で、s=1/2 の値は 2。検査の書き方の誤り
print('すべて OK' if all(ok) else '問題あり')
