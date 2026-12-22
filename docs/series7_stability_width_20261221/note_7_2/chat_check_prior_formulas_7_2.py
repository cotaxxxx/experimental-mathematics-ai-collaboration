# Audit: design formulas vs Dymnikova-Dobosz-Soltysek, Universe 8, 65 (2022), eqs (54), (78) as read through a web tool. Exact rationals, arbitrary m, m', m''.
from fractions import Fraction as F
import random
rng=random.Random(3); n=0
for _ in range(1000):
    r,m,p,q,a=[F(rng.randint(1,60),rng.randint(1,60)) for _ in range(5)]   # p=m', q=m''
    C1=q/r+p/r**2-m/r**3; C2=q/r**3-3*p/r**4+3*m/r**5; K=(m-r*p)/r; D=r*r+a*a-2*m*r; X=C1-r*r*C2
    assert C2==-(-6*m*r+6*p*r*r-2*q*r**3)/(2*r**6)                                  # (54)
    even=-C1*D+(r*r*K+a*a)*X; odd=-2*r*a*X                                         # sigma = even + k*odd, k^2=K
    e78=(m-p*r-q*r*r-4*p*p*r)*r*r-m*(6*m-10*p*r-2*q*r*r)*r+a*a*(-3*m+3*p*r-q*r*r)
    assert r**3*even==e78                                                           # (78), part without the root
    # root part: 8a(m-m'r) sqrt(mr-m'r^2) = 8a(m-m'r) r k   (sqrt(mr-m'r^2)=r|k|)
    assert r**3*odd==8*a*(m-p*r)*r
    n+=1
print("r^3 sigma = left side of (78), direct orbits k>0; C2 = 0 iff (54) = 0: exact at",n,"points with arbitrary m, m', m''")
