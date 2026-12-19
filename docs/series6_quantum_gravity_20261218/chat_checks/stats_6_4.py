import csv, json, sys
from collections import Counter, defaultdict
def load(p):
    d={}
    for r in csv.DictReader(open(p)):
        k=(int(r['i']),int(r['j']))
        d[k]=(tuple(int(r[c]) for c in ('k','e90','e60','e45')) if r['status']=='COUNTED' else None, r.get('reason',''))
    return d
# Usage: python3 -I stats_6_4.py RESULT_DIR OUT_JSON   (RESULT_DIR holds primary_/checker_ cells CSVs and answer_key/)
R, OUTJ = sys.argv[1], sys.argv[2]
P,M=load(R+'/primary_cells_main.csv'),load(R+'/checker_cells_main.csv')
PC,MC,K=load(R+'/primary_cells_check.csv'),load(R+'/checker_cells_check.csv'),load(R+'/answer_key/ANSWER_KEY_6_4_CHECK_GAMMA0.csv')
out={}
def col(T,i):
    vals={T[(i,j)][0] for j in range(64)}; return vals
# check model: per-column status
for name,T in (('primary',PC),('check',MC),('key',K)):
    cols={}
    for i in range(64):
        v=col(T,i)
        if len(v)!=1: cols[i]='MIXED_ROWS'
        else:
            t=v.pop(); cols[i]='/'.join(map(str,t)) if t else 'UND'
    out['checkmodel_columns_'+name]=cols
    out['checkmodel_undecided_cols_'+name]=[i for i,c in cols.items() if c in('UND','MIXED_ROWS')]
# main: both counted tuple counts and per-tuple
both=Counter(); union={}
for k in P:
    p,m=P[k][0],M[k][0]
    if p and m: both['/'.join(map(str,p))]+=1
    t=p or m
    if t: union[k]=t
out['main_both_counted_tuples']=dict(sorted(both.items()))
out['main_union_counted']=len(union)
out['main_union_tuples']=dict(sorted(Counter('/'.join(map(str,t)) for t in union.values()).items()))
# main: per j row, largest w-index where e60=1 and smallest where e60=0 etc (union counted)
rows={}
for j in range(64):
    r={}
    for name,idx in (('e60',2),('e90',1),('k',0)):
        ones=[i for i in range(64) if (i,j) in union and union[(i,j)][idx]==1]
        zeros=[i for i in range(64) if (i,j) in union and union[(i,j)][idx]==0]
        r[name]=[max(ones) if ones else None, min(zeros) if zeros else None]
    rows[j]=r
out['main_rows_union_last1_first0']=rows
# Kerr column i=0 in main
out['main_col0_primary']=Counter(str(P[(0,j)][0]) for j in range(64))
out['main_col0_check']=Counter(str(M[(0,j)][0]) for j in range(64))
# main row j=0 vs check model (gamma in [0,1/8] vs gamma=0)
json.dump(out,open(OUTJ,'w'),indent=1,default=str)
print(json.dumps({k:v for k,v in out.items() if k!='main_rows_union_last1_first0' and not k.startswith('checkmodel_columns')},indent=1,default=str))
for j in (0,8,16,24,32,40,48,56,63): print(j,rows[j])
