# Claude's own check of the small-w expansions in the prior-art report (float, central difference).
import math
def ring(w,g):
    N=lambda x:x**3+w*(x+g); Np=lambda x:3*x*x+w
    P=lambda x:N(x)**2-x**3*Np(x)
    dP=lambda x:2*N(x)*Np(x)-3*x*x*Np(x)-x**3*6*x
    x=3.0
    for _ in range(60): x-=P(x)/dP(x)
    f=1-2*x*x/N(x); K=5*w*x**3+9*g*w*x*x+w*w*x+2*g*w*w
    D=2-4*x**3*K/N(x)**3
    return x, math.sqrt(f)/x, math.sqrt(f*D/2)/x
S=1/math.sqrt(27)
for g in (0.0,4.5,3.0,8.0):
    h=1e-5
    a=ring(h,g); b=ring(-h,g) if False else None
    xc,O,L=a
    print(f'g={g}: dx/dw {(xc-3)/h:.6f} pred {-(5+2*g)/9:.6f} | dO {(O/S-1)/h:.6f} pred {(3+g)/27:.6f} | dL {(L/S-1)/h:.6f} pred {-2*(1+g)/27:.6f} | dQ {(O/L-1)/h:.6f} pred {(5+3*g)/27:.6f}')
# map to [5]: g=9/2, w=118/(15 pi M^2): coefficients of 1/(pi M^2)
from fractions import Fraction as F
g=F(9,2); c=F(118,15)
print('x_c',-(5+2*g)/9*c,'Omega',(3+g)/27*c,'lambda',-2*(1+g)/27*c,'Q',(5+3*g)/27*c)
