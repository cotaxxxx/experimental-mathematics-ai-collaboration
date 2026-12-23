import sys,json,math,time
from m74 import *
def nxt(g0,k1,k2):
    r=(-2+4*(k1+k2))%8; return g0+((r-g0)%8)
def run(axis,sgn,kmax,step=1):
    r=zero(Y0,79855.64,2/3); y,g=r[:2]; out=[]; prev=None; k=0
    while abs(k)<=kmax:
        n=2/3+4*k/3; a,b=(n,2/3) if axis==1 else (2/3,n)
        # predictor
        if k==0: r=(y,g,r[2])
        else:
            yy,gg=(y,g) if prev is None else (2*y-prev[0],2*g-prev[1]); 
            try: r=zero(yy,gg,a,b)
            except Exception: r=None
            if r is None or r[2]<=0 or abs(r[1]-gg)>2000: print('lost at k',k,'n',n,None if r is None else r[1:]); break
            prev=(y,g); y,g=r[:2]
        kk=(k,0) if axis==1 else (0,k); s=nxt(g,*kk); out.append((k,n,g,s-g,r[2],(L0*np.exp(y[:7])).tolist())); k+=sgn*step
    return out
if __name__=='__main__':
    for ax,sg,km in ((1,1,100),(2,1,60),(2,-1,60)):
        t=time.time(); o=run(ax,sg,km); json.dump(o,open(f'f{ax}{"p" if sg>0 else "m"}.json','w')); print('axis',ax,sg,'cols',len(o),'%.0fs'%(time.time()-t))
        for r in o[:4]+o[4::8]+o[-1:]: print(r[0],'%.3f g0 %.5f gap %.4f eig %.2e'%r[1:5],['%.4g'%z for z in r[5]])
