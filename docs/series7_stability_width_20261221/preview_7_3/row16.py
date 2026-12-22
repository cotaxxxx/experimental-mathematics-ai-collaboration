import sys; src=open('/home/claude/p73/lastcell73.py').read().split("n1s=[2/3")[0]; exec(src)
a=2/3+4*5/3; P.tree=lambda z,ge:t0(z,ge,a,2/3)
jl=max(j for j in range(184) if key[16,j]!='X'); print('n1=%.4f'%a,'key last valley g',78800+8*jl+2)
for R in (1500.,2200.):
    P.J=P.lattice(R); y=np.zeros(10); y[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
    n=2/3; g=79900.; z=y
    P.tree=lambda z,ge:t0(z,ge,2/3,2/3); z=ok(z,g,2/3,2/3)[0]
    for n,g in ((2,79890.),(10/3,79860.),(14/3,79800.),(6,79740.),(22/3,79650.)): z=ok(z,g,n,2/3)[0]
    P.tree=lambda z,ge:t0(z,ge,a,2/3)
    for tg in (79800,79880,79922,79930): z=ok(z,float(tg),a,2/3)[0]
    P.tree=lambda z,ge:t0(z,ge,a,2/3)
    x=inv(z)
    for g in (79934,79936,79937,79937.5,79938,79938.5,79939,79940):
        x2,s,it=newton(x,float(g)); f,H=fh(x2,float(g)); v=P.E(to_log(x2),float(g))[0]*U
        print('R',R,'g',g,s,it,'V %.3f'%v,'min eig (scaled) %.3g'%np.linalg.eigvalsh(H/np.sqrt(np.outer(np.diag(H),np.diag(H))))[0],flush=True)
        if s=='ok': x=x2
