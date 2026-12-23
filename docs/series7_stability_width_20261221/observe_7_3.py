# observations on the opened results (after the comparison). python3 -I observe_7_3.py
import csv
from decimal import Decimal as D
import numpy as np
R='result_7_3/'
p={(int(x['i']),int(x['j'])):x for x in csv.DictReader(open(R+'primary/cells_main.csv',encoding='utf-8'))}
c={(int(x['i']),int(x['j'])):x for x in csv.DictReader(open(R+'check/cells_main.csv',encoding='utf-8'))}
e={int(x['i']):x for x in csv.DictReader(open(R+'primary/edges_main.csv',encoding='utf-8'))}
g=lambda i,j:78800+8*j+(6 if i%2 else 2)
n=lambda i:(4*i-42)/3
print('row n1 #N #P #X  first P  last valley  first X  g_zero  P without checker')
z=[]
for i in range(22):
    s=''.join(p[i,j]['status'] for j in range(184)); a,b,x=s.count('N'),s.count('P'),s.count('X')
    assert s=='N'*a+'P'*b+'X'*x
    z.append(float(e[i]['zero_lo'])); print(i,'%7.3f'%n(i),a,b,x,g(i,a),g(i,a+b-1),g(i,a+b),'%.4f'%z[-1],sum(c[i,j]['status']=='U' for j in range(184)),'bracket width %.1f..%.1f'%(g(i,a+b-1)-z[-1],g(i,a+b)-z[-1]))
print('\nsmallest positive V (1e-36 M4^4):')
P=sorted((D(p[k]['v_lo']),D(p[k]['v_hi']),k) for k in p if p[k]['status']=='P')
for lo,hi,k in P[:6]: print('  n1=%.4f g=%d'%(n(k[0]),g(*k)),lo,hi,'| checker',c[k]['status'],c[k]['v_lo'],c[k]['v_hi'])
print('largest positive:',P[-1]); r=p[11,145]; print('paper point g=79966',r['v_lo'],r['v_hi'],'checker',c[11,145]['v_lo'],c[11,145]['v_hi'])
x2=np.array([n(i)**2 for i in range(22)]); z=np.array(z)
for deg in (1,2,3):
    f=np.polyfit(x2,z,deg); print('g_zero = poly deg',deg,'in n1^2:',f[::-1],'max residual %.4f'%abs(np.polyval(f,x2)-z).max())
for nm,h in (('g^2',lambda t:t*t),('1/g',lambda t:1/t),('ln g',np.log)):
    f=np.polyfit(x2,h(z),1); inv={'g^2':np.sqrt,'1/g':lambda t:1/t,'ln g':np.exp}[nm]; print(nm,'linear in n1^2: max residual in g %.3f'%abs(inv(np.polyval(f,x2))-z).max())
print('asymmetry g_zero(-n1)-g_zero(n1):',[round(z[10-k]-z[11+k],7) for k in range(11)])
