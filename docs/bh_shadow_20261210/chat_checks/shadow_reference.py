"""chat の検査（数値、保証なし）：カー・ブラックホールの影。質量 M = 1、回転 a、無限遠の観測者の傾き θo。
画面の点 (α, β) から光を逆にたどる。保存量 ξ = −α sin θo、η = β² + (α² − a²) cos² θo。
動径の式 R(r) = (r² + a² − aξ)² − Δ(η + (ξ − a)²)、Δ = r² − 2r + a²、地平線 r₊ = 1 + √(1 − a²)。
光が落ちる ⇔ R が (r₊, ∞) に根を持たない（折り返し点がない）。
影の縁（Bardeen）：球面光子軌道の半径 r で ξ(r) = (r²(3 − r) − a²(r + 1))/(a(r − 1))、η(r) = r³(4a² − r(r − 3)²)/(a²(r − 1)²)、
α = −ξ/sin θo、β = ±√(η + a² cos² θo − ξ² cot² θo)。
(1) 乱数の画面の点で「R の根の数（r₊ より外）」と「縁の曲線の内か外か」が一致するか。
(2) R の r₊ より外の実根の数がどの値をとるか（0 と 2 だけか）。
使い方: python3 -I shadow_reference.py
"""
import math, random
import numpy as np

def roots_outside(a, th, al, be):
    xi = -al*math.sin(th); eta = be*be + (al*al - a*a)*math.cos(th)**2
    # R(r) = r^4 + (a^2 - xi^2 - eta) r^2 + 2(eta + (xi - a)^2) r - a^2 eta
    c = [1.0, 0.0, a*a - xi*xi - eta, 2*(eta + (xi - a)**2), -a*a*eta]
    rp = 1 + math.sqrt(1 - a*a)
    return sum(1 for z in np.roots(c) if abs(z.imag) < 1e-9 and z.real > rp + 1e-12)

def boundary(a, th, n=4000):
    rp1 = 2*(1 + math.cos(2/3*math.acos(-a))); rp2 = 2*(1 + math.cos(2/3*math.acos(a)))
    up, lo = [], []
    for i in range(n + 1):
        r = rp1 + (rp2 - rp1)*i/n
        xi = (r*r*(3 - r) - a*a*(r + 1))/(a*(r - 1)); eta = r**3*(4*a*a - r*(r - 3)**2)/(a*a*(r - 1)**2)
        b2 = eta + a*a*math.cos(th)**2 - xi*xi/math.tan(th)**2
        if b2 >= 0: up.append((-xi/math.sin(th), math.sqrt(b2))); lo.append((-xi/math.sin(th), -math.sqrt(b2)))
    return up + lo[::-1]

def inside(poly, x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1)*(x2 - x1)/(y2 - y1): c = not c
    return c

rng = random.Random(20261210)
for a, thd in ((0.3, 90), (0.9, 90), (0.9, 45), (0.99, 80), (0.5, 17), (0.001, 90), (0.5, 90), (0.999, 90)):
    th = math.radians(thd); poly = boundary(a, th)
    counts = {}; disagree = 0; n = 0
    for _ in range(3000):
        al, be = rng.uniform(-8, 8), rng.uniform(-8, 8)
        k = roots_outside(a, th, al, be); counts[k] = counts.get(k, 0) + 1
        ins = inside(poly, al, be)
        # 縁のすぐ近くは除く（数値の誤差）
        d = min(math.hypot(al - x, be - y) for x, y in poly[::8])
        if d < 0.02: continue
        n += 1
        if ins != (k == 0): disagree += 1
    print(f"a={a} θo={thd}°  r の外の根の数の分布 {dict(sorted(counts.items()))}  縁から離れた {n} 点で「内 ⇔ 根なし」の不一致 {disagree}")
print('a=0（シュヴァルツシルト）の影の半径 √27 =', math.sqrt(27))
