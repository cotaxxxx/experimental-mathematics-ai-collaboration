import json,csv,numpy as np
exec(open('floatcheck2.py').read().split('res={}')[0])
res={}
for reg,M in [('physical',(0.3,0.0075)),('global',(1.5,1.5))]:
    v1={(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(f'v1_{reg}_geo.csv'))}
    cells={}
    for s in ('naive','domain','geo'):
        for r in csv.DictReader(open(f'{reg}_{s}.csv')):
            key=(int(r['i']),int(r['j']))
            if r['state']=='C' and v1[key]['state']!='C': cells[key]=int(r['k'])
    pts=[];meta=[]
    for (i,j),k in cells.items():
        x0=M[0]*(2*i-64)/64; x1=M[0]*(2*i+2-64)/64; y0=M[1]*(2*j-64)/64; y1=M[1]*(2*j+2-64)/64
        for s,t in [(.5,.5),(.1,.1),(.9,.1),(.1,.9),(.9,.9)]:
            pts.append((x0+(x1-x0)*s,y0+(y1-y0)*t)); meta.append((i,j,k))
    pts=np.array(pts); cc=[]
    for s in range(0,len(pts),100): cc+=counts(pts[s:s+100],reg=='physical')
    bad=[(meta[n],tuple(pts[n]),cc[n]) for n in range(len(pts)) if cc[n]!=meta[n][2]]
    k4=[(i,j) for (i,j),k in cells.items() if k==4]
    res[reg]={'v2_new_cells':len(cells),'samples':len(pts),'mismatch':len(bad),'examples':[str(b) for b in bad[:10]],'k4_cells':k4}
    print(reg,{k:v for k,v in res[reg].items() if k!='k4_cells'},flush=True)
json.dump(res,open('floatcheck_v2.json','w'),indent=1)
