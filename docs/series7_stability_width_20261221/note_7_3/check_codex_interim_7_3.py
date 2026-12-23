# usage: python3 -I note_7_3/check_codex_interim_7_3.py   (from the folder that holds result_7_3/ and note_7_3/)
import csv,numpy as np
D=''
R=lambda f:list(csv.DictReader(open(D+f)))
c={int(r['k'])+11:r for r in R('note_7_3/recompute/recompute_7_3_columns.csv')}; e={int(r['i']):(float(r['zero_lo']),float(r['zero_hi'])) for r in R('result_7_3/primary/edges_main.csv')}
n=lambda i:(4*i-42)/3
print('pair: max mid diff',max(abs(sum(e[i])-sum(e[21-i]))/2 for i in range(11)),' interval bound',max(max(e[i][1]-e[21-i][0],e[21-i][1]-e[i][0]) for i in range(11)),' smallest certain',[round(max(e[i][0]-e[21-i][1],e[21-i][0]-e[i][1]),8) for i in range(11)])
for deg in (3,4,5,6):
    o=[]
    for name,ids in (('n1>0',range(11,22)),('n1<0',range(10,-1,-1)),('all, start 2/3',list(range(11,22))+list(range(10,-1,-1)))):
        x=np.array([n(i)**2 for i in ids])/196; s=np.array([float(c[i]['slope_dg0_dn1sq']) for i in ids]); g=np.array([sum(e[i])/2 for i in ids]); P=np.polyint(np.polyfit(x,s,deg)); o.append((name,'%.6f'%np.abs(g[0]+196*(np.polyval(P,x)-np.polyval(P,x[0]))-g).max()))
    print(deg,o)
