import json,csv,numpy as np,time
exec(open('floatcheck2.py').read().split('res={}')[0])
res={}
for c,reg,M in [(1,'physical',(0.3,0.0075)),(2,'global',(1.5,1.5))]:
    P={(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(f'{reg}_geo.csv'))}
    cells={}
    for f in (f'muse_solver_case{c}.jsonl',f'muse_reader_case{c}.jsonl'):
        for r in map(json.loads,open(f)):
            key=(r['i'],r['j'])
            if r['status']=='decided' and P[key]['state']!='C': cells[key]=r['k']
    pts=[];meta=[]
    for (i,j),k in cells.items():
        x0=M[0]*(2*i-64)/64; x1=M[0]*(2*i+2-64)/64; y0=M[1]*(2*j-64)/64; y1=M[1]*(2*j+2-64)/64
        for s,t in [(.5,.5),(.1,.1),(.9,.1),(.1,.9),(.9,.9)]:
            pts.append((x0+(x1-x0)*s,y0+(y1-y0)*t)); meta.append((i,j,k))
    pts=np.array(pts); cc=[]
    for s in range(0,len(pts),100): cc+=counts(pts[s:s+100],reg=='physical')
    bad=[(meta[n],tuple(pts[n]),cc[n]) for n in range(len(pts)) if cc[n]!=meta[n][2]]
    res[reg]={'muse_only_cells':len(cells),'samples':len(pts),'mismatch':len(bad),'examples':[str(b) for b in bad[:10]]}
    print(reg,res[reg],flush=True)
json.dump(res,open('floatcheck_muse.json','w'),indent=1)
