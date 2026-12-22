import csv, json, sys
from fractions import Fraction as F
from collections import Counter
cells, widths, keyc, keyw = sys.argv[1:5]
key={}
for line in open(keyc,encoding='utf-8').read().splitlines()[1:]:
    i,j,lab=line.split(',',2); key[int(i),int(j)]=lab.replace('∞','inf')
kw=json.load(open(keyw,encoding='utf-8'))['columns']
rows=list(csv.reader(open(cells,encoding='utf-8')))
assert rows[0]==['i','j','status','h','a','b','e','reason'] and len(rows)==4097
stat=Counter(); err=[]
for r in rows[1:]:
    i,j=int(r[0]),int(r[1]); k=key[i,j]
    if r[2]=='MEASURED':
        lab=f'h={r[3]},a={r[4]},b={r[5]},e={r[6]}'
        if k=='UNDECIDED': stat['measured_where_key_undecided']+=1; err.append((i,j,lab,k))
        elif lab==k: stat['agree']+=1
        else: stat['disagree']+=1; err.append((i,j,lab,k))
    else:
        stat['undecided_'+('keyU' if k=='UNDECIDED' else 'keyD')]+=1
print(dict(stat)); print('errors',err[:10])
# undecided pattern by column
und=Counter(int(r[0]) for r in rows[1:] if r[2]!='MEASURED')
print('undecided columns:',sorted(und.items()))
reasons=Counter((int(r[0]),r[7]) for r in rows[1:] if r[2]!='MEASURED')
print('reasons:',sorted(reasons.items()))
# widths
wr=list(csv.reader(open(widths,encoding='utf-8')))[1:]
bad=0; n=0; tight=[]
for i,j,name,lo,hi in wr:
    c=kw.get(str(int(i)),{})
    lo,hi=F(lo),F(hi)
    for end in ('w_lo','w_hi'):
        v=c.get(end,{}).get(name)
        if v is None: print('no key width',i,j,name,end); continue
        n+=1; v=F(v)
        if not (lo<=v<=hi): bad+=1; print('OUTSIDE',i,j,name,end,float(lo),float(v),float(hi))
    if j=='0': tight.append((int(i),name,float(lo),float(hi),float(F(c['w_lo'][name])),float(F(c['w_hi'][name]))))
print('width endpoint checks',n,'outside',bad)
for t in tight: print(t)
