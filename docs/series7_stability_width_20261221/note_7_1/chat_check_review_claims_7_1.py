import csv
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=50
# (a) closed form of w_P : P0 = x^4-3x^3+2w x^2-w x+w^2, double root
s3=D(3).sqrt(); w=D(9)/16+3*s3/8
P=lambda x:x**4-3*x**3+2*w*x*x-w*x+w*w
dP=lambda x:4*x**3-9*x*x+4*w*x-w
x=D('1.616')
for _ in range(60): x-=dP(x)/(12*x*x-18*x+4*w)
print('w_P closed',w); print('double root x',x,'P',P(x),'dP',dP(x))
# (b) RN, M=1, q=Q^2: sigma numerator r^3-6r^2+9qr-4q^2 ; static sphere r=q ; light rings r^2-3r+2q
def disc(q):
    a,b,c,d=F(1),F(-6),9*q,-4*q*q
    return 18*a*b*c*d-4*b**3*d+b*b*c*c-4*a*c**3-27*a*a*d*d
for q in (F(1),F(9,8),F(6,5),F(5,4),F(13,10)): print('RN q',q,'disc sigma',disc(q),float(disc(q)))
# (c) S-P cells: who measured
R='docs/series7_stability_width_20261221/result_7_1/'
def ld(f): return {(r['i'],r['j']):(r['e'] if r['status']=='MEASURED' else None) for r in csv.DictReader(open(R+f,encoding='utf-8'))}
p,c=ld('primary_cells_main.csv'),ld('checker_cells_main.csv')
for e in ('I-inf','S-P|I-inf','S-O|I-inf','S-inf'):
    print(e,'primary',sum(v==e for v in p.values()),'checker',sum(v==e for v in c.values()),'both',sum(p[k]==e==c[k] for k in p))
# (d) check model: do rows repeat?
for f in ('primary_cells_check.csv','checker_cells_check.csv'):
    q=ld(f); print(f,'columns not constant in j:',sum(len({q[str(i),str(j)] for j in range(64)})>1 for i in range(64)),'measured columns',sum(q[str(i),'0'] is not None for i in range(64)))
