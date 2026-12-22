import sys; sys.argv=['x','0']
src=open('/home/claude/p73/cont73.py').read().split("if sys.argv[1]")[0]; exec(src)
# n2 in small steps: use tangent shift found by solving 11th unknown g with V fixed at 57 (continuation at fixed energy)
def at_energy(y,g,a,b,target=57.):
    for _ in range(12):
        s=ok(y,g,a,b)
        if s is None: return None
        y=s[0]; s2=ok(y,g+1,a,b)
        if s2 is None: return None
        d=(target-s[1])/(s2[1]-s[1]); g+=max(-60,min(60,d))
        if abs(d)<.01: return y,g,s
    return None
for direction in (1,-1):
    y=np.zeros(10); y[7:]=[8.83e-8,9.946e-6,-6.0395e-4]; g=79930.; b=2/3; h=.002*direction; slope=0; prev=None; tprint=0
    r=at_energy(y,g,2/3,b); y,g,_=r; prev=(b,g,y); print('start',b,g,flush=True); n=0
    dy=0*y; import time; T=time.time()
    while time.time()-T<110 and 0<b<8:
        q=at_energy(y+dy*h,g+slope*h,2/3,b+h)
        if q is None:
            h/=2
            if abs(h)<1e-6: print('stuck at n2=%.5f g=%.1f'%(b,g)); break
            continue
        dy=(q[0]-y)/h; slope=(q[1]-g)/h; b+=h; y,g=q[0],q[1]; n+=1
        if n%12==0: print('n2=%.4f g_eff(V=57)=%.1f slope %.3g mineig %.3g L=%s'%(b,g,slope,q[2][2],np.array2string(P.L0*np.exp(y[:7]),precision=4)),flush=True)
        if abs(h)<.1: h*=1.3
    print('end',b,g)
