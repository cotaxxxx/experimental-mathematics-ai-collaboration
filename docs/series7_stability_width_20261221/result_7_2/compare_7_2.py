# Audit's comparison for 7-2, written before either result was opened.
import csv,sys,hashlib
from fractions import Fraction as F
from collections import Counter
P,C,K=sys.argv[1:4]; TOL=F(1,10**9)
EXP={P:{"cells_main":"28f589eb","widths_main":"9c2aa925","cells_check":"6b0e8745","widths_check":"6c66790c"},
     C:{"cells_main":"8f26de98","widths_main":"f01f6490","cells_check":"a31d6643","widths_check":"626fbb39"},
     K:{"key_main":"76b422f6","keywidth_main":"8e866dfd","key_check":"4efac0e5","keywidth_check":"023d38fb"}}
for d,e in EXP.items():
    for f,h in e.items(): assert hashlib.sha256(open(f"{d}/{f}.csv","rb").read()).hexdigest().startswith(h),(d,f)
rd=lambda p:list(csv.DictReader(open(p)))
def cells(p): 
    o={(int(r["i"]),int(r["j"])):r for r in rd(p)}; assert len(o)==4096; return o
def widths(p):
    o={}
    for r in rd(p):
        k=(int(r["i"]),int(r["j"]),r["dir"],r["name"]); assert k not in o; o[k]=(F(r["lo"]),F(r["hi"])); assert 0<o[k][0]<=o[k][1]
    return o
T=lambda r:(r["h"],r["n"],r["e_plus"],r["e_minus"]) if r["status"]=="MEASURED" else None
for m in("main","check"):
    p,c,k=cells(f"{P}/cells_{m}.csv"),cells(f"{C}/cells_{m}.csv"),cells(f"{K}/key_{m}.csv")
    wp,wc=widths(f"{P}/widths_{m}.csv"),widths(f"{C}/widths_{m}.csv")
    print("=====",m); n=Counter(); bad=[]
    for q in p:
        a,b,d=T(p[q]),T(c[q]),T(k[q])
        n["primary"]+=a is not None; n["check"]+=b is not None; n["key"]+=d is not None
        n["both"]+=bool(a and b); n["either"]+=bool(a or b); n["all three"]+=bool(a and b and d); n["key & primary"]+=bool(a and d); n["key & check"]+=bool(b and d)
        for nm,x,y in(("P!=C",a,b),("P!=K",a,d),("C!=K",b,d)):
            if x and y and x!=y: n[nm]+=1; bad.append((nm,q,x,y))
        if d and not a and not b: n["key only"]+=1
        if k[q]["reason"].startswith("KEY_TUPLES"): n["KEY_TUPLES measured by P"]+=a is not None; n["KEY_TUPLES measured by C"]+=b is not None
        elif d is None: n["KEY_NEAR/W0 measured by P"]+=a is not None; n["KEY_NEAR/W0 measured by C"]+=b is not None
    print(dict(n)); print("disagreements",bad[:20])
    for nm,ce in(("P",p),("C",c),("K",k)):
        print(nm,"undecided reasons",Counter(r["reason"].split(":")[0] for r in ce.values() if r["status"]!="MEASURED"))
    # width rows present exactly for finite bands/gaps
    for nm,ce,wd in(("P",p,wp),("C",c,wc)):
        exp=set()
        for (i,j),r in ce.items():
            if r["status"]!="MEASURED": continue
            for d,e in(("+",r["e_plus"]),("-",r["e_minus"])):
                B=e.split("|") if e!="none" else []
                for z,b_ in enumerate(B,1):
                    if not b_.endswith("inf"): exp.add((i,j,d,f"l{z}"))
                    if z<len(B): exp.add((i,j,d,f"g{z}"))
        print(nm,"width rows",len(wd),"missing",len(exp-set(wd)),"extra",len(set(wd)-exp))
    com=set(wp)&set(wc); nov=[q for q in com if max(wp[q][0],wc[q][0])>min(wp[q][1],wc[q][1])]
    print("common width rows",len(com),"disjoint",len(nov),nov[:5],"check narrower",sum(wc[q][1]-wc[q][0]<wp[q][1]-wp[q][0] for q in com))
    kw={}
    for r in rd(f"{K}/keywidth_{m}.csv"): kw.setdefault((int(r["i"]),int(r["j"]),r["dir"],r["name"]),[]).append(F(r["width"]))
    for nm,wd in(("P",wp),("C",wc)):
        q=[x for x in wd if x in kw]; miss=[x for x in q if any(not(wd[x][0]-TOL<=v<=wd[x][1]+TOL) for v in kw[x])]
        print(nm,"width rows with key",len(q),"key points",sum(len(kw[x]) for x in q),"rows missing a key value",len(miss),miss[:5])
    print("tuples (either):",Counter(T(p[q]) or T(c[q]) for q in p if T(p[q]) or T(c[q])).most_common())
    print("tuples (key):",Counter(T(k[q]) for q in k if T(k[q])).most_common())
