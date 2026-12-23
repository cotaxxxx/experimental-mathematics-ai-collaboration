import sys,math,csv; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
P.J=P.lattice(2200.); base=np.zeros(10); base[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
R='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/result_7_3/primary/edges_main.csv'
zz={int(r['i']):(float(r['zero_lo'])+float(r['zero_hi']))/2 for r in csv.DictReader(open(R))}
y=base; X=[];A=[];B=[];G=[]; q=(2*math.pi)**3
for i in range(11,22):
    n1=2/3+4*(i-11)/3; g=zz[i]; r=ok(y,g,n1,2/3); y=r[0]
    L=P.L0*np.exp(y[:7]); Xx,Y,U_,V_,F,W,Z=L; dx,dy,dw=y[7:]; l=8*q/(U_*V_*F*Z); r1=q*n1/(Xx*V_*W*Z); r3=q*g/(Xx*Y*F*Z)
    simple=-(Y*F/(V_*W))**2/(2*g); full=-(r1/n1)*(r1-l*dw*dx)/(2*n1)/((r3/g)*(r3-l*dx*dy))
    X.append(n1*n1);A.append(simple);B.append(full);G.append(g); print('%.3f V=%.4f simple %.4f full %.4f'%(n1,r[1],simple,full))
X=np.array(X);G=np.array(G)
for nm,S in(('simple',A),('full',B)):
    I=np.polyint(np.polyfit(X,S,3)); p=G[0]+np.polyval(I,X)-np.polyval(I,X[0]); print(nm,'max err',np.abs(p-G).max(),'end',(p-G)[-1])
