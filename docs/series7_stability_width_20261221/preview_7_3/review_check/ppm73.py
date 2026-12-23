import sys,math,csv,json,time; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
P.J=P.lattice(1700.); T0=time.time()
key={}
for r in csv.DictReader(open('/home/claude/seal73/key_main_float_7_3.csv')): key[int(r['i']),int(r['j'])]=r['label']
n1s=[2/3+4*(i-11)/3 for i in range(22)]
base=np.zeros(10); base[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
out=[]; slopes={}
for side in (range(11,22),range(10,-1,-1)):
    y=base; g0=79930.
    for i in side:
        c=6 if i%2 else 2
        for dg in range(0,-420,-15):
            m=ok(y,g0+dg,n1s[i],2/3)
            if m and m[1]>20: break
        y=m[0]; g0+=dg
        js=sorted(j for j in range(184) if key[i,j]=='P'); j0=min(js,key=lambda j:abs(78800+8*j+c-g0))
        for seq in ([j for j in js if j>=j0],[j for j in js if j<j0][::-1]):
            z=y
            for j in seq:
                g=78800+8*j+c; r=ok(z,g,n1s[i],2/3)
                if not r: out.append((i,j,None,None)); continue
                z=r[0]; cc=P.cas(z)[0]; out.append((i,j,r[1],1e6*(t0(z,g,n1s[i],2/3)-cc)/cc))
                if j==js[0]:
                    L=P.L0*np.exp(z[:7]); slopes[i]=-(L[1]*L[4]/(L[3]*L[5]))**2/(2*g)
        print(i,len(js),'%.0fs'%(time.time()-T0),flush=True)
json.dump(dict(out=out,slopes=slopes),open('/home/claude/rev73b/ppm73.json','w'))
