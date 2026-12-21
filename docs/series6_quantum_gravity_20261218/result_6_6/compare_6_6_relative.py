import csv, json, sys
# Relative-path version of compare_6_6.py for the public package. Usage: python3 -I compare_6_6_relative.py <results_dir>
import os
D=sys.argv[1]
from collections import Counter
def load(p):
    rows={}
    with open(p,newline='',encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            i,j=int(r['i']),int(r['j'])
            assert (i,j) not in rows
            if r['status']=='COUNTED':
                rows[(i,j)]=(r['h'],r['L'],r['t'],r['s_Omega'],r['s_lambda'],r['s_Q'])
            else:
                assert r['status']=='UNDECIDED', r
                rows[(i,j)]=None
    assert len(rows)==4096
    return rows
def loadkey(p):
    rows={}
    lines=open(p,encoding='utf-8').read().splitlines()
    assert lines[0]=='i,j,label'
    for ln in lines[1:]:
        i,j,lab=ln.split(',',2)
        if lab=='UNDECIDED': rows[(int(i),int(j))]=None
        else:
            d=dict(kv.split('=') for kv in lab.split(','))
            rows[(int(i),int(j))]=(d['h'],d['L'],d['t'],d['sO'],d['sL'],d['sQ'])
    assert len(rows)==4096
    return rows
P={'main':load(os.path.join(D,'primary_cells_main.csv')),'check':load(os.path.join(D,'primary_cells_check.csv'))}
M={'main':load(os.path.join(D,'muse_cells_main.csv')),'check':load(os.path.join(D,'muse_cells_check.csv'))}
K=loadkey(os.path.join(D,'ANSWER_KEY_6_6_CHECK_RN.csv'))
out={}
for m in ('main','check'):
    out[m]={'primary_counted':sum(v is not None for v in P[m].values()),
            'muse_counted':sum(v is not None for v in M[m].values()),
            'primary_tuples':Counter(','.join(v) for v in P[m].values() if v),
            'muse_tuples':Counter(','.join(v) for v in M[m].values() if v)}
    both=[c for c in P[m] if P[m][c] and M[m][c]]
    dis=[c for c in both if P[m][c]!=M[m][c]]
    out[m]['both_counted']=len(both); out[m]['primary_vs_muse_disagree']=len(dis); out[m]['dis_examples']=[(c,P[m][c],M[m][c]) for c in dis[:10]]
    out[m]['neither']=sum(1 for c in P[m] if not P[m][c] and not M[m][c])
    out[m]['union_counted']=sum(1 for c in P[m] if P[m][c] or M[m][c])
    bad=[c for c in P[m] for B in (P,M) if B[m][c] and B[m][c][1]=='1' and B[m][c][5]!='+']
    out[m]['sQ_not_plus_where_ring']=len(bad)
for name,B in (('primary',P),('muse',M)):
    kd=[c for c in K if K[c]]
    agree=sum(1 for c in kd if B['check'][c]==K[c])
    wrong=[(c,B['check'][c],K[c]) for c in kd if B['check'][c] and B['check'][c]!=K[c]]
    counted_on_key_undecided=[(c,B['check'][c]) for c in K if K[c] is None and B['check'][c]]
    out['check_vs_key_'+name]={'key_decided':len(kd),'agree':agree,'wrong':len(wrong),'wrong_examples':wrong[:10],
        'counted_where_key_undecided':len(counted_on_key_undecided),'ex':counted_on_key_undecided[:10],
        'undecided_where_key_decided':sum(1 for c in kd if B['check'][c] is None)}
print(json.dumps(out,indent=1,default=str,ensure_ascii=False))
