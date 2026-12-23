import re,collections
f=lambda l:open(f'/home/claude/experimental-mathematics-ai-collaboration/docs/series7_stability_width_20261221/note_7_3/CHAT_DRAFT_EXPERIMENT_7_3_NOTE_{l}_20261223.md',encoding='utf-8').read()
def secs(t):
    return re.split(r'\n## (?=\d　|Use of AI|AI の利用|References|文献|Summary|要旨)',t)
def nums(t): return collections.Counter(x.replace(',','').rstrip('.') for x in re.findall(r'[−-]?\d[\d,]*(?:\.\d+)?',t))
J,E=secs(f('JA')),secs(f('EN')); print(len(J),len(E))
for a,b in zip(J,E):
    x,y=nums(a),nums(b); print(repr(b[:28]),'JA only',dict(x-y),'EN only',dict(y-x))
print('CJK left in EN:',set(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]',f('EN'))))
