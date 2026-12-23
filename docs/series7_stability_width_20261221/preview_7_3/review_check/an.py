import json,csv,numpy as np
d=json.load(open('/home/claude/rev73b/ppm73.json')); o=d['out']; R='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/result_7_3/'
print('n',len(o),'missing',sum(x[2] is None for x in o))
pv={(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(R+'primary/cells_main.csv'))}
print('max |V-primary|',max(abs(x[2]-float(pv[x[0],x[1]]['v_lo'])) for x in o), 'statuses',{pv[x[0],x[1]]['status'] for x in o})
s=[x for x in o if x[3]<279]; print('V<279ppm of D:',len(s),'per row',sorted({i:sum(1 for x in s if x[0]==i) for i in range(22)}.items()))
print('contiguous from bottom:',all(sorted(x[1] for x in s if x[0]==i)==sorted(x[1] for x in o if x[0]==i)[:sum(1 for x in s if x[0]==i)] for i in range(22)))
m=min(o,key=lambda x:x[2]); print('min',m,'ratio',279/m[3]); print('paper',[x for x in o if x[:2]==[11,145]])
V279=[x[2] for x in s]; print('largest V among them',max(V279),'smallest among others',min(x[2] for x in o if x[3]>=279))
z={int(r['i']):(float(r['zero_lo'])+float(r['zero_hi']))/2 for r in csv.DictReader(open(R+'primary/edges_main.csv'))}
print('pair zero diffs max',max(abs(z[i]-z[21-i]) for i in range(11)))
n=[2/3+4*(i-11)/3 for i in range(22)]; x=np.array([n[i]**2 for i in range(11,22)]); sl=np.array([d['slopes'][str(i)] for i in range(11,22)]); g=np.array([z[i] for i in range(11,22)])
print('slopes',sl.round(4)); c=np.polyfit(x,sl,2); I=np.polyint(c); pred=g[0]+np.polyval(I,x)-np.polyval(I,x[0]); print('integrated err',(pred-g).round(4))
print('slope intercept, quad coeff/2',np.polyval(c,0),c[1]/2)
A=np.array([[1,n[i]**2,n[i]**4] for i in range(22)]); w=np.array([z[i] for i in range(22)]); q=np.linalg.lstsq(A,w,rcond=None)[0]; print('fit',q,abs(A@q-w).max())
print('range of zeros',max(w)-min(w))
