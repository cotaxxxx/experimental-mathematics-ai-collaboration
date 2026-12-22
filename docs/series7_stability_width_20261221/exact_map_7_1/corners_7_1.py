"""Exact types at the four corners of the 36 cells whose 9 inner sample points show one type (gamma>0 corners; gamma=1/10^6 stands in for gamma=0)."""
import sys
sys.argv=['x','../result_7_1','/dev/null']
from fractions import Fraction as F
from exact_map_7_1 import tup
n=ok=0
for l in open('EXACT_MAP_7_1_MAIN.csv',encoding='utf-8').read().splitlines()[1:]:
    i,j,a=l.split(';'); i,j=int(i),int(j)
    if not a.startswith('CROSSED') or (i,j)==(1,0): continue
    T={tup(F(u,40),F(v,8) if v else F(1,10**6)) for u in(i,i+1) for v in(j,j+1)}; n+=1; ok+=len(T)>1
    if len(T)<2: print('one type only',i,j,T)
print('cells',n,'with two or more types at the corners',ok)
