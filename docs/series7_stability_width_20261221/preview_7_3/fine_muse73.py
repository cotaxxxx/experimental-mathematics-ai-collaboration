# audit: own model. (a) does a valley exist at g=80200.25..80204 for R=2000?  (b) mimic the maker's rule: frozen-Hessian Newton started at the coarse (R=750) valley near the coarse fold
import sys; src=open('/home/claude/p73/chk_muse73.py').read().split("res={}")[0]; exec(src)
P.tree=lambda z,ge:t0(z,ge,2/3,2/3)
def path(R,gs):
    cutcas(R); z=ok(y0,79966,2/3,2/3)[0]
    for g in gs: 
        q=ok(z,float(g),2/3,2/3)
        if not q: print('R',R,'no valley at',g); return z
        z=q[0]
    print('R',R,'valley at',gs[-1],'V %.3f'%q[1],'min eig %.3g'%q[2],flush=True); return z
gs=[80046,80126,80166,80186,80194,80198,80199.5,80200]
yc=path(750.,gs); yf=path(2000.,gs+[80200.25,80202,80203,80204])
cutcas(2000.)
sc=np.array([1]*7+[1e-6,1e-5,1e-3])
def ev(x,g):
    P.tree=lambda z,ge:t0(z,ge,2/3,2/3); v,gr=P.E(x,g); return v*U,gr*U*sc
def hs(x,g):
    P.tree=lambda z,ge:t0(z,ge,2/3,2/3); return P.Hs(x,g)*U*np.outer(sc,sc)
def fine(x,g,H=None,maxit=12):
    v,gr=ev(x,g); H=hs(x,g) if H is None else H
    for it in range(maxit):
        if abs(gr).max()<1e-7: break
        s=np.linalg.solve(H,-gr); m=abs(s[:7]).max(); lam=1. if m<=.2 else .2/m
        while lam>1e-4:
            xn=x+lam*s*sc; vn,gn=ev(xn,g)
            if vn<=v+1e-9 or abs(gn).max()<abs(gr).max(): break
            lam*=.5
        x,v,gr=xn,vn,gn
    return x,v,abs(gr).max(),it
for g in (80200.,80200.25,80202.):
    x,v,r,it=fine(yc,g); print('mimic from coarse valley: g',g,'V %.3f'%v,'residual %.1e'%r,'-> ok' if r<1e-4 else '-> fails (would lead to X)')
print('from the valley at 80154 instead:')
cutcas(2000.); z=path(2000.,[80046,80126,80154]); 
for g in (80170,80186,80198,80202.):
    x,v,r,it=fine(z,g); print('  g',g,'residual %.1e'%r,'ok' if r<1e-4 else 'fails'); z=x if r<1e-4 else z
