# 7-1 査読：式と正確な値（§1-§3）。 python3 -I check_formulas_7_1.py（要 sympy）
from sympy import *
from sympy import N as N_
x,w,g,t=symbols('x w gamma t',positive=True)
N=x**3+w*x+t; f=1-2*x**2/N; fp=diff(f,x); fpp=diff(fp,x)
H=x**3-2*x**2+w*x+t; A=x**3-w*x-2*t; P=N**2-3*x**5-w*x**3
M=x**6-6*x**5+6*w*x**4+(11*t+2*w)*x**3-3*w**2*x**2-9*w*t*x-8*t**2
z=lambda e: simplify(together(e))==0
sg=3*f*fp-2*x*fp**2+x*f*fpp
print('f=H/N',z(f-H/N),'| fp',z(fp-2*x*A/N**2),'| 2f-xfp',z(2*f-x*fp-2*P/N**2),'| sigma',z(sg-2*x*M/N**3))
L2=x**3*fp/(2*f-x*fp); print('dL2/dx = 2x^2 sigma/(2f-xf\')^2 :',z(diff(L2,x)-2*x**2*sg/(2*f-x*fp)**2), ' E2:',z(2*f**2/(2*f-x*fp)-f*(1+L2/x**2)))
V=f*(1+Symbol('L')/x**2); v2=diff(V,x,2).subs(Symbol('L'),L2); print("V''=2sigma/(x(2f-xf')) :",z(v2-2*sg/(x*(2*f-x*fp))))
print('Schw sigma',factor(sg.subs({w:0,t:0})))
H0,A0,P0,M0=[expand(e.subs(t,0)) for e in(H,A,P,M)]
print([factor(e) for e in(H0,A0,P0,M0)]); print('w=1',factor(P0.subs(w,1)),factor(M0.subs(w,1)))
p=expand(P0/x**2); m=expand(M0/x**2)
print('disc h',factor(discriminant(H0/x,x)),'disc p',factor(discriminant(p,x)),'disc m',factor(discriminant(m,x)))
print('res(m,p)',factor(resultant(m,p,x)))
wm=Rational(3,4)+1/sqrt(2); xm=Rational(3,2)+sqrt(2)
print('double root at wm',[simplify(e.subs({w:wm,x:xm})) for e in (m,diff(m,x))],'other',[simplify(e.subs({w:Rational(3,4)-1/sqrt(2),x:Rational(3,2)-sqrt(2)})) for e in(m,diff(m,x))])
print('stat',simplify((Rational(1,2)+1/sqrt(2))**2-wm))
wp=Rational(9,16)+3*sqrt(3)/8
print('w_P = 9/16+3*sqrt(3)/8 =',N_(wp,15),' 256w^2-288w-27 ->',expand(256*wp**2-288*wp-27))
pp=Poly(p.subs(w,wp),x); mm=Poly(m.subs(w,wp),x); gg=gcd(Poly(p.subs(w,wp),x,extension=sqrt(3)),Poly(diff(p,x).subs(w,wp),x,extension=sqrt(3)))
xp=solve(gg.as_expr(),x)[0]; xp=radsimp(simplify(xp)); print('double light ring x =',xp,N_(xp,15),' M there:',simplify(mm.as_expr().subs(x,xp)))
print('sigma simple root there: m_x =',N_(simplify(diff(m,x).subs({w:wp,x:xp})),8))
print('static',N_(sqrt(wp),12),'l1 at w_P',N_(xp-sqrt(wp),12))
# 一般の gamma: 極限地平線 f=f'=0 で A=P=M=0
print('general: H=0,H_x=0 => resultants vanish on disc H?')
dH=factor(discriminant(H.subs(t,w*g),x)); print('disc H',dH)
Om=(9*g+2)*sqrt(g+2)*sqrt(9*g+2)/8-Rational(27,8)*g**2-Rational(9,2)*g+Rational(1,2)
print('BR critical in disc H:',simplify(dH.subs(w,Om)),' Om(9/2)=',Om.subs(g,Rational(9,2)).evalf(12))
# RN
Q=symbols('q',positive=True); fr=1-2/x+Q/x**2; s=simplify((3*fr*diff(fr,x)-2*x*diff(fr,x)**2+x*fr*diff(fr,x,2))*x**6); print('RN sigma num',factor(s),'disc',factor(discriminant(x**3-6*x**2+9*Q*x-4*Q**2,x)),'photon disc 9-8q')
# 尾の下界
for nm,e in(('A',x**3-w*x-2*t),('M/x6',M/x**6)): print(nm, e.subs({x:16,w:Rational(8,5),t:Rational(64,5)}))
