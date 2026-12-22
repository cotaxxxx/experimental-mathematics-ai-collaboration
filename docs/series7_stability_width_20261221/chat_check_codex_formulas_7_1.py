from fractions import Fraction as F
import random
random.seed(71)
def pe(c,x): return sum(ci*x**i for i,ci in enumerate(c))
def pd(c): return [i*ci for i,ci in enumerate(c)][1:]
bad=0
for _ in range(300):
    w=F(random.randint(1,1600),1000); g=F(random.randint(0,8000),1000); t=w*g
    x=F(random.randint(1,20000),1000)
    N=[t,w,0,1]; H=[t,w,-2,1]
    n,h=pe(N,x),pe(H,x); n1,h1=pe(pd(N),x),pe(pd(H),x); n2,h2=pe(pd(pd(N)),x),pe(pd(pd(H)),x)
    f=h/n; f1=(h1*n-h*n1)/n**2
    f2=((h2*n-h*n2)*n-2*(h1*n-h*n1)*n1)/n**3
    sig=3*f*f1-2*x*f1**2+x*f*f2
    A=pe([-2*t,-w,0,1],x); P=pe([t*t,2*w*t,w*w,2*t-w,2*w,-3,1],x)
    M=pe([-8*t*t,-9*w*t,-3*w*w,11*t+2*w,6*w,-6,1],x)
    ok=(f1==2*x*A/n**2 and 2*f-x*f1==2*P/n**2 and sig==2*x*M/n**3 and P==h*n-x*x*A)
    bad+= not ok
print('formula mismatches:',bad,'of 300')
X=F(16); w=F(8,5); t=w*8
print('A(16) lower bound', X**3-w*X-2*t, ' P bound', X**3*(X**3-3*X**2-w))
print('M/x^6 bound', 1-F(6,16)-3*w*w/16**4-9*w*t/16**5-8*t*t/16**6)
d=F(1,256); print('x<=1/256: w-2x>0 at w=1/40:', F(1,40)-2*d>0, ' x^2<w:', d*d<F(1,40))
