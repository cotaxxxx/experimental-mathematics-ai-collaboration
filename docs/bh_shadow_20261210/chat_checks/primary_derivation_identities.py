"""chat audit: identities that the primary bundle's derivation (78bb497, DERIVATION.md) rests on, checked symbolically (q kept general)."""
import sympy as sp
r, a, al, be, q, rho, th = sp.symbols('r a alpha beta q rho theta', real=True)
A = a**2 + q; D = r**2 - 2*r + A; w = a + al; K = be**2 + w**2; g = r**2 + a*w
R = g**2 - D*K
Rq0 = (r**2 + a**2 + a*al)**2 - (r**2 - 2*r + a**2)*(be**2 + (-al - a)**2)
P = r**3 - 3*r**2 + 2*A*r - a*w*(r - 1)
G = (r**3 - 3*r**2 + 2*A*r)/(r - 1)
kap = sp.sqrt(1 - A); rp = 1 + kap; s = rp**2 + a*w
c = {}
c["R(q=0) equals the ruling's R"] = sp.expand(R.subs(q, 0) - Rq0) == 0
c["F' = 2gP/Delta^2 (F=g^2/Delta)"] = sp.simplify(sp.diff(g**2/D, r) - 2*g*P/D**2) == 0
c["P = (r-1)(G - a w)"] = sp.simplify(P - (r - 1)*(G - a*w)) == 0
c["G' = 2((r-1)^3 + 1 - A)/(r-1)^2"] = sp.simplify(sp.diff(G, r) - 2*((r-1)**3 + 1 - A)/(r-1)**2) == 0
c["P(r+) = -(r+ - 1) s"] = sp.simplify(sp.expand(P.subs(r, rp) + (rp - 1)*s)) == 0
c["s = 2r+ - q + a alpha"] = sp.simplify(s - (2*rp - q + a*al)) == 0
c["case 3 (s=0): R'(r+) = -2 kappa K"] = sp.simplify((sp.diff(R, r).subs(r, rp) + 2*kap*K).subs(al, (q - 2*rp)/a)) == 0
aw = G.subs(r, rho)
gr = rho**2 + aw; Dr = D.subs(r, rho)
c["P(rho)=0: g(rho) = 2 rho Delta(rho)/(rho-1)"] = sp.simplify(gr - 2*rho*Dr/(rho - 1)) == 0
c["K_c = g^2/Delta = 4 rho^2 Delta/(rho-1)^2"] = sp.simplify(gr**2/Dr - 4*rho**2*Dr/(rho-1)**2) == 0
xi_c = a - aw/a
c["xi_c formula"] = sp.simplify(xi_c - (rho**2*(3 - rho) - a**2*(rho + 1) - 2*q*rho)/(a*(rho - 1))) == 0
eta_c = 4*rho**2*Dr/(rho-1)**2 - (a - xi_c)**2
c["eta_c formula"] = sp.simplify(eta_c - (rho**3*(4*a**2 - rho*(rho - 3)**2)/(a**2*(rho - 1)**2) - 4*q*rho**2*(a**2 + rho*(rho - 3) + q)/(a**2*(rho - 1)**2))) == 0
c["rho=2(1+cos t): rho(rho-3)^2 = 2(1+cos 3t)"] = sp.simplify(sp.expand_trig((2*(1+sp.cos(th)))*(2*(1+sp.cos(th)) - 3)**2 - 2*(1 + sp.cos(3*th)))) == 0
f = g**2/D - w**2
c["df/dr"] = sp.simplify(sp.diff(f, r) - g*(4*r*D - g*(2*r - 2))/D**2) == 0
c["df/dalpha"] = sp.simplify(sp.diff(f, al) - (2*a*g/D - 2*w)) == 0
c["df/da"] = sp.simplify(sp.diff(f, a) - (2*g*(w + a)/D - 2*a*g**2/D**2 - 2*w)) == 0
eta = sp.symbols('eta', real=True)
Re = R.subs(be**2, eta).subs(be, sp.sqrt(eta))
c["expanded R (section 9)"] = sp.expand(Re - (r**4 + (a**2 - al**2 - eta)*r**2 + 2*(eta + (al + a)**2)*r - a**2*eta - q*(eta + (al + a)**2))) == 0
c["dR/dalpha"] = sp.expand(sp.diff(Re, al) - (-2*al*r**2 + 4*(al + a)*r - 2*q*(al + a))) == 0
c["dR/da"] = sp.expand(sp.diff(Re, a) - (2*a*r**2 + 4*(al + a)*r - 2*a*eta - 2*q*(al + a))) == 0
c["dR/dr"] = sp.expand(sp.diff(Re, r) - (4*r**3 + 2*(a**2 - al**2 - eta)*r + 2*(eta + (al + a)**2))) == 0
S = sp.symbols('S', positive=True); xi = -al
T = (1 + (a**2 - a*xi)*S**2)**2 - (1 - 2*S + (a**2 + q)*S**2)*S**2*(eta + (xi - a)**2)
c["R/r^4 = T(1/r)"] = sp.simplify((Re/r**4).subs(r, 1/S) - T) == 0
c["a=0,q=0: P = rho^2(rho-3), m_K = 27"] = sp.expand(P.subs({a: 0, q: 0}) - r**2*(r - 3)) == 0 and (4*rho**2*Dr/(rho-1)**2).subs({a: 0, q: 0, rho: 3}) == 27
for k, v in c.items(): print(("OK  " if v else "FAIL") + "  " + k)
