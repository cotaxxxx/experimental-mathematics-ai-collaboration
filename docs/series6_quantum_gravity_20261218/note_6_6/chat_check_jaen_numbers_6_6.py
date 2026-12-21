import re,sys,collections
def secs(p):
    s=open(p,encoding='utf-8').read()
    parts=re.split(r'\n(?=## )',s)
    return parts
def nums(t):
    t=t.replace(',','')
    return collections.Counter(re.findall(r'\d+(?:\.\d+)?',t))
J=secs(sys.argv[1]);E=secs(sys.argv[2])
print(len(J),len(E))
bad=0
for k,(a,b) in enumerate(zip(J,E)):
    na,nb=nums(a),nums(b)
    if na!=nb:
        bad+=1
        print('SECTION',k,b.split('\n')[0][:60]);print('  JA only',dict(na-nb));print('  EN only',dict(nb-na))
print('sections differing',bad)
