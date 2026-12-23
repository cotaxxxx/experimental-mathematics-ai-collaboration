import json,sys
from m74 import *
sg=int(sys.argv[1]); o=json.load(open('far1.json')); rows=[]
o=[[2/3,79855.643246,0,0,Y0.tolist()]]+o
for n,g,_,_,y in o:
    k=round((n-2/3)*3/4); 
    if sg<0: n=-n; k=-k-1; assert abs(2/3+4*k/3-n)<1e-9
    try:
        r=zero(np.array(y),g,n)
        if r is None: continue
        y1,g0=r[:2]; res=(-2+4*k)%8; gc=g0+((res-g0)%8); s=valley(y1,gc,n)
        if s is None: rows.append((k,n,g0,gc,None)); continue
        rows.append((k,n,g0,gc,s[1],s[2]*1e6,s[3],float(np.prod(L0*np.exp(y1[:7])))))
    except Exception as e: rows.append((k,n,g0,gc,None))
json.dump(rows,open(f'small{sg}.json','w')); print(sg,len(rows),sum(r[4] is None for r in rows))
