# audit float preview, no proof. Own code only.
import sys,math,numpy as np
sys.path.insert(0,'/home/claude/p73')
import dsM_preview as P
P.J=P.lattice(1500.)
t0=P.tree
U=P.D0/(np.prod(P.L0)/16*2/(2*np.pi)**8)*1e36
def setn(a,b): P.tree=lambda x,ge:t0(x,ge,a,b)
def run(a,b,x,g0=79966):
    setn(a,b)
    def ok(x,g):
        try: y,v,ev,r=P.solve(x,g,25)
        except Exception: return None
        return (y,v*U,ev[0]) if (r<1e-8 and ev[0]>0 and np.abs(y[:7]).max()<1.5) else None
    s=ok(x,g0)
    if s is None: return None
    out={g0:s}
    for sg in (8,-8):
        y=s[0];g=g0
        for k in range(120):
            g+=sg; q=ok(y,g)
            if q is None: out['fail%+d'%sg]=g; break
            out[g]=q;y=q[0]
            if sg<0 and q[1]<0: break
    return out
x=np.zeros(10); x[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
r=run(2/3,2/3,x)
ks=sorted(k for k in r if isinstance(k,int))
for k in ks[:4]+ks[-6:]: print(k+2,'V=%.4f'%r[k][1],'mineig=%.4g'%r[k][2],'rho=%.5f'%math.exp(r[k][0][:7].sum()/7),flush=True)
print({k:v+2 for k,v in r.items() if not isinstance(k,int)}, 'positive count',sum(r[k][1]>0 for k in ks))
base=r[79966][0]
print('--- other n1,n2 (continuous in n, g scanned on grid 79966+8k)')
y=base
for a in (0,2/3,2,10/3,14/3,6):
  for b in (2/3,2):
    # locate any g with a minimum by scanning start values
    best=None
    for g0 in (79966,79966-160,79966-400,79966-800,79966-1600):
        q=run(a,b,base,g0)
        if q: best=q;break
    if not best: print('n1=%.3f n2=%.3f no min found'%(a,b),flush=True);continue
    ks=sorted(k for k in best if isinstance(k,int)); pos=[k for k in ks if best[k][1]>0]
    print('n1=%.3f n2=%.3f'%(a,b),'positive g:',(pos[0]+2,pos[-1]+2,len(pos)) if pos else None,'scanned',ks[0]+2,ks[-1]+2,flush=True)
