# audit: compare ledger centers with own float model (own formula of section 2, direct lattice sum). Coordinates as in the primary bundle.
import sys,json,math,time
from fractions import Fraction as Q
exec(open('/home/claude/p73/lastcell73.py').read().split("n1s=[2/3")[0])
P.J=P.lattice(2600.); T=time.time(); mv=mg=mh=0; n=0; rows=[]; every=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1]!='0' else 12
fl=lambda p:(float(Q(p[0]))+float(Q(p[1])))/2
for ln,l in enumerate(open('/mnt/user-data/uploads/ledger_1.jsonl')):
    r=json.loads(l)
    if r['kind']!='main' or r['status'] not in 'PN' or ln%every: continue
    a=r['attempts'][-1]; i,j=r['i'],r['j']; n1=2/3+4*(i-11)/3; g=78800+8*j+(6 if i%2 else 2); P.tree=lambda z,ge:t0(z,ge,n1,2/3)
    x=np.array([float(Q(v)) for v in a['center']]); f,H=fh(x,g); V=P.E(to_log(x),g)[0]*U; S=np.array([[float(Q(v)) for v in w] for w in a['S']]); HL=np.array([[fl(p) for p in w] for w in a['H_box']])
    gL=np.array([fl(p) for p in a['gradient_center']]); gg=S.T@f; M=S.T@H@S
    rows.append((abs(V-fl(a['v'])),np.abs(gg-gL).max(),np.abs(M-np.eye(10)).max(),np.abs(S.T@(H-HL)@S).max())); n+=1
rows=np.array(rows); print('cells',n,'max |V diff|',rows[:,0].max(),'max |S^T grad diff|',rows[:,1].max(),'max |S^T H S - I| own H',rows[:,2].max(),'vs ledger H',rows[:,3].max(),'%.0fs'%(time.time()-T))
