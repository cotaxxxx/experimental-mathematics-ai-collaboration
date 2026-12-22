# Audit: exact check (Fractions) that A, P_U, S, G0=rM+a^2B, Q reproduce the design's K, U, sigma. Own code only.
from fractions import Fraction as F
import random
def add(p,q,c=1):
    n=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)+c*(q[i] if i<len(q) else 0) for i in range(n)]
def ev(p,x):
    v=F(0)
    for c in reversed(p): v=v*x+c
    return v
def ser_inv(p,n):
    o=[1/p[0]]
    for k in range(1,n): o.append(-sum(p[j]*o[k-j] for j in range(1,min(k,len(p)-1)+1))/p[0])
    return o
def mul(p,q,n): 
    o=[F(0)]*n
    for i,a in enumerate(p[:n]):
        for j,b in enumerate(q[:n-i]): o[i+j]+=a*b
    return o
rng=random.Random(7); n=0
for _ in range(400):
    r=F(rng.randint(5,160),rng.randint(7,13)); w=F(rng.randint(0,64),40); a=F(rng.randint(0,320),256); g=rng.choice([F(0),F(9,2)]); t=g*w
    # Taylor series at r of S, m/r = r^2/S, 1/S
    S=[r**3+w*r+t,3*r*r+w,3*r]; iS=ser_inv(S,3); mr=mul([r*r,2*r,F(1)],iS,3); 
    m=mr[0]*r; d1,d2=mr[1],2*mr[2]; e1,e2=iS[1],2*iS[2]
    C1=d2+3*d1/r; C2=e2+3*e1/r; mp=mr[0]+r*mr[1]; K=(m-r*mp)/r; D=r*r+a*a-2*m*r
    A=r**3-w*r-2*t; H=r**3-2*r*r+w*r+t; P=H*S[0]-r*r*A
    M=r**6-6*r**5+6*w*r**4+(11*t+2*w)*r**3-3*w*w*r*r-9*w*t*r-8*t*t
    B=-3*r**5+6*w*r**3+15*t*r*r+w*w*r+3*w*t
    assert K==r*r*A/S[0]**2
    # U = even + k*odd ; sigma = even + k*odd, compared part by part (k^2=K, k = r sqrt(A)/S)
    assert r*r-2*m*r-r*r*K == r*r*P/S[0]**2 and 2*a*r*r/S[0]==r*r*2*a*S[0]/S[0]**2
    X=C1-r*r*C2
    assert -C1*D+(r*r*K+a*a)*X == r*(r*M+a*a*B)/S[0]**3
    assert -2*r*a*X*r/S[0] == r*8*a*r*A/S[0]**3
    q=[t*a*a,w*a*a,t,w+a*a,F(-2),F(1)]; assert ev(q,r)==D*S[0]
    n+=1
print("exact identities at",n,"rational points: all equal")
