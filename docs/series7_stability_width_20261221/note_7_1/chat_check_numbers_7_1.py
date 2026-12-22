"""Check that the numbers in the 7-1 JA draft match the comparison outputs and result files."""
import csv, json, sys, re
from collections import Counter
from fractions import Fraction as F
R='result_7_1/'; note=open('note_7_1/CHAT_DRAFT_EXPERIMENT_7_1_NOTE_JA_20261222.md',encoding='utf-8').read()
def cells(p): return {(int(r['i']),int(r['j'])):r for r in csv.DictReader(open(R+p,encoding='utf-8'))}
pm,pc,cm,cc=[cells(x) for x in ('primary_cells_main.csv','primary_cells_check.csv','checker_cells_main.csv','checker_cells_check.csv')]
lab=lambda r: r['e'] if r['status']=='MEASURED' else None
def fmt(n): return f'{n:,}'
facts={}
facts['primary check measured']=sum(1 for r in pc.values() if lab(r))
facts['checker check measured']=sum(1 for r in cc.values() if lab(r))
facts['primary main measured']=sum(1 for r in pm.values() if lab(r))
facts['checker main measured']=sum(1 for r in cm.values() if lab(r))
both=sum(1 for k in pm if lab(pm[k]) and lab(cm[k])); facts['both main']=both
facts['checker only main']=sum(1 for k in pm if lab(cm[k]) and not lab(pm[k]))
facts['neither main']=sum(1 for k in pm if not lab(cm[k]) and not lab(pm[k]))
u=Counter(lab(pm[k]) or lab(cm[k]) for k in pm)
for e in ('S-inf','I-inf','S-O|I-inf','S-P|I-inf'): facts['union '+e]=u[e]
for nm,d in (('P main',pm),('P check',pc),('C main',cm),('C check',cc)):
    for k,v in Counter(r['reason'] for r in d.values() if not lab(r)).items(): facts[f'{nm} {k}']=v
facts['width rows primary check']=sum(1 for _ in open(R+'primary_widths_check.csv'))-1
facts['width rows checker check']=sum(1 for _ in open(R+'checker_widths_check.csv'))-1
facts['width rows primary main']=sum(1 for _ in open(R+'primary_widths_main.csv'))-1
ok=True
for k,v in facts.items():
    hit=fmt(v) in note or str(v) in note
    print(('OK ' if hit else 'MISSING ')+k, v); ok&=hit
out=open(R+'compare_three_7_1_out.txt').read()
for s in ("'both_agree': 3483","'checker_only': 183","'neither': 430","disjoint 0","'C': 621","outside 0"):
    print('cmp output has',s, s in out); ok&= s in out
print('ALL OK' if ok else 'CHECK')
