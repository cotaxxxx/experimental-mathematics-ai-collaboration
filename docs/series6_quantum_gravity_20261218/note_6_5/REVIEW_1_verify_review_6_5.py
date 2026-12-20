"""Reproduce the main checks in the Japanese review.
python3 -I verify_review_6_5.py review_material_6_5.zip 'figure_6_5_ja(1).webp'
Requires SymPy, NumPy and (if the figure is supplied) Pillow.
The input is read only. This does not execute either experimental bundle.
"""
from collections import Counter
import csv, hashlib, io, math, re, sys, zipfile
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")
archive = zipfile.ZipFile(sys.argv[1])
def read(name):
    return archive.read("review_material_6_5/" + name)

sums = read("SHA256SUMS.txt").decode().splitlines()
for line in sums:
    digest, name = line.split()
    assert hashlib.sha256(read(name)).hexdigest() == digest
print("SHA256SUMS OK", len(sums))
cols = "h p_plus p_minus i_plus i_minus".split()
def load(name):
    rows = list(csv.DictReader(io.StringIO(read(name + ".csv").decode())))
    result = {(int(t["i"]), int(t["j"])): t for t in rows}
    assert len(rows) == 4096 and set(result) == {(i,j) for i in range(64) for j in range(64)}
    return result

def tup(v):
    return "".join(v[k] for k in cols)
def counted(rows):
    return {k: tup(v) if v.get("status","COUNTED")=="COUNTED" else "" for k,v in rows.items()}

key = load("ANSWER_KEY_6_5_CHECK_GAMMA0")
K = counted(key)
preview = counted(load("FLOAT_PREVIEW_6_5_GAMMA9_2"))
def combine(name):
    p,c = [counted(load(t + "_cells_" + name)) for t in ("primary","checker")]
    assert all(not (p[k] and c[k]) or p[k]==c[k] for k in K)
    U = {k:p[k] or c[k] for k in K}
    B = {k:("both" if p[k] and c[k] else "p" if p[k] else "c" if c[k] else "") for k in K}
    print(name,Counter(B.values()),Counter(U.values()))
    if name=="main":
        assert all(not U[k] or U[k]==preview[k] for k in K)
    else:
        for d in (p,c):
            assert all(not d[k] or d[k]==tup(key[k]) or key[k]["reason"]=="KEY_DEGENERATE" for k in K)
            print("vs key",Counter(key[k]["reason"] or "COUNTED" for k in K if d[k]))
    return p,c,U,B
pm,cm,M,B = combine("main")
pc,cc,V,_ = combine("check")
print("Key counted in columns 39..41", [sum(bool(K[i,j]) for j in range(64)) for i in (39,40,41)])
cells = [k for k,v in key.items() if v["reason"]=="KEY_DEGENERATE" and cc[k]]
assert len(cells)==21 and {cc[k] for k in cells}=={"00201"}
assert cm[4,51]==cc[4,57]==K[4,57]=="00201"

# Exact symbolic checks. t = s sqrt(A), where s is the branch of a massive orbit.
r,g,w,a,b,t=sp.symbols("r g w a b t")
S=r**3+w*(r+g)
m=r**3/S
A=r**3-w*r-2*g*w
delta=r*r+a*a-2*r*m
G=r*delta.diff(r)-4*delta
U0=S**2-r**3*(3*r*r+w)
D=U0+2*a*S*t
N=S-2*r*r+a*t
P=sp.expand(U0**2-4*a*a*S*S*A)
assert sp.cancel((m-r*m.diff(r))/r-r*r*A/S**2)==0
assert sp.cancel(delta*S-(r**5-2*r**4+(a*a+w)*r**3+g*w*r*r+a*a*w*r+a*a*g*w))==0
assert sp.degree(P,r)==12 and sp.cancel((G**2-16*a*a*delta)*S**4-4*r**4*P)==0
assert sp.cancel((G**2-16*a*a*delta).subs(w,0)-4*r*(r*(r-3)**2-4*a*a))==0
def red(f):
    return sp.rem(sp.expand(sp.cancel(f).as_numer_denom()[0]),t*t-A,t)
O=t/(S+a*t)
gt,gtp,gp=2*m/r-1,-2*a*m/r,r*r+a*a+2*m*a*a/r
assert red(gt.diff(r)+2*gtp.diff(r)*O+gp.diff(r)*O**2)==0
assert red(-(gt+2*gtp*O+gp*O**2)-D/(S+a*t)**2)==0
assert red(-(gt+gtp*O)-N/(S+a*t))==0
def diff(x):
    return sp.diff(x,r)+sp.diff(x,t)*A.diff(r)/(2*t)
dE=sp.expand(red(t*(2*diff(N)*D-N*diff(D))))
Io=dE.coeff(t,1)
assert sp.expand(dE-t*Io-8*a*r*A**2)==0 and sp.degree(Io,r)==7
assert sp.expand(Io.subs(w,0)-r**5*(r*r-6*r-3*a*a))==0
print("metric, P12, E derivative and Kerr reductions OK")

# I12 and I5, for gamma=0. Only the verified coefficient file is parsed.
data=read("KEY_6_5_CURVES.txt")
assert hashlib.sha256(data).hexdigest()=="0786ebb0b9a1f272fd4670587cb29cb801cfb52eaac251c120748ce938867a91"
curves=[]
for line in data.decode().splitlines():
    e=line.split("\t")[-1]
    assert re.fullmatch(r"[bw0-9*+\- ]+", e)
    curves.append(sp.Poly(sp.sympify(e,locals={"b":b,"w":w}),w,b))
C=[x.as_expr() for x in curves]
Q=r*r+w
L0=Q**2-r*(3*r*r+w)
L9=r*L0**2-4*b*(r*r-w)*Q**2
J=sp.cancel(Io.subs(g,0).subs(a**2,b)/r)
I12=sp.expand(J**2-64*b*(r*(r*r-w))**3)
I5=r*Q**2-b*(r*r-w)
assert sp.expand(sp.resultant(I12,I5,r)-256*b**2*w**8*C[6]*C[7])==0
for sign,idx in ((-1,6),(1,7)):
    Z=J+sign*8*r*r*(r*r-w)*Q
    assert sp.expand(sp.resultant(Z,I5,r)-16*b*w**4*C[idx])==0
# On D_{u,s}=0 the numerator of the SAME signed E' reduces to these factors.
b0=r*L0**2/(4*(r*r-w)*Q**2)
f1=3*r**4-6*r*r*w-w*w
f2=Q**2-r*(r*r+3*w)
same=J.subs(b,b0)-4*r*r*(r*r-w)*L0/Q
assert sp.cancel(same+r*f1*f2**2/(4*(r*r-w)*Q**2))==0
for f,idx in [(f1,4),(f2,3)]:
    R=sp.Poly(sp.resultant(f,L9,r),w,b)
    assert R.rem(curves[idx]).is_zero
    assert all(F.as_expr() in [C[idx],-C[idx],w,-w,w-1,1-w] for F,n in R.factor_list()[1])
R=sp.Poly(sp.resultant(I12,L9,r),w,b)
assert R.rem(curves[8]).is_zero
print("Resultants and same-branch reduction OK")

# Tensor-product Bernstein coefficients, multiplied by a common positive integer.
from math import comb, factorial
def mat(d,l,h,den):
    return np.array([[sum(comb(i,j)*comb(d-i,k-j)*l**(k-j)*h**j
                     for j in range(max(0,k-d+i),min(i,k)+1))*den**(d-k)*factorial(d)//comb(d,k)
                     for k in range(d+1)] for i in range(d+1)],dtype=object)
for idx,poly in enumerate(curves):
    d,e=poly.degree_list()
    coeff=np.zeros((d+1,e+1),dtype=object)
    for ij,x in poly.terms():
        coeff[ij]=int(x)
    crossed=[]
    for i,j in cells:
        v=mat(d,i,i+1,40)@coeff@mat(e,(5*j)**2,(5*j+5)**2,256**2).T
        if v.min()>0 or v.max()<0:
            continue
        corners=[v[ix,jx] for ix in (0,-1) for jx in (0,-1)]
        assert min(corners)<0<max(corners)
        crossed.append((i,j))
    print("curve",idx,"crossed",len(crossed))
    assert crossed==(cells if idx==6 else [(5,47)] if idx==8 else [])
for W in (sp.Rational(1,8),sp.Rational(3,20)):
    val=C[8].subs({w:W,b:sp.Rational(235,256)**2})
    print("C8 at",W,"a=235/256",sp.sign(val),float(val))

# Counterexamples for horizonless cells.
rat=sp.Rational
p0={w:rat(9,80),a:rat(515,512),g:rat(9,2)}
for n,sgn,om in ((1057,-1,1),(1058,1,1),(3903,1,-1),(3904,-1,-1)):
    par={**p0,r:rat(n,1000)}
    gg,dd=G.subs(par),delta.subs(par)
    assert gg<0 and sp.sign(16*p0[a]**2*dd-gg*gg)==sgn
    assert sp.sign(p0[a]**2-dd)==om
print("F- and angular-velocity signs at both pairs of bracket endpoints OK")
R=rat(63,169)
z0={r:R,w:rat(3402,28561),a:rat(189,169),g:0}
F=G+4*a*sp.sqrt(delta)
assert sp.simplify(F.subs(z0))==0 and sp.simplify(F.diff(r).subs(z0))==rat(1974,2197)
assert sp.simplify((r*r*A/S**2).subs(z0))==rat(1,9) and R==z0[a]/3
kerr_a=sp.sqrt(rat(32,27))
ep=(r-2+kerr_a/sp.sqrt(r))/sp.sqrt(r*(r-3+2*kerr_a/sp.sqrt(r)))
assert [sp.simplify(ep.diff(r,j).subs(r,rat(2,3))) for j in range(3)]==[0,0,27*sp.sqrt(2)/8]
print("r=ak and zero-energy examples OK")

# Diagnostic sample only. Bivariate polynomials above are checked exactly.
def sample(w,a):
    b=a*a
    def roots(c):
        return [x.real for x in np.roots(c) if abs(x.imag)<1e-6 and x.real>0]
    assert not roots([1,-2,b+w,0,b*w])
    lr=roots([1,-6,4*w+9,-14*w-4*b,6*w*w+6*w,-10*w*w-4*b*w,
              4*w**3+w*w,-2*w**3+4*b*w*w,w**4,4*b*w**3])
    p=[0,0]
    ii=[0,0]
    for r in lr:
        m=r**2/(r*r+w)
        d=r*r+b-2*r*m
        gg=r*(2*r-2*m-4*r**2*w/(r*r+w)**2)-4*d
        assert abs(abs(gg)-4*a*np.sqrt(d))<1e-5
        p[int(gg<0)]+=1
    base=np.array([1,-6,6*w-3*b,2*w,6*w*b-3*w*w,0,b*w*w])
    isco=roots(np.polysub(np.polymul(base,base),64*b*np.poly1d([1,0,-w,0])**3))
    for r in isco:
        if r*r<=w:
            continue
        A=r*(r*r-w)
        s=1 if np.polyval(base,r)<0 else -1
        Q=r*r+w
        U=Q**2-r*(3*r*r+w)+2*s*a*Q*np.sqrt(A)/r
        if U>0:
            assert r+s*a*np.sqrt(A)/Q>0
            ii[int(s<0)]+=1
    return (0,*p,*ii)
sampled=Counter(sample((i+x/8)/40,(j+y/8)*5/256) for i,j in cells for x in range(9) for y in range(9))
print("samples incl. boundary repetitions",sampled)
assert sampled=={(0,0,2,0,1):1701}

if len(sys.argv)>2:
    from PIL import Image
    image=np.array(Image.open(sys.argv[2]).convert("RGB")).astype(float)
    assert image.shape==(1530,1875,3)
    def rgb(x,y):
        return np.median(image[int(y)-1:int(y)+2,int(x)-1:int(x)+2],axis=(0,1))
    T=["21111","02211","00221","00201","00022","00002","00000",""]
    colors=[rgb(x,y) for x in (451,710,964,1234) for y in (1406,1435)]
    colors[-1]=np.full(3,255)
    bcolors=[rgb(1690,y) for y in (85,110,135)]+[np.full(3,255)]
    def panel(mat,x0,x1,y0,y1,keys=T,pal=colors):
        total=0
        for i,j in K:
            x=x0+(i+.5)*(x1-x0)/64
            y=y1-(j+.5)*(y1-y0)/64
            if mat is B and 1667<x<1831 and 69<y<177:
                continue
            t=keys[np.argmin(np.linalg.norm(np.array(pal)-rgb(x,y),axis=1))]
            assert t==mat[i,j], (i,j,t,mat[i,j])
            total+=1
        print("figure centres OK", total)
    panel(M,113,921,61,710)
    panel(B,1029,1838,61,710,["both","c","p",""],bcolors)
    for mat,x0,x1 in [(K,113,615),(pc,724,1226),(cc,1335,1838)]:
        panel(mat,x0,x1,868,1270)
print("COMPLETE")
