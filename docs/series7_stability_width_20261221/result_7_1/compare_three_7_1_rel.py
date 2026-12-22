import csv, sys, json
from fractions import Fraction as F
from collections import Counter
import os
D=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))
U=D+'/'
P={'cm':U+'primary_cells_main.csv','wm':U+'primary_widths_main.csv','cc':U+'primary_cells_check.csv','wc':U+'primary_widths_check.csv'}
C={'cm':U+'checker_cells_main.csv','wm':U+'checker_widths_main.csv','cc':U+'checker_cells_check.csv','wc':U+'checker_widths_check.csv'}
KC=U+'key_unsealed/ANSWER_KEY_7_1_CHECK_GAMMA0.csv'; KW=U+'key_unsealed/ANSWER_KEY_7_1_WIDTHS_GAMMA0.json'
def cells(p):
    r=list(csv.reader(open(p,encoding='utf-8'))); assert r[0]==['i','j','status','h','a','b','e','reason'] and len(r)==4097
    d={}
    for x in r[1:]:
        assert x[2] in ('MEASURED','UNDECIDED')
        d[int(x[0]),int(x[1])]=(f'h={x[3]},a={x[4]},b={x[5]},e={x[6]}' if x[2]=='MEASURED' else None, x[7])
    assert len(d)==4096; return d
def widths(p):
    r=list(csv.reader(open(p,encoding='utf-8'))); assert r[0]==['i','j','name','lo','hi']
    d={}
    for i,j,n,lo,hi in r[1:]:
        lo,hi=F(lo),F(hi); assert lo<=hi; d[int(i),int(j),n]=(lo,hi)
    return d
key={}
for line in open(KC,encoding='utf-8').read().splitlines()[1:]:
    i,j,l=line.split(',',2); key[int(i),int(j)]=None if l=='UNDECIDED' else l.replace('∞','inf')
kw=json.load(open(KW,encoding='utf-8'))['columns']
def vs_key(name,c,w):
    s=Counter(); bad=[]
    for k,(l,_) in c.items():
        if l is None: s['undecided_'+('keyU' if key[k] is None else 'keyD')]+=1
        elif key[k] is None: s['measured_keyU']+=1; bad.append(k)
        elif l==key[k]: s['agree']+=1
        else: s['disagree']+=1; bad.append((k,l,key[k]))
    out=0; n=0
    for (i,j,nm),(lo,hi) in w.items():
        for e in ('w_lo','w_hi'):
            v=F(kw[str(i)][e][nm]); n+=1; out+= not(lo<=v<=hi)
    miss=sorted({k[0] for k,(l,_) in c.items() if l is None and key[k] is not None})
    print(name,'vs key:',dict(s),'bad',bad[:5],'| widths',len(w),'rows, endpoint checks',n,'outside',out,'| missed columns',miss)
def pair(name,a,b,wa,wb):
    s=Counter(); dis=[]
    for k in a:
        la,lb=a[k][0],b[k][0]
        if la and lb: 
            if la==lb: s['both_agree']+=1
            else: s['both_DISAGREE']+=1; dis.append((k,la,lb))
        elif la: s['primary_only']+=1
        elif lb: s['checker_only']+=1
        else: s['neither']+=1
    common=set(wa)&set(wb); disj=[k for k in common if wa[k][1]<wb[k][0] or wb[k][1]<wa[k][0]]
    # widths present for every measured finite-band cell?
    print(name,'primary vs checker:',dict(s),'disagree',dis[:5])
    print('   widths common',len(common),'disjoint',len(disj),disj[:5],'| primary-only',len(set(wa)-set(wb)),'checker-only',len(set(wb)-set(wa)))
    tight=Counter('P' if (wa[k][1]-wa[k][0])<(wb[k][1]-wb[k][0]) else 'C' for k in common)
    print('   narrower in common rows:',dict(tight))
    return dis
p={k:cells(v) if k[0]=='c' else widths(v) for k,v in P.items()}
c={k:cells(v) if k[0]=='c' else widths(v) for k,v in C.items()}
vs_key('primary check',p['cc'],p['wc']); vs_key('checker check',c['cc'],c['wc'])
pair('check',p['cc'],c['cc'],p['wc'],c['wc'])
dis=pair('main',p['cm'],c['cm'],p['wm'],c['wm'])
lab=Counter(); 
for k in p['cm']:
    l=p['cm'][k][0] or c['cm'][k][0]
    lab[l]+=1
print('main union labels:',dict(lab))
# consistency: widths rows exist iff label has finite band
for nm,cc,ww in (('P main',p['cm'],p['wm']),('C main',c['cm'],c['wm']),('P check',p['cc'],p['wc']),('C check',c['cc'],c['wc'])):
    fin={k for k,(l,_) in cc.items() if l and ('S-P' in l or 'S-O' in l)}
    have={(i,j) for i,j,_ in ww}
    print(nm,'finite-band cells',len(fin),'with widths',len(have),'mismatch',len(fin^have))
