#!/usr/bin/env python3
"""Run with: python -u run_tasks.py --zip ARCHIVE --out NEW_DIRECTORY
Only the attached ZIP, its documented API, Python standard library and local Git.
"""
import argparse, hashlib, importlib.util, json, os, shutil, subprocess, sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

P, BUDGET, DEPTH = 128, 8191, 40

def sha(b): return hashlib.sha256(b).hexdigest()
def cmd(args, cwd=None, env=None):
    print('+', ' '.join(map(str,args)), flush=True)
    r = subprocess.run(list(map(str,args)), cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(r.stdout.decode(), end='', flush=True)
    print('exit_status =',r.returncode, flush=True)
    r.check_returncode()
    return r.stdout

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--zip',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    archive=args.zip.resolve(strict=True); out=args.out.resolve(); out.mkdir(parents=True,exist_ok=False)
    backend='arb' if importlib.util.find_spec('flint') is not None else 'stdlib'
    print('Python:',sys.version,'\nArchive:',archive,'\nArchive SHA-256:',sha(archive.read_bytes()),'\nBackend:',backend,'\nPrecision bits:',P)
    sys.path.insert(0,str(archive))
    from geoenclosure import box, check, cover, enclose as en, krawczyk as k, ledger, read
    import geoenclosure
    print('Package import:',geoenclosure.__file__)
    env=os.environ.copy(); env['PYTHONPATH']=str(archive); env['PYTHONDONTWRITEBYTECODE']='1'
    reg=out/'registration'; reg.mkdir()
    cmd(['git','init','-q',reg]); cmd(['git','config','user.name','Local GeoEnclosure exercise'],reg)
    cmd(['git','config','user.email','local-exercise@example.invalid'],reg); cmd(['git','config','commit.gpgsign','false'],reg)
    shutil.copyfile(Path(__file__).resolve(),reg/'run_tasks.py')
    x,y=['axis',0],['axis',1]
    def q(n): return ['q',str(n)]
    def op(name,*xs): return [name,*xs]
    def circle(c): return op('sub',op('add',op('sq',x),op('sq',y)),q(c))
    prod=op('sub',op('mul',x,y),q(1)); diag=op('clip',x,y); ex=op('exp',x)
    f3=op('sub',ex,op('mul',q(3),x)); j3=op('sub',ex,q(3))
    claim='Count distinct real zeros over the entire original closed domain; sum positive leaf counts only as a complete count if no leaves are excluded or undecided.'
    boundaries='Include every outer endpoint. Enclose both sides of each shared face; claim a positive count only when all roots in a leaf are strictly interior. NO_SOLUTION excludes even face roots. Otherwise split or mark undecided; a complete cover cannot double-count roots.'
    limits=f'No inner subsearch; at most one Krawczyk test per visited tile (tasks 1 and 3) or one diagonal intersection and endpoint straddle test (task 2); outer depth at most {DEPTH} bisections from depth 0; inconclusive terminal tiles marked DEPTH.'
    regular='No domain singularities; failed or singular Krawczyk test is inconclusive, not exclusion.'
    definitions=[
      (1,['x','y'],[(-3,3),(-3,3)],'F=(x^2+y^2-4,xy-1); probes F1,F2 and row-major Jacobian 2x,2y,y,x.',[circle(4),prod,op('mul',q(2),x),op('mul',q(2),y),y,x],regular),
      (2,['x','y'],[(-2,2),(-2,2)],'F=(x^2+y^2-2,xy-1); F1-2F2=(x-y)^2, so real zeros equivalent to x=y=t,t^2=1; probes F1,F2,x-y,I=clip(x,y),I^2-1.',[circle(2),prod,op('sub',x,y),diag,op('sub',op('sq',diag),q(1))],'Original Jacobian singular at roots; exact real diagonal reduction. On a signed diagonal interval, t^2 is strictly monotone. Opposite strict endpoint signs certify one interior zero; empty intersection or strict diagonal residual certifies no root.'),
      (3,['x'],[(0,3)],'F=exp(x)-3x; probes F and derivative exp(x)-3.',[f3,j3],regular)]
    def F_system(c,z):
        a,b=z; return (en.sq(a)+en.sq(b)-en.point(c),a*b-en.point(1))
    def J_system(z):
        a,b=z; return ((en.point(2)*a,en.point(2)*b),(b,a))
    def F_scalar(z): return (en.exp(z[0])-en.point(3)*z[0],)
    def J_scalar(z): return ((en.exp(z[0])-en.point(3),),)
    def pair(v): return [str(a) for a in v.bounds()]
    def strict(v): return read.sign(v) in (read.Sign.POS,read.Sign.NEG)
    for task,axes,bounds,formula,probes,singularities in definitions:
        print('\n================ TASK',task,'================',flush=True)
        result=cmd([sys.executable,'-B','-m','geoenclosure.selftest','--backend',backend],out,env)
        if not result.decode().rstrip().endswith('FAILURES 0'): raise RuntimeError('Missing final FAILURES 0')
        h=ledger.Header(problem=ledger.Problem(f'Task {task}',axes,formula,probes),domain=box.Box(bounds,backend=backend),claim=claim,excluded='なし',conventions=ledger.Conventions(boundaries,singularities),budget=BUDGET,limits=limits,precision_bits=P)
        raw=ledger.header_bytes(h); name=f'task{task}.header.jsonl'; (reg/name).write_bytes(raw)
        cmd(['git','add','--',name,'run_tasks.py'],reg)
        cmd(['git','commit','-q','-m',f'Register task {task} header and classifier before computing'],reg)
        commit=cmd(['git','log','-1','--format=%H %cI','--',name],reg).decode().split()[0]
        registered=subprocess.check_output(['git','show',f'{commit}:{name}'],cwd=reg)
        if registered!=raw: raise RuntimeError('Registered header differs')
        print('Registered header SHA-256:',sha(raw),'\nRegistered code SHA-256:',sha((reg/'run_tasks.py').read_bytes()))
        print('Registered header:',raw.decode().rstrip())
        counts=Counter(); terminal=[]; domain_widths=[Fraction(b-a) for a,b in bounds]
        def classify(tile):
            z=en.from_box(tile); widths=[b-a for a,b in tile.bounds]
            ratios=[w0/Fraction(str(w)) for w0,w in zip(domain_widths,widths)]
            assert all(r.denominator==1 and r.numerator & (r.numerator-1)==0 for r in ratios)
            depth=sum(r.numerator.bit_length()-1 for r in ratios)
            F=(lambda v:F_system(4 if task==1 else 2,v)) if task in (1,2) else F_scalar
            J=J_system if task==1 else J_scalar
            residual=F(z); evidence={'box':[[str(a),str(b)] for a,b in tile.bounds],'depth':depth,'residuals':[pair(v) for v in residual]}
            def emit(decision,method,label=None,reason=None,axis=None):
                entry={**evidence,'decision':decision,'method':method}
                if label is not None: entry['label']=label
                if reason is not None: entry['reason']=reason
                if axis is not None: entry['axis']=axis
                trace.write(json.dumps(entry,ensure_ascii=False,sort_keys=True)+'\n'); counts[method]+=1
                if decision!='SPLIT': terminal.append(entry)
                if decision=='NO_SOLUTION': return cover.NO_SOLUTION
                if decision=='DECIDED': return cover.DECIDED(label)
                if decision=='UNDECIDED': return cover.UNDECIDED(reason)
                return cover.SPLIT(axis)
            if any(strict(v) for v in residual): return emit('NO_SOLUTION','strict_residual')
            if task==2:
                # F1-2F2=(x-y)^2 implies equality on the real diagonal.
                # Exact intersection, independent of interval endpoint rounding.
                lo=max(a for a,b in tile.bounds); hi=min(b for a,b in tile.bounds)
                I=en.clip(z[0],z[1]); evidence['diagonal']=None if I is None else pair(I)
                if lo>hi: return emit('NO_SOLUTION','empty_diagonal')
                assert I is not None
                g=en.sq(I)-en.point(1); evidence['diagonal_residual']=pair(g)
                if strict(g): return emit('NO_SOLUTION','strict_diagonal_residual')
                if lo<hi and (lo>=0 or hi<=0):
                    a=en.sq(en.point(lo))-en.point(1); b=en.sq(en.point(hi))-en.point(1)
                    evidence['diagonal_endpoint_residuals']=[pair(a),pair(b)]
                    if (read.sign(a),read.sign(b)) in ((read.Sign.POS,read.Sign.NEG),(read.Sign.NEG,read.Sign.POS)):
                        return emit('DECIDED','strict_monotone_diagonal_straddle','roots=1')
            else:
                kr=k.test(tile,F,J); evidence['krawczyk_status']=kr.status.name
                evidence['krawczyk_image']=None if kr.image is None else [pair(v) for v in kr.image]
                evidence['q_upper']=None if kr.q_upper is None else str(kr.q_upper)
                if kr.status==k.KStatus.NO_ROOT: return emit('NO_SOLUTION','krawczyk_separation')
                if kr.status==k.KStatus.UNIQUE_ROOT: return emit('DECIDED','krawczyk_strict_inclusion','roots=1')
            if depth>=DEPTH: return emit('UNDECIDED','depth_limit',reason='DEPTH')
            return emit('SPLIT','longest_side_bisection',axis=max(range(tile.dim),key=lambda i:widths[i]))
        taskdir=out/f'task{task}'
        print('Starting cover after registration',flush=True)
        with (out/f'task{task}.decision_trace.jsonl').open('x',encoding='utf-8',newline='\n') as trace:
            s=cover.run(h,classify,out=taskdir)
        print('Cover complete. Calls:',s.calls,'/',s.budget,'\nClassifier trace methods:',dict(sorted(counts.items())))
        ledgerbytes=(taskdir/'ledger.jsonl').read_bytes(); lines=ledgerbytes.splitlines(keepends=True)
        assert lines[0]==registered
        leaves=[json.loads(line) for line in lines[1:]]; visited=[l for l in leaves if l['calls']==1]
        assert len(visited)==len(terminal)
        for leaf,event in zip(visited,terminal):
            assert leaf['box']==event['box'] and leaf['decision']==event['decision'] and leaf['label']==event.get('label')
        print('Actual ledger header equals registered bytes; visited terminal trace matches ledger.')
        structure=check.verify(taskdir); print('Structure/accounting PASS:',structure.tiling)
        report=check.verify(taskdir,leaves=list(range(len(leaves))),backend=backend)
        rc=Counter(); rr=[]
        for i,obs in report.replay.items():
            rc.update([obs] if isinstance(obs,str) else obs); rr.append({'leaf_index':i,'replay':obs})
        print('All-leaf replay:',len(report.replay),'/',len(leaves),dict(sorted(rc.items())))
        (out/f'task{task}.replay.json').write_text(json.dumps(rr,indent=2)+'\n',encoding='utf-8')
        for group in ('claimed','excluded','undecided','total'):
            g=getattr(report.summary,group); print(group,'leaves=',g.leaves,'leaf_fraction=',g.leaf_fraction,'volume=',g.volume,'volume_fraction=',g.volume_fraction)
        roots=[(i,l) for i,l in enumerate(leaves) if l['decision']=='DECIDED']; n=sum(int(l['label'].split('=')[1]) for i,l in roots)
        print('Sum of positive leaf root counts:',n,'; complete:',s.excluded.leaves==s.undecided.leaves==0)
        for i,l in roots: print(json.dumps({'root_leaf_index':i,'box':l['box'],'label':l['label']}))
        for i,l in enumerate(leaves):
            if l['decision'] in ('UNDECIDED','EXCLUDED'): print(json.dumps({'unresolved_or_excluded_leaf_index':i,'box':l['box'],'reason':l['reason_code']}))
        print('Ledger SHA-256:',s.ledger_sha256,'\nCanonical CLAIMS.md follows:\n'+(taskdir/'CLAIMS.md').read_text(encoding='utf-8'),end='')
        print('DIAGNOSTIC_ONLY; checker verifies recorded probes and accounting, not classifier correctness.')
    print('\nALL THREE TASKS COMPLETED')
if __name__=='__main__': main()
