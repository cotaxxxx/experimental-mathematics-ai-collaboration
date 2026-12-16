"""Chat's independent check (2026-12-16) of a reviewer's claim: in the main model c = 1/50, the vertical
bouncing-ball orbit has g < -1/200 on the whole plane (a, b) in [0, 1/10] x [-1/40, 1/40].
Derivation (chat): with s = -cos(phi) (s = 0 at phi = pi/2), r = P(s), the upper boundary is (x, y) = (-sP, P*sqrt(1-s^2)).
The top point of the vertical orbit has dy/dphi = 0, i.e. F(s) = (1-s^2) P'(s) - s P(s) = 0. There x_s = -P/(1-s^2),
y_ss = F'(s)/sqrt(1-s^2), so the radius of curvature is R = P^2/(|F'| (1-s^2)^{3/2}), L = 2 P sqrt(1-s^2), and
g = 1 - L/R = 1 + 2 (1-s^2)^2 F'/P (F' < 0 at a maximum of y). g < -1/200 iff J = (201/200) P + 2 (1-s^2)^2 F' < 0.
F and J are affine in b, so H = F_b J - J_b F does not depend on b, and on F = 0, H = F_b J. If F_b < 0 and H > 0 there,
then J < 0. The root of F lies in (0, 1/2): F(0) = 3c > 0 and F(1/2) < 0 on the plane (checked below), and it is unique
by strict convexity (one support point per direction). Exact rational arithmetic; roots counted with Sturm sequences.
usage: python3 -I vertical_orbit_bound_5_1.py"""
from sympy import symbols, Rational as Q, Poly, sturm, diff, expand, sqrt, cos, acos, N
s, a, b = symbols('s a b')
c = Q(1, 50)
P = 1 + a*(2*s**2 - 1) + b*(8*s**4 - 8*s**2 + 1) + c*(3*s - 4*s**3)
F = expand((1 - s**2)*diff(P, s) - s*P)
J = expand(Q(201, 200)*P + 2*(1 - s**2)**2*diff(F, s))
H = expand(diff(F, b)*J - diff(J, b)*F)
assert diff(H, b) == 0 and diff(H, a, 2) == 0
def sign_changes(seq, x):
    v = [e.subs(s, x) for e in seq]; v = [y for y in v if y != 0]
    return sum(1 for p, q in zip(v, v[1:]) if p*q < 0)
def no_root_positive(expr, lo, hi):
    poly = Poly(expr, s); seq = [q.as_expr() for q in sturm(poly)]
    n = sign_changes(seq, lo) - sign_changes(seq, hi)
    return n == 0 and expr.subs(s, lo) > 0 and expr.subs(s, hi) > 0
Fb = expand(diff(F, b))
ok_Fb = no_root_positive(expand(-Fb/s), 0, Q(1, 2))  # F_b = s*(-17 + 56 s^2 - 40 s^4), so -F_b/s > 0 on [0, 1/2]
ok_H = all(no_root_positive(H.subs(a, A), 0, Q(1, 2)) for A in (0, Q(1, 10)))
ok_end = all(F.subs({s: 0, a: A, b: B}) > 0 and F.subs({s: Q(1, 2), a: A, b: B}) < 0 for A in (0, Q(1, 10)) for B in (-Q(1, 40), Q(1, 40)))
print('H independent of b, affine in a: True')
print('-F_b > 0 on (0, 1/2]:', ok_Fb)
print('H > 0 on [0, 1/2] at a = 0 and a = 1/10:', ok_H)
print('F(0) > 0, F(1/2) < 0 at the four corners (F affine in a, b):', ok_end)
# numeric cross-check of the g formula against a direct float computation at (0.09, -0.02)
A, B = 0.09, -0.02
Fn = F.subs({a: A, b: B}); root = [r for r in Poly(Fn, s).nroots() if r.is_real and 0 < r < 0.5][0]
g = 1 + 2*(1 - root**2)**2*diff(Fn, s).subs(s, root)/P.subs({a: A, b: B, s: root})
print('g at (0.09, -0.02):', N(g, 6), '(float probe: -0.0158)')
print('PASS' if ok_Fb and ok_H and ok_end else 'FAIL')
