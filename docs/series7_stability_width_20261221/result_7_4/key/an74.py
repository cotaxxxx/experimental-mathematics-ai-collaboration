import json,numpy as np
R=json.load(open('small1.json'))+json.load(open('small-1.json')); A=[r for r in R if r[4] is not None]
print(len(R),len(A)); 
for r in sorted(A,key=lambda r:r[4])[:15]: print('k %4d n1 %9.3f g0 %.5f g %d gap %.5f V %.5f ppm %.4f eig %.1e'%(r[0],r[1],r[2],r[3],r[3]-r[2],r[4],r[5],r[6]))
print('by ppm of D'); 
for r in sorted(A,key=lambda r:r[5])[:6]: print(r[0],'%.3f gap %.5f V %.5f ppm %.5f'%(r[1],r[3]-r[2],r[4],r[5]))
u=np.array([(r[3]-r[2])/8 for r in A]); print('gap/8 hist',np.histogram(u,10,(0,1))[0],'KS',max(abs(np.sort(u)-(np.arange(len(u))+.5)/len(u))),1.36/len(u)**.5)
for K in (11,25,50,100,150,200):
    B=[r for r in A if -K<=r[0]<K]; print(K,len(B),'min V %.4f'%min(r[4] for r in B),'expected ~',round(1/sum(1/(r[4]/(r[3]-r[2])*8) for r in B),4))
print('V per step (8):',[(r[0],round(r[4]/(r[3]-r[2])*8,2)) for r in A[:200:20]])
