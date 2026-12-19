import sympy as sp
G,L=sp.symbols('G L'); NS,ND,NV=sp.symbols('N_S N_D N_V')
eh,ec,eS,eD,eV=sp.symbols('eta_h eta_c eta_S eta_D eta_V')
d=4; pi=sp.pi
K=(4*pi)**sp.Rational(d,2)*sp.gamma(sp.Rational(d,2))   # (4pi)^{d/2} Gamma(d/2)
P2=2**(d//2)
br1=(d*(d+1)*(d+2-eh)/(1-2*L) - 4*d*(d+2-ec) + 2*NS*(2+d-eS) - 2*ND*P2*(2+d-eD) + 2*NV*(d**2-4-d*eV))
br2=(d*(5*d-7)*(d-eh)/(1-2*L) + 4*(d+6)*(d-ec) - 2*NS*(d-eS) - ND*P2*(d-eD) + 2*NV*(d*(8-d)-(6-d)*eV))
bL=-2*L + 8*pi*G/(K*d*(d+2))*br1 - 4*pi*G*L/(3*d*K)*br2
bG=(d-2)*G - 4*pi*G**2/(3*d*K)*br2
a0=-4*pi*(d-2)*(-896+264*d+1076*d**2-434*d**3+21*d**4+d**5)
a1=16*pi*(d-2)*(-2048+2552*d-318*d**2-125*d**3+2*d**4+d**5)
a2=-16*pi*(12544-25760*d+16968*d**2-4228*d**3+354*d**4-17*d**5+d**6)
a3=4096*pi*(d-2)*(-32+50*d-19*d**2+2*d**3)
a4=-2048*pi*(d-2)*(-32+50*d-19*d**2+2*d**3)
a=(a0+a1*L+a2*L**2+a3*L**3+a4*L**4)/(K*d**2*(d**2-4)*(3*d-2)*(1-2*L)**4)
c=8*pi*(d-1)*(128+720*d-350*d**2+29*d**3+32*(d-2)*(d+4)*L)/(K*d**2*(d+2)*(d+4)*(3*d-2)*(1-2*L)**3)
e=-128*pi*(32-50*d+23*d**2)/(K*d**2*(d+2)*(d+4)*(3*d-2))
ehm=(-NS*32*pi*G/K/(d**2*(d+2)*(3*d-2))*((d-2)**3+2*(8-10*d+d**2)/(d+4)*eS)
     +ND*P2*16*pi*G/K*(d-1)*(d-2)/(d**3*(3*d-2))*(2+sp.Rational(d-2,d+1)*eD)
     -NV*32*pi*G/K*(d-1)*(d-2)/(d**2*(d+2)*(3*d-2))*(d**2-12*d+8-2*sp.Rational(16-d,d+4)*eV))
b=64*pi*(-8+4*d+18*d**2-7*d**3+2*(4-9*d**2+3*d**3)*L)/(K*d**2*(d**2-4)*(1-2*L)**2)
df=64*pi*(4-4*d-9*d**2+4*d**3)/(K*d**2*(d**2-4)*(d+4)*(1-2*L)**2)
f=64*pi*(4-9*d**2+3*d**3)/(K*d**2*(d**2-4)*(d+4)*(1-2*L))
R=sp.Rational
etaS=-32*pi*G/K*(R(2,d+2)/(1-2*L)**2*(1-eh/(d+4)) + R(2,d+2)/(1-2*L)*(1-eS/(d+4)) + R((d+1)*(d-4),2*d)/(1-2*L)**2*(1-eh/(d+2)))
etaD=32*pi*G/K*(R((d-1)*(d**2+9*d-8),8*d*(d-2)*(d+1))/(1-2*L)**2*(1-eh/(d+3)) + R((d-1)**2,2*d*(d+1)*(d-2))/(1-2*L)*(1-eD/(d+2)) - R((d-1)*(2*d**2-3*d-4),4*d*(d-2))/(1-2*L)**2*(1-eh/(d+2)))
etaV=-32*pi*G/K*(R((d-1)*(16+10*d-9*d**2+d**3),2*d**2*(d-2))/(1-2*L)**2*(1-eh/(d+2)) + R(4*(d-1)*(2*d-5),d*(d**2-4))/(1-2*L)*(1-eV/(d+4)) + R(4*(d-1)*(2*d-5),d*(d**2-4))/(1-2*L)**2*(1-eh/(d+4)))
etah=(a+c*eh+e*ec)*G+ehm
etac=(b+df*eh+f*ec)*G
rhs={eh:etah,ec:etac,eS:etaS,eD:etaD,eV:etaV}
zero={eh:0,ec:0,eS:0,eD:0,eV:0}
one={k:sp.simplify(v.subs(zero)) for k,v in rhs.items()}
def betas_1L():
    return sp.simplify(bL.subs(one)), sp.simplify(bG.subs(one))
