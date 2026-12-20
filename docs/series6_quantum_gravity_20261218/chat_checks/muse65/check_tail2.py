import sympy as sp, itertools
from mpmath import iv
r,w,a,s,Ss = sp.symbols('r w a s Ss')
def lowbox(c):
    P = sp.Poly(c, w, a); lo = None
    for i_, j_ in itertools.product(range(16), range(16)):
        W = iv.mpf([8*i_, 8*(i_+1)])/80; A_ = iv.mpf([5*j_, 5*(j_+1)])/64
        v = iv.mpf(0)
        for e, cf in P.terms(): v += iv.mpf(int(cf.p))/int(cf.q) * W**e[0] * A_**e[1]
        lo = v.a if lo is None else min(lo, v.a)
    return lo
for g in (sp.Integer(0), sp.Rational(9,2)):
    S = r**3 + w*(r+g)
    M0 = r**3; M1 = sp.expand(r**2*w*(2*r+3*g))       # m' = M1/S^2
    M2 = sp.expand(sp.diff(M1,r)*S - 2*M1*sp.diff(S,r)) # m'' = M2/S^3
    m, mp, mpp = M0/Ss, M1/Ss**2, M2/Ss**3
    T = (3*a**2*m - 3*a**2*r*mp + a**2*r**2*mpp + 22*m**2*r - 26*m*r**2*mp - 2*m*r**3*mpp
         - 9*m*r**2 + 4*r**3*mp**2 + 9*r**3*mp + r**4*mpp)
    B = (-r**5*mpp + r**4*(4*m*mpp-4*mp**2-mp) + r**3*(m-a**2*mpp-4*m**2*mpp+8*m*mp**2+12*m*mp)
         + r**2*(-8*m**2-20*m**2*mp+2*a**2*m*mpp+8*a**2*mp**2+3*a**2*mp)
         + r*(12*m**3-22*a**2*m*mp-3*a**2*m) + 14*a**2*m**2)
    Bp = sp.expand(sp.expand(B*Ss**5).subs(Ss, S))      # B*S^5
    Tp = sp.expand(sp.expand(T*Ss**5).subs(Ss, S))      # T*S^5
    Ak = r**3 - w*r - 2*g*w                              # k = r sqrt(Ak)/S
    # J S^6 = Bp S - sig a r sqrt(Ak) Tp ; need Bp>0 and Bp^2 S^2 - a^2 r^2 Ak Tp^2 > 0
    D = sp.expand(Bp**2*S**2 - a**2*r**2*Ak*Tp**2)
    for name, poly in (('B S^5', Bp), ('(BS^5)^2 S^2 - a^2 r^2 Ak (TS^5)^2', D), ('Ak', sp.expand(Ak))):
        pe = sp.Poly(sp.expand(poly.subs(r, s+32)), s)
        lows = [lowbox(c) for c in pe.all_coeffs()]
        print('gamma', g, name, 'deg', pe.degree(), 'min coeff lower bound', min(lows), flush=True)
