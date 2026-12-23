# usage: python3 -I chat_check_jaen_numbers_7_3.py JA.md EN.md
import re,collections,sys
f=lambda l:open(sys.argv[1 if l=='JA' else 2],encoding='utf-8').read()
def secs(t):
    return re.split(r'\n## (?=\d　|Use of AI|AI の利用|References|文献|Summary|要旨)',t)
def nums(t): return collections.Counter(x.replace(',','').rstrip('.') for x in re.findall(r'[−-]?\d[\d,]*(?:\.\d+)?',t))
J,E=secs(f('JA')),secs(f('EN')); print(len(J),len(E))
for a,b in zip(J,E):
    x,y=nums(a),nums(b); print(repr(b[:28]),'JA only',dict(x-y),'EN only',dict(y-x))
print('CJK left in EN:',set(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]',f('EN'))))
