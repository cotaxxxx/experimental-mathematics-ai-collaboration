import json,random,subprocess,copy,sys
from fractions import Fraction as Q
R='/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/result_7_3/primary'
rec=[]
for n,l in enumerate(open('/mnt/user-data/uploads/ledger_1.jsonl')):
    r=json.loads(l)
    if r['kind'] in('main','edge') and r.get('attempts'): rec.append(r)
random.seed(73); tests=[]
def T(name,f,kind='main'):
    r=copy.deepcopy(random.choice([x for x in rec if x['kind']==kind])); f(r['attempts'][-1],r); tests.append((name,r))
S=lambda v,k:str(Q(v)*k)
T('none',lambda a,r:None); T('none edge',lambda a,r:None,'edge')
T('H entry +0.1%',lambda a,r:a['H_box'][4].__setitem__(4,[S(v,Q(1001,1000)) for v in a['H_box'][4][4]]))
T('gradient x1e6',lambda a,r:a['gradient_center'].__setitem__(2,[S(v,10**6) for v in a['gradient_center'][2]]))
T('y_box shrunk',lambda a,r:a['y_box'].__setitem__(3,[S(v,Q(1,10**7)) for v in a['y_box'][3]]))
T('J entry',lambda a,r:a['jacobian_y'][1].__setitem__(5,['1/2','1/2']))
T('C zero',lambda a,r:a['C'][0].__setitem__(0,'0'))
T('box shrunk',lambda a,r:a['box'].__setitem__(1,[a['center'][1],a['center'][1]]))
T('V sign',lambda a,r:a.__setitem__('v',[S(a['v'][1],-1),S(a['v'][0],-1)]))
T('b negative',lambda a,r:a['b_coef'].__setitem__(0,'-1/8'))
T('label',lambda a,r:r.__setitem__('status','P' if r['status']=='N' else 'N'))
T('edge V off 0',lambda a,r:a.__setitem__('v',['1/8','1/4']),'edge')
for n,r in tests:
    open('t.jsonl','w').write(json.dumps(r)+'\n'); o=json.loads(subprocess.run(['python3','-I','read_ledger_7_3.py','t.jsonl',R,'0','1'],capture_output=True,text=True).stdout); print(n,'->',o['nbad'],o['bad'])
