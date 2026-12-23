import sys,math; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
base=np.zeros(10); base[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
def fold(i,cut):
    n1=2/3+4*(i-11)/3; P.J=P.lattice(cut); z=base; g=79966.; S=[]
    if i!=11: return
    for h in (16,8,4,2,1,.5,.25,.12,.06,.03,.015):
        while True:
            r=ok(z,g+h,n1,2/3)
            if not r or r[2]<=0: break
            z=r[0]; g+=h; S.append((g,r[2]))
    # near fold: lowest eigenvalue^2 linear in g
    a=np.array(S[-8:]); c=np.polyfit(a[:,0],a[:,1]**2,1); print(cut,P.J.shape[1],'last valley g',g,'extrap',-c[1]/c[0],flush=True)
for cut in (1300.,1700.,2200.,2800.): fold(11,cut)
