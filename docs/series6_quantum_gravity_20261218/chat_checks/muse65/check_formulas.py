# Audit's own check of Muse 6-5 formulas (reads solver.py as text only).
import re, sys, sympy as sp
src = open(sys.argv[1]).read()
r,w,a,g,sig = sp.symbols('r w a gamma sigma', positive=True)
S = r**3 + w*(r+g); m = r**3/S
mp, mpp = sp.diff(m,r), sp.diff(m,r,2)
Delta = r**2 + a**2 - 2*m*r
G = r*sp.diff(Delta,r) - 4*Delta
# P12 from solver text
blk = src[src.index('def p12_value'):src.index('def float_values')]
P = 0
for line in blk.splitlines():
    mm = re.match(r'\s*(-?)\((.*)\)\.scale\(([\d.]+)\),', line) or re.match(r'\s*(-?)()(.*),$', line)
for line in blk.splitlines():
    s = line.strip()
    if not s.endswith(',') or 'terms' in s: continue
    s = s[:-1]
    neg = s.startswith('-'); s = s.lstrip('-')
    mm = re.match(r'\((.*)\)\.scale\(([\d.]+)\)$', s)
    if mm: body, c = mm.group(1), sp.Rational(mm.group(2).rstrip('0').rstrip('.') if '.' in mm.group(2) else mm.group(2))
    else: body, c = s, 1
    loc = {'a2':a**2,'g2':g**2,'w2':w**2,'r2':r**2,'r':r,'w':w,'g':g,'a':a}
    t = c*sp.sympify(body, locals=loc)
    P += -t if neg else t
print('P12 identity G^2-16a^2Delta == 4 r^4 P12/S^4:', sp.simplify(sp.together(G**2-16*a**2*Delta - 4*r**4*P/S**4))==0)
# our P12 via Fhat
Q = sp.expand(sp.cancel(-S**2*G/2))
P_ours = sp.factor(sp.expand(Q**2 - 4*a**2*S**3*sp.expand(Delta*S)))
print('P12 equals audit r^4 P12:', sp.expand(P_ours - r**4*sp.expand(P))==0)
# A, B, I identity
k = sp.sqrt((m - r*mp)/r)
for s in (1,-1):
    X = r-2*m; Y = r-3*m+r*mp
    E2 = (X+s*a*k)**2/(r*(Y+2*s*a*k))
    T = (3*a**2*m - 3*a**2*r*mp + a**2*r**2*mpp + 22*m**2*r - 26*m*r**2*mp - 2*m*r**3*mpp
         - 9*m*r**2 + 4*r**3*mp**2 + 9*r**3*mp + r**4*mpp)
    A = a*(-m+r*mp)*T/r
    B = (-r**5*mpp + r**4*(4*m*mpp-4*mp**2-mp) + r**3*(m-a**2*mpp-4*m**2*mpp+8*m*mp**2+12*m*mp)
         + r**2*(-8*m**2-20*m**2*mp+2*a**2*m*mpp+8*a**2*mp**2+3*a**2*mp)
         + r*(12*m**3-22*a**2*m*mp-3*a**2*m) + 14*a**2*m**2)
    I = B*k + s*A
    lhs = sp.diff(E2, r) - I/(k*r**3*(Y+2*s*a*k)**2)
    vals = [lhs.subs({r:sp.Rational(rv), w:sp.Rational(wv), a:sp.Rational(av), g:sp.Rational(gv)}).evalf(40)
            for rv,wv,av,gv in [(7,'3/5','1/3','9/2'),(11,'8/5','6/5',0),(5,'1/7','1/2','9/2'),(20,1,1,'9/2')]]
    print('sigma',s,'dE2/dr - I/(k r^3 (Y+2sak)^2) at 4 pts:', [sp.N(v,5) for v in vals])
    print('  A == -a k^2 T:', sp.simplify(A + a*k**2*T)==0)
