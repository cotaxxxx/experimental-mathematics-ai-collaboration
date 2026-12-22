# audit: does a single Newton search (residual-decreasing step halving, their rule) from the previous valley reach the last valley cell of each row?
import sys,math; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
import csv
P.J=P.lattice(1500.)
key={}
for r in csv.DictReader(open('/home/claude/seal73/key_main_float_7_3.csv')): key[int(r['i']),int(r['j'])]=r['label']
S0=np.array([8276,185,123,1244,93,196.]); D0=np.array(P.L0)
# their coordinates: x0 (a/l), lengths ratios, d*100
q=(2*math.pi)**3
def to_log(x):
    Y,U_,V_,F,W,Z=S0*x[1:7]; X=F*F*U_*V_*Z/(2*q*Y*(1+x[0]/100)); return np.concatenate([np.log(np.array([X,Y,U_,V_,F,W,Z])/D0),x[7:]/100])
def Jac(x):
    J=np.zeros((10,10)); x_=x
    J[0,0]=-1/(100*(1+x[0]/100)); J[0,1]=-1/x[1]; J[0,2]=1/x[2]; J[0,3]=1/x[3]; J[0,4]=2/x[4]; J[0,6]=1/x[6]
    for k in range(6): J[k+1,k+1]=1/x[k+1]
    for k in (7,8,9): J[k,k]=.01
    return J
def fh(x,g):
    z=to_log(x); v,gr=P.E(z,g); J=Jac(x); f=J.T@gr*U; h=np.zeros((10,10))
    for k in range(10):
        e=np.zeros(10); s=1e-6 if k else 1e-5; e[k]=s
        a=Jac(x+e).T@P.E(to_log(x+e),g)[1]; b=Jac(x-e).T@P.E(to_log(x-e),g)[1]; h[k]=(a-b)/(2*s)*U
    return f,(h+h.T)/2
def newton(x,g):
    f,H=fh(x,g); r=np.abs(f).max()
    for it in range(60):
        if r<=2e-4: return x,'ok' if np.linalg.eigvalsh(H)[0]>0 else 'saddle',it
        d=np.linalg.solve(H,-f)
        for k in range(11):
            y=x+d*2.**-k
            if abs(y[0])>40 or (y[1:7]<.25).any() or (y[1:7]>4).any() or (abs(y[7:])>10).any(): continue
            ff,HH=fh(y,g)
            if np.abs(ff).max()<r: x,f,H,r=y,ff,HH,np.abs(ff).max(); break
        else: return x,'linesearch r=%.1e'%r,it
    return x,'cap',it
def inv(z):
    L=P.L0*np.exp(z[:7]); X,Y,U_,V_,F,W,Z=L
    return np.array([100*(F*F*U_*V_*Z/(2*q*X*Y)-1),*(L[1:]/S0),*(z[7:]*100)])
n1s=[2/3+4*(i-11)/3 for i in range(22)]
base=np.zeros(10); base[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
import time; T=time.time()
for side in (range(11,22),range(10,-1,-1)):
    y=base; g0=79930.
    for i in side:
        P.tree=lambda z,ge,a=n1s[i]:t0(z,ge,a,2/3)
        jl=max(j for j in range(184) if key[i,j]!='X'); c=6 if i%2 else 2; m=None
        for dg in range(0,-420,-15):
            m=ok(y,g0+dg,n1s[i],2/3)
            if m and m[1]>20: break
        y=m[0]; g0+=dg; z=y; g=g0; tgt=78800+8*(jl-2)+c
        while g<tgt: g=min(g+8,tgt); z=ok(z,g,n1s[i],2/3)[0]
        P.tree=lambda z,ge,a=n1s[i]:t0(z,ge,a,2/3)
        x=inv(z); out=[]
        for j in (jl-1,jl,jl+1):
            x2,s,it=newton(x,78800+8*j+c); out.append((j-jl,s,it))
            if s=='ok': x=x2
        print(i,out,'%.0fs'%(time.time()-T),flush=True)
