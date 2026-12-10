"""chat audit: the identities that the check bundle's derivation (a3846b5, DERIVATION.md) rests on, checked symbolically."""
import sympy as sp
r, a, al, be, j, x, v, c = sp.symbols('r a alpha beta j x v c', real=True)
d = 1 - a**2; H = 1 + sp.sqrt(d)
p = al + a; K = p**2 + be**2; D = (r-1)**2 - d
R = (r**2 + a*p)**2 - K*D
Rorig = (r**2 + a**2 + a*al)**2 - (r**2 - 2*r + a**2)*(be**2 + (-al - a)**2)
chk = {}
chk["R matches the ruling form (xi=-alpha, eta=beta^2)"] = sp.expand(R - Rorig) == 0
chk["R(H) = (2H + a alpha)^2"] = sp.simplify(R.subs(r, H) - (2*H + a*al)**2) == 0
chk["R'(H) = -2(H-1)K on the line alpha=-2H/a"] = sp.simplify((sp.diff(R, r).subs(r, H) + 2*(H-1)*K).subs(al, -2*H/a)) == 0
aj, Hj = 2*j/(1+j**2), 2/(1+j**2)
chk["a=2j/(1+j^2) gives H=2/(1+j^2) for 0<=j<1"] = sp.simplify((1 + (1-j**2)/(1+j**2)) - Hj) == 0 and sp.simplify((1-aj**2) - ((1-j**2)/(1+j**2))**2) == 0
chk["a=3/5: R = r(r-9/5)(r^2+9r/5-162/5) at (-6,0)"] = sp.expand(R.subs({a: sp.Rational(3,5), al: -6, be: 0}) - r*(r-sp.Rational(9,5))*(r**2+sp.Rational(9,5)*r-sp.Rational(162,5))) == 0
chk["(4+2a^2)^2-4a^2(8+a^2)=16(1-a^2)"] = sp.expand((4+2*a**2)**2 - 4*a**2*(8+a**2) - 16*(1-a**2)) == 0
Hs = sp.symbols('H', positive=True)
chk["H(H-3)^2-4a^2 = H(H-1)^2 when a^2=2H-H^2"] = sp.expand(Hs*(Hs-3)**2 - 4*(2*Hs-Hs**2) - Hs*(Hs-1)**2) == 0
N = r**2 - 3*r + 2*a**2; Bf = N/(2*sp.sqrt(D))
chk["2 D^(3/2) B' = (r-1)^3 + d"] = sp.simplify(2*D**sp.Rational(3,2)*sp.diff(Bf, r) - ((r-1)**3 + d)) == 0
F = (r**2 + a*p)/sp.sqrt(D)
T = (r-1)**3 - (1 + 2*d + a*p)*(r-1) - 2*d
chk["F' = T * (positive factor): F'*D^(3/2) = T"] = sp.simplify(sp.diff(F, r)*D**sp.Rational(3,2) - T) == 0
chk["(T/x)' = 2(x^3+d)/x^2"] = sp.simplify(sp.diff((x**3 - (1+2*d+a*p)*x - 2*d)/x, x) - 2*(x**3+d)/x**2) == 0
chk["T(H) = -(H-1)(H^2+ap)"] = sp.simplify(T.subs(r, H) + (H-1)*(H**2 + a*p)) == 0
xv = c*v/(1-v)
chk["x^3+c^3 = c^3 (v^3+(1-v)^3)/(1-v)^3"] = sp.simplify(xv**3 + c**3 - c**3*(v**3+(1-v)**3)/(1-v)**3) == 0
chk["v^3+(1-v)^3 = 1/4+3(v-1/2)^2"] = sp.expand(v**3+(1-v)**3 - (sp.Rational(1,4)+3*(v-sp.Rational(1,2))**2)) == 0
for k, val in chk.items(): print(("OK  " if val else "FAIL") + "  " + k)
