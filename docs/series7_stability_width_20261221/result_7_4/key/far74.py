import json,time,functools
print=functools.partial(print,flush=True)
from follow74 import *
def cont(axis,targets,h0):
    r=zero(Y0,79855.64,2/3); y,g=r[:2]; t=2/3; prev=None; o=[]; T0=time.time(); h=h0
    for T in targets:
        if time.time()-T0>200: break
        while abs(t-T)>1e-12:
            if time.time()-T0>200: return o,(t,g,(L0*np.exp(y[:7])).tolist())
            st=math.copysign(min(h,abs(T-t)),T-t); n=t+st
            if prev: f=st/(t-prev[2]); yy=y+f*(y-prev[0]); gg=g+f*(g-prev[1])
            else: yy,gg=y,g
            try: r=zero(yy,gg,*((n,2/3) if axis==1 else (2/3,n)))
            except Exception: r=None
            if r is None or r[2]<=0 or np.abs(r[0]-yy)[:7].max()>.05: 
                h=abs(st)/2
                if h<1e-4: return o,(t,g,(L0*np.exp(y[:7])).tolist())
                continue
            prev=(y,g,t); y,g=r[:2]; t=n; h=min(h*1.5,h0)
        o.append((T,g,r[2],(L0*np.exp(y[:7])).tolist(),y.tolist()))
        if time.time()-T0>230: break
    return o,(t,g,(L0*np.exp(y[:7])).tolist())
if __name__=='__main__':
    o,e=cont(1,[2/3+4*k/3 for k in range(1,1200)],4/3); json.dump(o,open('far1.json','w')); print('n1 cols',len(o),'end',e)
    for r in o[::40]+o[-1:]: print('%.2f g0 %.4f eig %.2e'%r[:3],['%.4g'%z for z in r[3]])
    o,e=cont(2,[2/3+.1*k for k in range(1,60)],.05); print('n2 up',len(o),'end',e)
    for r in o: print('%.3f g0 %.3f eig %.2e'%r[:3],['%.4g'%z for z in r[3]])
