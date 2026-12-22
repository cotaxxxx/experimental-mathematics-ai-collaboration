import csv
from fractions import Fraction as F
from collections import Counter
P,C="/home/claude/open72_codex/RESULT72P/","/home/claude/open72_muse/"
def L(p): return list(csv.DictReader(open(p)))
for m in("main","check"):
    T={}
    for b in(P,C):
        for r in L(b+f"cells_{m}.csv"):
            if r["status"]=="MEASURED": T[int(r["i"]),int(r["j"])]=(r["h"],r["n"],r["e_plus"],r["e_minus"])
    W={}
    for b in(P,C):
        for r in L(b+f"widths_{m}.csv"):
            k=(int(r["i"]),int(r["j"]),r["dir"],r["name"]); x=(float(r["lo"]),float(r["hi"])); W[k]=(max(W[k][0],x[0]),min(W[k][1],x[1])) if k in W else x
    print("==",m,"measured by either",len(T))
    for t in Counter(T.values()):
        I=[k for k in T if T[k]==t]; print(t,len(I),"w cells",min(i for i,_ in I),"-",max(i for i,_ in I),"a cells",min(j for _,j in I),"-",max(j for _,j in I))
    two={s:[k for k in T if "|" in T[k][2 if s=="+" else 3]] for s in"+-"}
    print("two bands: prograde",len(two["+"]),"max j",max(j for _,j in two["+"]),"retrograde",len(two["-"]), "both",len(set(two["+"])&set(two["-"])))
    print("prograde two but retro one:",[ (k,T[k]) for k in set(two["+"])-set(two["-"])][:12])
    for s in"+-":
        for n in("l1","g1"):
            R=[(v,k) for k,v in W.items() if k[2]==s and k[3]==n]
            if R:
                a=min(R,key=lambda z:z[0][0]); b=max(R,key=lambda z:z[0][1]); print(s,n,len(R),"smallest lo",a,"largest hi",b)
    h2=[k for k in T if T[k][0]=="2"]; print("two bands with horizon:",sum("|" in T[k][2]+T[k][3] for k in h2),"| names",Counter(k[3] for k in W))
