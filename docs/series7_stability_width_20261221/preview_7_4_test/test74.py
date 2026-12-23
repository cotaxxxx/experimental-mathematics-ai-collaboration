# sealed prediction test on n2=2 (columns not looked at before the seal, commit e35b9f5)
import json,math,sys,time
from m74 import *
def cont(y,g,a,b,ta,tb,h0,T1):
    # straight path in (n1,n2) from (a,b) to (ta,tb)
    t=0.; prev=None; h=h0; D=max(abs(ta-a),abs(tb-b))
    while t<1-1e-13:
        if time.time()>T1: return None
        st=min(h/D,1-t); n=t+st
        if prev: f=st/(t-prev[2]); yy=y+f*(y-prev[0]); gg=g+f*(g-prev[1])
        else: yy,gg=y,g
        try: r=zero(yy,gg,a+n*(ta-a),b+n*(tb-b))
        except Exception: r=None
        if r is None or r[2]<=0 or np.abs(r[0]-yy)[:7].max()>.08:
            h/=2
            if h<1e-4: return None
            continue
        prev=(y,g,t); y,g=r[:2]; t=n; h=min(h*1.5,h0)
    return y,g
T0=time.time(); r=zero(Y0,79855.64,2/3); y,g=r[:2]; s=cont(y,g,2/3,2/3,2/3,2.,.05,T0+100); print('n2=2 start',s and s[1],'%.0fs'%(time.time()-T0),flush=True)
rows=[]
for sg in (1,-1):
    y,g=s; k=0; T1=time.time()+210; a=2/3; pv=None
    while True:
        if not (sg<0 and k==0):
            res=(-2+4*(k+1))%8; gc=g+((res-g)%8); v=valley(y,gc,a,2.)
            rows.append((k,a,float(g),float(gc),float(v[1]) if v and v[3]>0 else None))
        k+=sg; b=2/3+4*k/3; q=cont(y,g,a,2.,b,2.,.34,T1)
        if q is None: print('stop at k',k,'%.0fs'%(time.time()-T0),flush=True); break
        y,g=q; a=b
json.dump(rows,open('test_n2_2.json','w')); A=[r for r in rows if r[4]]; u=np.sort([(r[3]-r[2])/8 for r in rows]); N=len(u); D=max(np.max(np.arange(1,N+1)/N-u),np.max(u-np.arange(N)/N)); print('columns',N,'no valley at first point',N-len(A),'KS',D,'limit',1.36/N**.5)
m=min(A,key=lambda r:r[4]); P=1-np.prod([1-min(1,m[4]/(r[4]/((r[3]-r[2])/8))) for r in A]); print('min',m,'P',P); print('g0 range',rows[0][2],min(r[2] for r in rows),'hist',np.histogram(u,10,(0,1))[0])
