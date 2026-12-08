import json,sys
from fractions import Fraction as F
from mpmath import mp, mpf, findroot
mp.dps=40
for v in ("geo","naive"):
    r=json.load(open(f"/tmp/chk/{v}.result.json")); c=json.load(open(f"/tmp/chk/{v}.check.json"))
    print(v, r.get("status"), {k:r[k] for k in r if k in("slab_count","current_slab","wall_seconds","stop_reason","budget_reason")})
    vol=F(c["exact_compact_volume"]); vk={k:F(x) for k,x in c["volumes_by_kind"].items()}
    assert sum(vk.values())==vol, "volume sum"
    print("  covered fraction", float(1-vk["UNPROCESSED"]/vol), " 1/832=",1/832)
    ck=json.load(open(f"/tmp/chk/{v}.ckpt.json")); print("  ckpt keys",list(ck)[:20])
    for k in ck:
        s=json.dumps(ck[k]); print("   ",k,s[:300])
    certs=[json.loads(l) for l in open(f"/tmp/chk/{v}.jsonl")]
    boxes=[]
    for ct in certs:
        (x0,x1),(y0,y1),(m0,m1)=[[F(a),F(b)] for a,b in ct["box"]]
        boxes.append((ct["id"],x0,x1,y0,y1))
        ok=True
        for mu in (m0,(m0+m1)/2,m1):
            mu=mpf(mu.numerator)/mu.denominator
            Ox=lambda x,y:x-(1-mu)*(x+mu)/((x+mu)**2+y**2)**1.5-mu*(x-1+mu)/((x-1+mu)**2+y**2)**1.5
            Oy=lambda x,y:y-(1-mu)*y/((x+mu)**2+y**2)**1.5-mu*y/((x-1+mu)**2+y**2)**1.5
            name=ct["id"].split("/")[1]
            if name in("L4","L5"):
                xs,ys=mpf(1)/2-mu,(mp.sqrt(3)/2)*(1 if name=="L4" else -1)
            else:
                g={"L1":1-(mu/3)**(mpf(1)/3),"L2":1+(mu/3)**(mpf(1)/3),"L3":-1-5*mu/12}[name]
                xs=findroot(lambda x:Ox(x,0),g); ys=mpf(0)
            ok&= (float(x0)<xs<float(x1)) and (float(y0)<=ys<=float(y1)) if name in("L4","L5") else (float(x0)<xs<float(x1))
            if name in("L4","L5"): ok&= float(y0)<ys<float(y1)
        print("  ",ct["id"],"contains true point at 3 mu:",ok, "xw=%.2e yw=%.2e"%(float(x1-x0),float(y1-y0)), ct["checks"])
    for i in range(5):
        for j in range(i+1,5):
            a,b=boxes[i],boxes[j]
            assert a[2]<b[1] or b[2]<a[1] or a[4]<b[3] or b[4]<a[3], "overlap"
    print("   boxes disjoint")
