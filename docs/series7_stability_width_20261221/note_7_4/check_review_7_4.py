# audit check of the review's points. usage: python3 -I note_7_4/check_review_7_4.py (from the series folder)
import csv,json,math
A={}
for r in csv.DictReader(open('result_7_4/primary/cells_primary.csv')): A.setdefault(int(r['k']),[]).append((int(r['g_eff']),(float(r['v_lo'])+float(r['v_hi']))/2))
s={k:v[1][1]-v[0][1] for k,v in A.items()}; u={k:A[k][1][1]/s[k] for k in A}; z={k:A[k][1][0]-8*u[k] for k in A}
def ks(x): x=sorted(x); n=len(x); return max(max((i+1)/n-v,v-i/n) for i,v in enumerate(x))
def pk(D,n):
    # exact two-sided KS p (Marsaglia-Tsang-Wang)
    k=int(n*D)+1; m=2*k-1; h=k-n*D; H=[[1. if i-j+1>=0 else 0. for j in range(m)] for i in range(m)]
    for i in range(m): H[i][0]-=h**(i+1); H[m-1][i]-=h**(m-i)
    H[m-1][0]+=max(2*h-1,0)**m
    for i in range(m):
        for j in range(m):
            if i-j+1>0: H[i][j]/=math.factorial(i-j+1)
    mm=lambda a,b:[[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
    Z=[[float(i==j) for j in range(m)] for i in range(m)]; e=0; b=H; q=n
    while q:
        if q&1: Z=mm(Z,b)
        q>>=1
        if q: b=mm(b,b)
    v=Z[k-1][k-1]
    for i in range(1,n+1): v*=i/n
    return 1-v
print('expected size',1/sum(1/x for x in s.values()))
d=[abs(u[k]-u[-1-k]) for k in range(100)]; print('pairs |u+ - u-| range',min(d),max(d),' step of g_pos ±4:',all(abs(A[k][1][0]-A[-1-k][1][0])==4 for k in range(100)))
w=[2*min(u[k],u[-1-k]) for k in range(100)]; D=ks(w); print('KS 200',ks(u.values()),'KS of 100 pairs',D,'exact p',pk(D,100))
dg={k:z[k+1]-z[k] for k in range(99)}; print('g0 change per column near multiples of 4:',[(k,round(dg[k],2)) for k in range(64,84)]); print('g_pos change',[A[k+1][1][0]-A[k][1][0] for k in range(64,84)])
P=1; m=min(v[1][1] for v in A.values())
for x in s.values(): P*=1-m/x
Pp=1
for k in range(100): Pp*=1-m/s[k]-m/s[-1-k]
print('chance independent',1-P,'pairs exclusive',1-Pp,'median ~',math.log(2)/sum(1/x for x in s.values()))
T=json.load(open('preview_7_4_test/test_n2_2.json')); U={r[0]:(r[3]-r[2])/8 for r in T}; K=[k for k in U if k>=0 and -1-k in U]; d=[abs(U[k]-U[-1-k]) for k in K]; w=[2*min(U[k],U[-1-k]) for k in K]; D=ks(w)
print('n2=2: columns',len(U),'pairs',len(K),'|diff|',min(d),max(d),'KS pairs',D,'p',pk(D,len(K)))
g=[(r[4],r[4]/((r[3]-r[2])/8)) for r in T]; m=min(x[0] for x in g); print('n2=2 smallest %.4g expected size %.4g'%(m,1/sum(1/x[1] for x in g)),'chance',1-math.prod(1-min(1,m/x[1]) for x in g))
print('max |n1|',max(abs(2/3+4*k/3) for k in A))
