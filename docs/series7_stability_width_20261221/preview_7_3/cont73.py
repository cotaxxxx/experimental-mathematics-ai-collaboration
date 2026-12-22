import sys,math,numpy as np
sys.path.insert(0,'/home/claude/p73')
import dsM_preview as P
P.J=P.lattice(1300.)
t0=P.tree; U=P.D0/(np.prod(P.L0)/16*2/(2*np.pi)**8)*1e36
def ok(x,g,a,b):
    P.tree=lambda z,ge:t0(z,ge,a,b)
    try: y,v,ev,r=P.solve(x,g,30)
    except Exception: return None
    return (y,v*U,ev[0]) if (r<1e-8 and ev[0]>0 and np.abs(y[:7]).max()<2) else None
def edges(x,g,a,b):
    # continuous g: lower edge V=0 and upper edge (loss of minimum) by bisection from a point with a minimum
    s=ok(x,g,a,b)
    if s is None: return None
    def walk(sign,test,h=64.):
        y,gg=s[0],g; 
        if not test(s): return None
        while h>0.5:
            q=ok(y,gg+sign*h,a,b)
            if q and test(q): y,gg=q[0],gg+sign*h
            else: h/=2
        return y,gg
    if s[1]<0: 
        u=walk(1,lambda q:q[1]<0)
        s2=ok(u[0],u[1]+4,a,b); 
        if s2 is None: return None
        return edges(s2[0],u[1]+4,a,b)
    lo=walk(-1,lambda q:q[1]>0); hi=walk(1,lambda q:True)
    return lo,hi
def follow(axis,vals):
    y=np.zeros(10); y[7:]=[8.83e-8,9.946e-6,-6.0395e-4]; g=79966.; lo0=79858.
    for v in vals:
        a,b=(v,2/3) if axis==1 else (2/3,v)
        e=None
        for dg in [0,-20,-50,-100,-200,-400,20,50,100]:
            e=edges(y,g+dg,a,b)
            if e: break
        if not e: print('n%d=%.3f lost'%(axis,v),flush=True);return
        lo,hi=e; mid=(lo[1]+hi[1])/2; m=ok(lo[0],lo[1]+ (hi[1]-lo[1])*.25,a,b)
        y,g=(m[0],lo[1]+(hi[1]-lo[1])*.25) if m else lo
        L=P.L0*np.exp(y[:7]); print('n%d=%8.3f window g_eff %.0f..%.0f width %.0f  V(1/4) %.1f  L=%s'%(axis,v,lo[1],hi[1],hi[1]-lo[1],m[1] if m else -1,np.round(L,1)),flush=True)
if sys.argv[1]=='1': follow(1,[0,2/3,2,10/3,6,10,14,20,26,34,42,50,60,70,80,90,100,120,140,160,180,200])
else: follow(2,[2/3,.8,1,1.2,1.4,1.6,1.8,2,2.4,2.8,3.33,4,4.67,5.33,6])
