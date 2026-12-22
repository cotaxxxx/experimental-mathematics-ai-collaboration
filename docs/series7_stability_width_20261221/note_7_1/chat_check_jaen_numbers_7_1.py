"""Compare the numbers in the JA and EN drafts of note 7-1, section by section."""
import re
from collections import Counter
J=open('CHAT_DRAFT_EXPERIMENT_7_1_NOTE_JA_20261222.md',encoding='utf-8').read(); E=open('CHAT_DRAFT_EXPERIMENT_7_1_NOTE_EN_20261222.md',encoding='utf-8').read()
j=re.split(r'^## ',J,flags=re.M)[2:]; e=re.split(r'^## ',E,flags=re.M)[2:]
print('sections',len(j),len(e))
pat=r'(?<![A-Za-z])\d[\d,]*(?:\.\d+)?'
for a,b in zip(j,e):
    ca,cb=Counter(re.findall(pat,a)),Counter(re.findall(pat,b))
    print(a.split('\n')[0],'|',b.split('\n')[0],'| JA-EN',dict(ca-cb),'| EN-JA',dict(cb-ca))
for c in ('ℓ₁','g₁','√','w_P','w_m','[S, P)','[S, O)','(I, ∞)','[S, ∞)'): print(c,J.count(c),E.count(c))
