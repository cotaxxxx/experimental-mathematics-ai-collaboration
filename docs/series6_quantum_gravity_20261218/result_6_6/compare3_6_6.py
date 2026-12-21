import csv,json,sys
from fractions import Fraction as F
from collections import Counter
D=sys.argv[1]; R=sys.argv[2]
def load(fn):
    rows=list(csv.reader(open(fn))); h=rows[0]; d={}
    for r in rows[1:]:
        m=dict(zip(h,r)); k=(int(m['i']),int(m['j']))
        d[k]=(tuple(m[c] for c in ('h','L','t','s_Omega','s_lambda','s_Q')) if m['status']=='COUNTED' else None, m.get('reason',''))
    assert len(d)==4096; return d
def from_ledger(fn):
    leaves={}
    with open(fn) as f:
        f.readline()
        for ln in f:
            r=json.loads(ln); b=r['box']
            w0,w1=F(b[0][0]),F(b[0][1]); g0,g1=F(b[1][0]),F(b[1][1])
            i=int(w0*40); j=int(g0*8)
            assert (w1*40)<=i+1 and (g1*8)<=j+1, 'leaf spans cells'
            leaves.setdefault((i,j),[]).append((r['decision'],r.get('label'),(w1-w0)*(g1-g0)))
    out={}
    for k,ls in leaves.items():
        assert sum(x[2] for x in ls)==F(1,40)*F(1,8), ('area',k)
        if all(x[0]=='DECIDED' for x in ls) and len({x[1] for x in ls})==1:
            lab=dict(p.split('=') for p in ls[0][1].split(','))
            out[k]=tuple(lab[c] for c in ('h','L','t','sO','sL','sQ'))
        else: out[k]=None
    assert len(out)==4096; return out
res={}
for m in ('main','check'):
    G=load(f'{D}/cells_{m}.csv'); L=from_ledger(f'{D}/ledger_{m}.jsonl')
    csv_vs_ledger=sum(G[k][0]!=L[k] for k in G)
    A=load(R+f'primary_cells_{m}.csv'); B=load(R+f'muse_cells_{m}.csv')
    cnt=Counter(v for v,_ in G.values() if v); und=Counter(r for v,r in G.values() if not v)
    dis=[];both=0;gem_only=0;gA=gB=0
    for k,(v,_) in G.items():
        if not v: continue
        a,b=A[k][0],B[k][0]
        if a: gA+=1
        if b: gB+=1
        for o in (a,b):
            if o and o!=v: dis.append((k,v,a,b))
        if not a and not b: gem_only+=1
    union_all=sum(1 for k in G if G[k][0] or A[k][0] or B[k][0])
    none3=sum(1 for k in G if not(G[k][0] or A[k][0] or B[k][0]))
    res[m]=dict(gem_counted=sum(1 for v,_ in G.values() if v),tuples={','.join(t):n for t,n in sorted(cnt.items())},
        undecided=dict(und),csv_vs_ledger_mismatch=csv_vs_ledger,
        both_with_codex=gA,both_with_muse=gB,disagreements=len(dis),dis_examples=dis[:5],
        gemini_only=gem_only,union3=union_all,none_of_three=none3,
        union3_tuples={','.join(t):n for t,n in Counter((G[k][0] or A[k][0] or B[k][0]) for k in G if (G[k][0] or A[k][0] or B[k][0])).items()})
    if m=='main':
        res[m]['sL_not_minus_where_ring']=sum(1 for v,_ in G.values() if v and v[1]=='1' and v[4]!='-')
key={}
for ln in open(R+'ANSWER_KEY_6_6_CHECK_RN.csv').read().splitlines()[1:]:
    p=ln.split(',',2); key[(int(p[0]),int(p[1]))]=p[2].strip('"')
G=load(f'{D}/cells_check.csv'); ag=wr=cu=0
for k,(v,_) in G.items():
    if not v: continue
    if key[k]=='UNDECIDED': cu+=1; continue
    if key[k]=='h={},L={},t={},sO={},sL={},sQ={}'.format(*v): ag+=1
    else: wr+=1
res['check_vs_key']=dict(key_decided=sum(1 for v in key.values() if v!='UNDECIDED'),agree=ag,wrong=wr,counted_where_key_undecided=cu)
# columns of gemini main undecided
print(json.dumps(res,ensure_ascii=False,indent=1))
