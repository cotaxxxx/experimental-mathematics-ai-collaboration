import csv, random
from fractions import Fraction as F
random.seed(73)
def ev(c,x): return sum(F(a)*x**k for k,a in enumerate(c))
bad=bad0=0
for _ in range(300):
    w,g,x=F(random.randint(1,1600),1000),F(random.randint(0,8000),1000),F(random.randint(1,20000),1000)
    for main in (1,0):
        t=w*g if main else F(0)
        if main:
            H=[t,w,-2,1]; N=[t,w,0,1]
        else:
            H=[w,-2,1]; N=[w,0,1]
        d=lambda c:[k*a for k,a in enumerate(c)][1:]
        h,n,h1,n1,h2,n2=ev(H,x),ev(N,x),ev(d(H),x),ev(d(N),x),ev(d(d(H)),x),ev(d(d(N)),x)
        D1=h1*n-h*n1; N2=h2*n*n-h*n2*n-2*h1*n*n1+2*h*n1*n1
        T=3*h*D1*n-2*x*D1**2+x*h*N2; P=2*h*n-x*D1
        f,f1,f2=h/n,D1/n**2,N2/n**3
        s=3*f*f1-2*x*f1**2+x*f*f2
        if main:
            M=ev([-8*t*t,-9*w*t,-3*w*w,11*t+2*w,6*w,-6,1],x)
            bad+= not (T==s*n**4 and P==(2*f-x*f1)*n**2 and D1==2*x*(x**3-w*x-2*t) and T==2*x*M*n)
        else:
            bad0+= not (T==s*n**4 and P==(2*f-x*f1)*n**2 and D1==2*(x*x-w))
print('identity mismatches main',bad,'check',bad0,'(main: U = 2*M*N)')
R='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/result_7_1/'; T='/home/claude/audit71_pplx/ex/bundle_third/trial/'
def cells(p): return {(int(r['i']),int(r['j'])):((r['h'],r['a'],r['b'],r['e']) if r['status']=='MEASURED' else None) for r in csv.DictReader(open(p,encoding='utf-8'))}
def wid(p): return {(int(r['i']),int(r['j']),r['name']):(F(r['lo']),F(r['hi'])) for r in csv.DictReader(open(p,encoding='utf-8'))}
for m in ('main','check'):
    t,p,c=cells(T+f'cells_{m}.csv'),cells(R+f'primary_cells_{m}.csv'),cells(R+f'checker_cells_{m}.csv')
    me=[k for k in t if t[k]]
    print(m,'measured',len(me),'vs primary differ',sum(p[k] not in (None,t[k]) for k in me),'vs checker differ',sum(c[k] not in (None,t[k]) for k in me),'| undecided here but checker measured',[(k,c[k][3]) for k in t if not t[k] and c[k]])
    a,b=wid(T+f'widths_{m}.csv'),wid(R+f'checker_widths_{m}.csv')
    for k in a: print('  width',k,[float(v) for v in a[k]],'checker',[float(v) for v in b[k]],'meet',a[k][0]<=b[k][1] and b[k][0]<=a[k][1])
