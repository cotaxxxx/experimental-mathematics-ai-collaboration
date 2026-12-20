# 6-4: float scan (audit). Where does the small root of E cross the left end r_lo of the primary bundle's isolate call?
# Usage: python3 -I endpoint_crossing_scan_6_4.py primary_cells_main.csv checker_cells_main.csv
import numpy as np, csv, sys
from fractions import Fraction
def rlo_of(Arp):
    r=0.5
    while r>Arp/2: r/=2
    return r
def E(r,w,g): return r**6-r**5+2*w*r**4+(2*g-3)*w*r**3+(w-4*g)*w*r**2+2*g*w**2*r+g**2*w**2
def cell_flag(i,j,check):
    ws=np.linspace(i/64,(i+1)/64,41); gs=[0.0] if check else np.linspace(j/8,(j+1)/8,41)
    signs=set(); rl=set()
    for w in ws:
        rp=(2+np.sqrt(4-3*w))/3; PA=2*rp*rp-rp**3-w*rp
        for g in gs:
            pa=PA-w*g
            if pa<=0: continue
            Arp=rp*rp*pa/(rp**3+w*rp+w*g); r=rlo_of(Arp); rl.add(r)
            signs.add((r,np.sign(E(r,w,g))))
    # crossing: same r_lo with both signs
    return any((r,1.0) in signs and (r,-1.0) in signs for r in rl)
# check model column 22
print('check col', [i for i in range(64) if cell_flag(i,0,True)])
P={}
for r in csv.DictReader(open(sys.argv[1])): P[(int(r['i']),int(r['j']))]=r
M={}
for r in csv.DictReader(open(sys.argv[2])): M[(int(r['i']),int(r['j']))]=r
flag=[(i,j) for i in range(64) for j in range(64) if cell_flag(i,j,False)]
und=lambda T,c:T[c]['status']=='UNDECIDED'
print('main cells where E(r_lo) changes sign:',len(flag))
print('  primary undecided among them:',sum(und(P,c) for c in flag),' checker counted among those:',sum(und(P,c) and not und(M,c) for c in flag))
print('  primary SIGN undecided total:',sum(1 for c in P if und(P,c) and P[c]['reason']=='SIGN'),' primary-undecided & checker-counted total:',sum(1 for c in P if und(P,c) and not und(M,c)))
