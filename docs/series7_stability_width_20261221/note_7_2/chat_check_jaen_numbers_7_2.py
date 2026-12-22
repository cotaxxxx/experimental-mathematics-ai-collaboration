import re
from collections import Counter
def load(p):
    s=open(p,encoding="utf-8").read(); s=re.split(r"## (文献|References)\n",s)[0]
    return s
j,e=load("CHAT_DRAFT_EXPERIMENT_7_2_NOTE_JA_20261222.md"),load("CHAT_DRAFT_EXPERIMENT_7_2_NOTE_EN_20261223.md")
sec=lambda s:re.split(r"\n(?=## )",s)
A,B=sec(j),sec(e); print("sections",len(A),len(B))
num=lambda s:Counter(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?(?:/\d+)?",re.sub(r"約 1,192 万","about 11.92",s)))
for x,y in zip(A,B):
    a,b=num(x),num(y); d1,d2=a-b,b-a
    print(x.split("\n")[0][:26],"| JA only",dict(d1),"| EN only",dict(d2))
