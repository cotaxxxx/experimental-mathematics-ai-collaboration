import json,csv
from m74 import *
from fractions import Fraction as Q
A=json.load(open('small1.json'))+json.load(open('small-1.json')); D={r[0]:r for r in A}; Y={round((r[0]-2/3)*.75):np.array(r[4]) for r in json.load(open('far1.json'))}; Y[0]=Y0; w=csv.writer(open('key_7_4_float.csv','w'),lineterminator='\n'); w.writerow(['k','n1','g_zero','g_neg','v_neg','g_pos','v_pos','ppm_pos'])
for k in range(-100,100):
    r=D[k]; y=Y[k if k>=0 else -k-1]; s=zero(y,r[2],r[1]); gp=r[3]; a=valley(s[0],gp-8,r[1]); b=valley(s[0],gp,r[1]); assert a[1]<0<b[1] and a[3]>0 and b[3]>0
    w.writerow([k,Q(2,3)+Q(4*k,3),'%.6f'%s[1],int(gp-8),'%.7f'%a[1],int(gp),'%.7f'%b[1],'%.6f'%(b[2]*1e6)])
