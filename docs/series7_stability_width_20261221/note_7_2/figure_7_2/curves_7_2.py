"""Boundary curves for note 7-2 (float): a_H(w) horizon disappears; region with two prograde bands (point scan); light-ring merger. Added after the seal was opened."""
import numpy as np, math
def pos_root(c): return max(x.real for x in np.roots(c) if abs(x.imag)<1e-9 and x.real>0)
def we(g): r=(2-3*g+math.sqrt(9*g*g+20*g+4))/4; return r**3/(r+2*g)
def rS(w,g): return pos_root([1,0,-w,-2*g*w])
def aH(w,g):
    r=np.linspace(.3,2.2,200001); S=r**3+w*(r+g); v=(2*r**4/S-r*r).max(); return math.sqrt(v) if v>0 else None
def two(w,a,g,s=1):
    r0=rS(w,g); r=r0+np.concatenate([np.geomspace(1e-9,1e-3,400),np.geomspace(1.02e-3,12,7000)]); t=g*w
    S=r**3+w*r+t; A=np.maximum(r**3-w*r-2*t,0); q=np.sqrt(A); P=(r**3-2*r*r+w*r+t)*S-r*r*A
    M=r**6-6*r**5+6*w*r**4+(11*t+2*w)*r**3-3*w*w*r*r-9*w*t*r-8*t*t; B=-3*r**5+6*w*r**3+15*t*r*r+w*w*r+3*w*t
    ok=(P+2*s*a*S*q>0)&(r*M+a*a*B+8*s*a*r*A*q>0); D=r*r*(S-2*r*r)+a*a*S; n=np.where(D<=0)[0]
    if len(n): ok[:n[-1]+1]=False
    return int((np.diff(ok.astype(int))==1).sum()+ok[0])
def light(w,g):
    t=g*w; r=pos_root([-3,0,6*w,15*t,w*w,3*w*t]) if g else pos_root([-3,0,6*w,0,w*w]); S=r**3+w*r+t; A=r**3-w*r-2*t
    if A<=0: return None
    a=-((r**3-2*r*r+w*r+t)*S-r*r*A)/(2*S*math.sqrt(A)); h=aH(w,g); return a,(h is None or abs(a)>h)
def region(g,ws):
    """for each w: list of (a_low,a_high) in [0,5/4] where the prograde side has >=2 bands, point scan in a"""
    out=[]
    for w in ws:
        h=aH(w,g); b=h or 0.; A=np.unique(np.concatenate([[b+1e-7] if h else [0.],b+np.geomspace(1e-5,max(1.25-b,2e-5),90),np.linspace(b,1.25,90)])); A=A[(A<=1.25)&(A>=b)]
        if h: A=A[A>b]
        t=np.array([two(w,a,g)>1 for a in A]); L=[]; k=0
        while k<len(A):
            if t[k]:
                q=k
                while q+1<len(A) and t[q+1]: q+=1
                L.append((A[k],A[q])); k=q
            k+=1
        out.append(L)
    return out
