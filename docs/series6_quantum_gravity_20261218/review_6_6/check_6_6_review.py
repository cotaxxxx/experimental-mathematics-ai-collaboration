"""Independent post-run check for GeoEnclosure 6-6. Read only, Python >=3.9.
Usage: python -I check_6_6_review.py [path/to/result_6_6]
With no argument only the analytic reference grids are constructed.
No GeoEnclosure package, project script, ledger or network is used.
"""
from collections import Counter
from csv import reader
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import hashlib
import sys

GRID = tuple(product(range(64), repeat=2))
BH = "2,1,0,+,-,+"
FAST = "2,1,0,+,+,+"
PAIR = "0,1,1,+,-,+"
EMPTY = "0,0,0,none,none,none"

def require(test, detail):
    if not test:
        raise ValueError(detail)

def trim(poly):
    while poly and not poly[-1]:
        poly.pop()
    return poly

def positive_roots(coefficients):
    """Count distinct positive real roots by Sturm variations at 0+ and +inf.
    Input is in increasing order. Normalize only by positive constants.
    """
    p = trim(list(map(F, coefficients)))
    while p and p[0] == 0:
        p.pop(0)
    require(len(p) > 1, p)
    q = [i*p[i] for i in range(1,len(p))]
    chain = [p]
    while q:
        q = [v/abs(q[-1]) for v in q]
        chain.append(q)
        r = p[:]
        while len(r) >= len(q):
            fac = r[-1]/q[-1]
            shift = len(r)-len(q)
            for i,c in enumerate(q):
                r[i+shift] -= fac*c
            trim(r)
        p,q = q,[-v for v in r]
    def changes(seq):
        return sum(a*b < 0 for a,b in zip(seq,seq[1:]))
    return changes([next(v for v in p if v) for p in chain])-changes([p[-1] for p in chain])

def corner(i,j):
    w,g = F(i,40),F(j,8)
    h = positive_roots([w*g,w,-2,1])
    p = positive_roots([(w*g)**2,2*g*w*w,w*w,(2*g-1)*w,2*w,-3,1])
    if h == 1 or p == 1:
        return None
    return {(2,2):BH,(0,2):PAIR,(0,0):EMPTY}[h,p]

def main_grid():
    corners = {(i,j):corner(i,j) for i in range(1,65) for j in range(65)}
    print('degenerate corners:',[k for k,v in corners.items() if v is None])
    d = {}
    for i,j in GRID:
        lo,hi = corners.get((i,j)),corners[i+1,j+1]
        d[i,j] = lo if i != 0 and lo == hi else None
    return d

def rn_grid():
    # w=0 (equality), w=1 and 9/8 (double roots), and the damping reversal.
    # In x in [3/2,3], C has a single zero. x*(3-x)/2 decreases.
    lo,hi = F(22881413,10**7),F(22881414,10**7)
    C = lambda x: 2*x**3+6*x**2-36*x+27
    require(C(lo)<0<C(hi) and F(32,40)<hi*(3-hi)/2<lo*(3-lo)/2<F(33,40),'RN bracket')
    return {(i,j): (None if i in (0,32,39,40,44,45) else FAST if i<32 else
                    BH if i<39 else PAIR if i<44 else EMPTY) for i,j in GRID}

def load(folder,filename,sums,key=False):
    raw = (folder/filename).read_bytes()
    require(hashlib.sha256(raw).hexdigest()==sums[filename],filename)
    rows = reader(raw.decode('utf-8-sig').splitlines())
    head = next(rows)
    require(head == ('i,j,label' if key else 'i,j,status,h,L,t,s_Omega,s_lambda,s_Q,reason').split(','), head)
    d = {}
    for row in rows:
        k = int(row[0]),int(row[1])
        require(k not in d,k)
        if key:
            v = ','.join(row[2:])
            if v == 'UNDECIDED':
                d[k] = None
            else:
                fields = dict(s.split('=') for s in v.split(','))
                d[k] = ','.join(fields[c] for c in ['h','L','t','sO','sL','sQ'])
        else:
            require(len(row)==10 and row[2] in ('COUNTED','UNDECIDED'),row)
            d[k] = ','.join(row[3:9]) if row[2]=='COUNTED' else None
    require(set(d)==set(GRID),filename)
    return d

def compare(folder,refs):
    sums = {name:sha for sha,name in (s.split() for s in (folder/'SHA256SUMS.txt').read_text().splitlines() if s.strip())}
    key = load(folder,'ANSWER_KEY_6_6_CHECK_RN.csv',sums,True)
    require(key==refs['check'],'RN key')
    for model,ref in refs.items():
        sets = []
        for src in ['primary','muse','gemini']:
            d = load(folder,src+'_cells_'+model+'.csv',sums)
            covered = {k for k,t in d.items() if t is not None}
            errors = [k for k in covered if d[k]!=ref[k]]
            print(model,src,len(covered),'discrepancies:',len(errors),errors[:5])
            require(not errors,errors[:5])
            sets.append(covered)
        union = set.union(*sets)
        print('pair overlaps (PM, PG, MG):',[len(a&b) for a,b in combinations(sets,2)])
        print('all three:',len(set.intersection(*sets)),'union:',len(union),Counter(ref[k] for k in union))
        missing = set(GRID)-union
        print('outside union:',len(missing),Counter(ref[k] for k in missing))
    print('All seven CSV hashes match the supplied list. All comparisons passed.')

if __name__=='__main__':
    refs = {'main':main_grid(),'check':rn_grid()}
    for name,ref in refs.items():
        print(name,Counter(ref.values()))
    if len(sys.argv)>1:
        compare(Path(sys.argv[1]),refs)
