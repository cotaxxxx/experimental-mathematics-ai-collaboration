import sys,json; sys.argv=['x','0']
src=open('/home/claude/p73/cont73.py').read().split("def follow")[0]; exec(src)
from fractions import Fraction as Fr
# allowed (p1,p2,p1',p2') = 4 mod 8, g = 0 mod 8, c0=-8; n1=p1+5p1'/6, n2=p2+5p2'/6=2/3
res={}
for p2 in range(-396,400,8):
  for q2 in range(-396,400,8):
    if Fr(p2)+Fr(5*q2,6)!=Fr(2,3): continue
    for p1 in range(-196,200,8):
      for q1 in range(-196,200,8):
        n1=Fr(p1)+Fr(5*q1,6)
        if abs(n1)<=14: res.setdefault(n1,set()).add((Fr(q1*q2,-8))%8)
rows=sorted(res); print(len(rows),{str(k):[str(v) for v in res[k]] for k in rows})
out=[]
y0=np.zeros(10); y0[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
def side(seq):
    y,g=y0,79900.
    for n in seq:
        a=float(n); e=None
        for dg in range(0,-420,-15):
            e=edges(y,g+dg,a,2/3)
            if e: break
        if not e: print('lost',n); return
        lo,hi=e; c=int(next(iter(res[n])))
        gs=[k for k in range(int(math.ceil(lo[1]))-2,int(hi[1])+3) if k%8==c]
        cnt=0;yy=lo[0];vals=[]
        for k in gs:
            q=ok(yy,k,a,2/3)
            if q: yy=q[0]; vals.append((k,q[1])); cnt+=q[1]>0
        m=ok(lo[0],lo[1]+80,a,2/3); y,g=m[0],lo[1]+80
        out.append((str(n),a,c,lo[1],hi[1],cnt,vals[0],vals[-1])); print(out[-1],flush=True)
side([n for n in rows if n>0]); side([n for n in rows[::-1] if n<0])
json.dump(out,open('map73.json','w'))
print('rows',len(out),'total positive',sum(o[5] for o in out))
