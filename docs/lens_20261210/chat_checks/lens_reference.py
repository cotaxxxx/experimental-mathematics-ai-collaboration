"""chat の確認用（保証つきではない）：等温球＋外部のずれのレンズで、像の数を数え、領域の表と突き合わせる。

レンズ方程式（アインシュタイン半径 b = 1）： y1 = (1-g) x1 - x1/r,  y2 = (1+g) x2 - x2/r,  r = |x|。
極座標 x = r (cos c, sin c) で  y1 = ((1-g) r - 1) cos c,  y2 = ((1+g) r - 1) sin c。
r を消去した一本の式： Phi(c) = 2 g sin c cos c + (1+g) y1 sin c - (1-g) y2 cos c = 0、条件 r > 0。
設計の目安であり、区間の中心や判定には使わない。使い方：python3 -I lens_reference.py
"""
import math, random

def images(g, y1, y2, n=200000):
    """Phi の符号変化を細かい格子で拾い、二分法で根を出し、r > 0 のものを数える。"""
    def phi(c): return 2*g*math.sin(c)*math.cos(c) + (1+g)*y1*math.sin(c) - (1-g)*y2*math.cos(c)
    out = []
    prev_c = 0.0; prev = phi(0.0)
    for k in range(1, n+1):
        c = 2*math.pi*k/n; v = phi(c)
        if prev == 0.0 or prev*v < 0:
            a, b = prev_c, c
            for _ in range(80):
                m = (a+b)/2
                if phi(a)*phi(m) <= 0: b = m
                else: a = m
            c0 = (a+b)/2; cc, ss = math.cos(c0), math.sin(c0)
            r = (1 + y1/cc)/(1-g) if abs(cc) > abs(ss) else (1 + y2/ss)/(1+g)
            if r > 1e-9:
                # 元の式に戻して確かめる
                e1 = ((1-g)*r - 1)*cc - y1; e2 = ((1+g)*r - 1)*ss - y2
                if abs(e1) < 1e-7 and abs(e2) < 1e-7: out.append((r, c0))
        prev_c, prev = c, v
    return out

def inside_astroid(g, y1, y2):
    a = 2*g/(1+g); b = 2*g/(1-g)          # 尖りの先（y1 軸、y2 軸）
    return (abs(y1)/a)**(2/3) + (abs(y2)/b)**(2/3) < 1

def expected(g, y1, y2):
    ia = inside_astroid(g, y1, y2); ic = y1*y1 + y2*y2 < 1
    return {(True, True): 4, (False, True): 2, (True, False): 3, (False, False): 1}[(ia, ic)]

def margin(g, y1, y2):
    a = 2*g/(1+g); b = 2*g/(1-g)
    return min(abs((abs(y1)/a)**(2/3) + (abs(y2)/b)**(2/3) - 1), abs(math.hypot(y1, y2) - 1), abs(y1), abs(y2))

rnd = random.Random(20261210); bad = 0; tally = {}
for g in (1/16, 1/8, 1/4, 0.3, 1/3 + 0.02, 0.4, 1/2, 0.7):
    for _ in range(400):
        y1 = rnd.uniform(-2.2, 2.2); y2 = rnd.uniform(-4.9, 4.9) if g > 0.6 else rnd.uniform(-2.5, 2.5)
        if margin(g, y1, y2) < 0.02: continue          # 境目と軸のすぐ近くは数えない
        n = len(images(g, y1, y2, 20000)); e = expected(g, y1, y2)
        tally[(round(g, 3), e)] = tally.get((round(g, 3), e), 0) + 1
        if n != e: bad += 1; print("MISMATCH", g, y1, y2, n, e)
print("cusp tip on y2 axis reaches the circle at g =", "1/3:", 2*(1/3)/(1-1/3))
for g in sorted({k[0] for k in tally}):
    print("g", g, {e: tally.get((g, e), 0) for e in (1, 2, 3, 4)})
print("SUMMARY:", "all agree" if bad == 0 else f"{bad} mismatches", "(numerical, not a guaranteed enclosure)")
